"""3D full-wave openEMS FDTD simulation runner and FoM extractor for PCellSpec."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple
import math
import os
import tempfile
import time

import numpy as np
from scipy.optimize import least_squares

from .geometry import PCellSpec, Port
from .physics import EPS0, PiModelParams, TransformerModelParams, extract_pi_model
from .stackup import GENERIC_2L_10U_1U, Stackup


@dataclass
class OpenEMSResult:
    """Broadband S-parameters and extracted inductor/transformer FoMs from openEMS FDTD."""

    freqs_ghz: List[float]
    s11_db: List[float]
    s11_re: List[float]
    s11_im: List[float]
    z11_re: List[float]
    z11_im: List[float]
    l_eff_nh: List[float]
    r_eff_ohm: List[float]
    q: List[float]
    q_peak: float
    f_q_peak_ghz: float
    l_at_1ghz_nh: float
    f_srf_ghz: Optional[float]
    sim_time_s: float
    mesh_cells: Tuple[int, int, int]
    s21_db: Optional[List[float]] = None
    k_coupling: Optional[float] = None
    s21_re: Optional[List[float]] = None
    s21_im: Optional[List[float]] = None
    z21_re: Optional[List[float]] = None
    z21_im: Optional[List[float]] = None
    z22_re: Optional[List[float]] = None
    z22_im: Optional[List[float]] = None
    abcd_b_re: Optional[List[float]] = None
    abcd_b_im: Optional[List[float]] = None
    zc_re: Optional[List[float]] = None
    zc_im: Optional[List[float]] = None


def default_freq_sweep(stackup: Stackup) -> Tuple[float, float, Tuple[float, ...]]:
    """Return (f_start_hz, f_stop_hz, freqs_ghz) tailored to IC vs PCB stackup scale."""
    if stackup.substrate.kind.startswith("pcb"):
        freqs = tuple(np.linspace(0.005, 0.5, 60).round(4))
        return 0.005e9, 0.5e9, freqs
    freqs = tuple(np.linspace(0.1, 20.0, 60).round(3))
    return 0.1e9, 20.0e9, freqs


def _polygon_bbox_points(poly_pts: np.ndarray) -> Tuple[List[float], List[float]]:
    xs = [float(p[0]) for p in poly_pts]
    ys = [float(p[1]) for p in poly_pts]
    return xs, ys


def _build_csxcad_base(
    spec: PCellSpec,
    stackup: Stackup,
    f0: float,
    substrate_sigma: Optional[float],
    substrate_eps_r: Optional[float],
    oxide_eps_r: Optional[float],
) -> Tuple[Any, Any, List[float], List[float], List[float], float, float]:
    """Build CSXCAD geometry (substrate, dielectric, traces, vias) shared by 1-port & 2-port runs."""
    import CSXCAD

    cw, ch = spec.cell_size_um
    unit = 1e-6
    sub_spec = stackup.substrate
    eff_sub_eps_r = sub_spec.substrate_eps_r if substrate_eps_r is None else substrate_eps_r
    eff_sub_sigma = sub_spec.substrate_sigma_s_per_m if substrate_sigma is None else substrate_sigma
    eff_ox_eps_r = sub_spec.dielectric_eps_r if oxide_eps_r is None else oxide_eps_r

    CSX = CSXCAD.ContinuousStructure()
    mesh = CSX.GetGrid()
    mesh.SetDeltaUnit(unit)

    pri_l = stackup.get_layer(stackup.primary_layer)
    sec_l = stackup.get_layer(stackup.secondary_layer)
    x_pad = max(60.0, 0.4 * max(cw, ch))
    y_pad = max(60.0, 0.4 * max(cw, ch))
    x_min, x_max = -x_pad, cw + x_pad
    y_min, y_max = -y_pad, ch + y_pad

    if sub_spec.kind.startswith("pcb"):
        z_core_bot = sec_l.z_bottom_um
        z_core_top = pri_l.z_bottom_um
        z_sub_bot = -x_pad
        z_ox_top = max(pri_l.z_bottom_um + pri_l.thickness_um, sec_l.z_bottom_um + sec_l.thickness_um)
        z_air_top = z_ox_top + x_pad
        diel_kappa = (
            eff_sub_sigma
            if eff_sub_sigma > 0
            else 2.0 * math.pi * f0 * EPS0 * eff_sub_eps_r * sub_spec.dielectric_loss_tangent
        )
        pcb_core = CSX.AddMaterial("PCB_Dielectric", epsilon=eff_sub_eps_r, kappa=diel_kappa)
        pcb_core.AddBox([x_min, y_min, z_core_bot], [x_max, y_max, z_core_top], priority=1)
        if sub_spec.has_bottom_ground:
            gnd = CSX.AddMetal("SubGnd")
            gnd.AddBox([x_min, y_min, z_core_bot], [x_max, y_max, z_core_bot], priority=5)
        z_core_mesh = [z_sub_bot, z_core_bot, z_core_top, z_air_top]
    else:
        z_sub_bot = -sub_spec.substrate_thickness_um
        z_sub_top = 0.0
        z_ox_top = max(pri_l.z_bottom_um + pri_l.thickness_um, sec_l.z_bottom_um + sec_l.thickness_um) + 10.0
        z_air_top = z_ox_top + max(60.0, 0.4 * max(cw, ch))

        sub = CSX.AddMaterial("Silicon", epsilon=eff_sub_eps_r, kappa=eff_sub_sigma)
        sub.AddBox([x_min, y_min, z_sub_bot], [x_max, y_max, z_sub_top], priority=1)

        ox = CSX.AddMaterial("SiO2", epsilon=eff_ox_eps_r)
        ox.AddBox([x_min, y_min, z_sub_top], [x_max, y_max, z_ox_top], priority=2)

        if sub_spec.has_bottom_ground:
            gnd = CSX.AddMetal("SubGnd")
            gnd.AddBox([x_min, y_min, z_sub_bot], [x_max, y_max, z_sub_bot], priority=5)
        z_core_mesh = [z_sub_bot, -0.5 * sub_spec.substrate_thickness_um, -5.0, 0.0, z_ox_top]

    metal_props: Dict[str, Any] = {}
    for lname, lspec in stackup.layers.items():
        thickness_m = lspec.thickness_um * unit
        sigma = 1.0 / max(lspec.sheet_ohm_per_sq * thickness_m, 1e-12)
        metal_props[lname] = CSX.AddMaterial(lname, kappa=sigma)

    x_key_lines: List[float] = [0.0, cw]
    y_key_lines: List[float] = [0.0, ch]
    for trace in spec.traces:
        lspec = stackup.get_layer(trace.layer)
        mat = metal_props[lspec.name]
        z0 = lspec.z_bottom_um
        for poly in trace.to_polygons(lspec.gds_layer, lspec.gds_datatype):
            xs, ys = _polygon_bbox_points(poly.points)
            mat.AddLinPoly([xs, ys], "z", z0, lspec.thickness_um, priority=10)
        hw = 0.5 * trace.width_um
        for px, py in trace.resolved_points():
            x_key_lines.extend([px - hw, px + hw])
            y_key_lines.extend([py - hw, py + hw])

    vspec = stackup.get_via()
    bot_l = stackup.get_layer(vspec.bottom_layer)
    top_l = stackup.get_layer(vspec.top_layer)
    for via in spec.vias:
        _, bp, tp = via.to_polygons(
            vspec.gds_pair,
            bot_l.gds_pair,
            top_l.gds_pair,
            vspec.width_um,
            vspec.space_um,
            vspec.enclosure_um,
        )
        for p in bp:
            xs, ys = _polygon_bbox_points(p.points)
            metal_props[bot_l.name].AddLinPoly([xs, ys], "z", bot_l.z_bottom_um, bot_l.thickness_um, priority=10)
        for p in tp:
            xs, ys = _polygon_bbox_points(p.points)
            metal_props[top_l.name].AddLinPoly([xs, ys], "z", top_l.z_bottom_um, top_l.thickness_um, priority=10)
        z_v0 = bot_l.z_bottom_um + bot_l.thickness_um
        z_v1 = top_l.z_bottom_um
        pw, ph = via.pad_size_um(vspec.width_um, vspec.space_um, vspec.enclosure_um)
        vw = pw - 2.0 * vspec.enclosure_um
        vh = ph - 2.0 * vspec.enclosure_um
        via_area = via.rows * via.cols * (vspec.width_um ** 2)
        fill = min(1.0, via_area / max(vw * vh, 1e-6))
        via_mat = CSX.AddMaterial(f"{vspec.name}_blk", kappa=2.0e7 * fill)
        via_mat.AddBox(
            [via.center[0] - 0.5 * vw, via.center[1] - 0.5 * vh, z_v0],
            [via.center[0] + 0.5 * vw, via.center[1] + 0.5 * vh, z_v1],
            priority=11,
        )

    return CSX, mesh, x_key_lines, y_key_lines, z_core_mesh, z_sub_bot, z_air_top


def _add_differential_port(
    FDTD: Any,
    CSX: Any,
    port_mat: Any,
    stackup: Stackup,
    cw: float,
    ch: float,
    port_nr: int,
    pa: Port,
    pb: Port,
    excite: float,
    x_key_lines: List[float],
    y_key_lines: List[float],
) -> Any:
    """Attach a differential lumped port between two boundary ports (lateral or broadside z)."""
    pri_l = stackup.get_layer(stackup.primary_layer)
    sec_l = stackup.get_layer(stackup.secondary_layer)
    z_p0 = pri_l.z_bottom_um
    z_p1 = pri_l.z_bottom_um + pri_l.thickness_um

    side = pa.side if pa.side == pb.side else pa.side
    lead_ext = max(4.0, 0.25 * max(pa.width_um, pb.width_um), 0.02 * max(cw, ch))
    lead_end = max(1.0, 0.25 * lead_ext, 0.0075 * max(cw, ch))
    overlap = max(0.5, 0.05 * max(pa.width_um, pb.width_um), 0.0075 * max(cw, ch))

    # Case 1: Broadside vertical port (same x,y on different metal layers)
    if math.hypot(pa.xy[0] - pb.xy[0], pa.xy[1] - pb.xy[1]) < 1.0:
        z_bot = sec_l.z_bottom_um + sec_l.thickness_um
        z_top = pri_l.z_bottom_um
        hw = 0.5 * pa.width_um
        if side == "W":
            x0, x1 = -lead_ext, -lead_end
            y0, y1 = pa.xy[1] - hw, pa.xy[1] + hw
            for p in (pa, pb):
                pl = stackup.get_layer(p.layer)
                port_mat.AddBox([-lead_ext, y0, pl.z_bottom_um], [overlap, y1, pl.z_bottom_um + pl.thickness_um], priority=12)
        elif side == "E":
            x0, x1 = cw + lead_end, cw + lead_ext
            y0, y1 = pa.xy[1] - hw, pa.xy[1] + hw
            for p in (pa, pb):
                pl = stackup.get_layer(p.layer)
                port_mat.AddBox([cw - overlap, y0, pl.z_bottom_um], [cw + lead_ext, y1, pl.z_bottom_um + pl.thickness_um], priority=12)
        elif side == "N":
            x0, x1 = pa.xy[0] - hw, pa.xy[0] + hw
            y0, y1 = ch + lead_end, ch + lead_ext
            for p in (pa, pb):
                pl = stackup.get_layer(p.layer)
                port_mat.AddBox([x0, ch - overlap, pl.z_bottom_um], [x1, ch + lead_ext, pl.z_bottom_um + pl.thickness_um], priority=12)
        else:
            x0, x1 = pa.xy[0] - hw, pa.xy[0] + hw
            y0, y1 = -lead_ext, -lead_end
            for p in (pa, pb):
                pl = stackup.get_layer(p.layer)
                port_mat.AddBox([x0, -lead_ext, pl.z_bottom_um], [x1, overlap, pl.z_bottom_um + pl.thickness_um], priority=12)
        x_key_lines.extend([x0, x1])
        y_key_lines.extend([y0, y1])
        return FDTD.AddLumpedPort(port_nr=port_nr, R=50.0, start=[x0, y0, z_bot], stop=[x1, y1, z_top], p_dir="z", excite=excite, priority=15)

    # Case 2: Lateral differential pair on S, N, W, or E boundary
    if side in ("S", "N"):
        y_outer = -lead_ext if side == "S" else ch + lead_ext
        y_inner = -lead_end if side == "S" else ch + lead_end
        y_lap = overlap if side == "S" else ch - overlap
        y_lo, y_hi = min(y_outer, y_lap), max(y_outer, y_lap)
        py_lo, py_hi = min(y_outer, y_inner), max(y_outer, y_inner)

        if abs(pa.xy[0] - pb.xy[0]) > 0.25 * cw and abs(pa.xy[1] - pb.xy[1]) < 1.0:
            w = max(pa.width_um, pb.width_um)
            hw = 0.5 * w
            xm = 0.5 * (pa.xy[0] + pb.xy[0])
            gap = 2.0 * w
            p_hi, p_lo = (pa, pb) if pa.xy[0] >= pb.xy[0] else (pb, pa)
            for p, x_gap_edge, is_right in [(p_hi, xm + 0.5 * gap, True), (p_lo, xm - 0.5 * gap, False)]:
                pl = stackup.get_layer(p.layer)
                port_mat.AddBox([p.xy[0] - hw, y_lo, pl.z_bottom_um], [p.xy[0] + hw, y_hi, pl.z_bottom_um + pl.thickness_um], priority=12)
                x_b0 = x_gap_edge if is_right else p.xy[0] - hw
                x_b1 = p.xy[0] + hw if is_right else x_gap_edge
                port_mat.AddBox([x_b0, py_lo, z_p0], [x_b1, py_hi, z_p1], priority=12)
                if pl.name != pri_l.name:
                    port_mat.AddBox([p.xy[0] - hw, py_lo, min(pl.z_bottom_um, z_p0)], [p.xy[0] + hw, py_hi, max(pl.z_bottom_um + pl.thickness_um, z_p1)], priority=12)
            x_left, x_right = xm - 0.5 * gap, xm + 0.5 * gap
            x_key_lines.extend([x_left, x_right])
            y_key_lines.extend([py_lo, py_hi])
            return FDTD.AddLumpedPort(port_nr=port_nr, R=50.0, start=[x_left, py_lo, z_p0], stop=[x_right, py_hi, z_p1], p_dir="x", excite=excite, priority=15)

        for p in (pa, pb):
            pl = stackup.get_layer(p.layer)
            hw = 0.5 * p.width_um
            port_mat.AddBox([p.xy[0] - hw, y_lo, pl.z_bottom_um], [p.xy[0] + hw, y_hi, pl.z_bottom_um + pl.thickness_um], priority=12)
            if pl.name != pri_l.name:
                port_mat.AddBox([p.xy[0] - hw, py_lo, min(pl.z_bottom_um, z_p0)], [p.xy[0] + hw, py_hi, max(pl.z_bottom_um + pl.thickness_um, z_p1)], priority=12)

        x_left = min(pa.xy[0], pb.xy[0]) + 0.5 * pa.width_um
        x_right = max(pa.xy[0], pb.xy[0]) - 0.5 * pb.width_um
        x_key_lines.extend([x_left, x_right])
        y_key_lines.extend([py_lo, py_hi])
        return FDTD.AddLumpedPort(port_nr=port_nr, R=50.0, start=[x_left, py_lo, z_p0], stop=[x_right, py_hi, z_p1], p_dir="x", excite=excite, priority=15)

    # W or E edge
    x_outer = -lead_ext if side == "W" else cw + lead_ext
    x_inner = -lead_end if side == "W" else cw + lead_end
    x_lap = overlap if side == "W" else cw - overlap
    x_lo, x_hi = min(x_outer, x_lap), max(x_outer, x_lap)
    px_lo, px_hi = min(x_outer, x_inner), max(x_outer, x_inner)

    sec_l = stackup.get_layer(stackup.secondary_layer)
    # Broadside-stacked differential terminals at the same (x, y) -> vertical z-directed lumped port
    if abs(pa.xy[1] - pb.xy[1]) < 0.5 * (pa.width_um + pb.width_um) and pa.layer != pb.layer:
        for p in (pa, pb):
            pl = stackup.get_layer(p.layer)
            hw = 0.5 * p.width_um
            port_mat.AddBox([x_lo, p.xy[1] - hw, pl.z_bottom_um], [x_hi, p.xy[1] + hw, pl.z_bottom_um + pl.thickness_um], priority=12)
        y_mid = 0.5 * (pa.xy[1] + pb.xy[1])
        hw_min = 0.5 * min(pa.width_um, pb.width_um)
        z_gap0 = sec_l.z_bottom_um + sec_l.thickness_um
        z_gap1 = pri_l.z_bottom_um
        x_key_lines.extend([px_lo, px_hi])
        y_key_lines.extend([y_mid - hw_min, y_mid + hw_min])
        return FDTD.AddLumpedPort(
            port_nr=port_nr,
            R=50.0,
            start=[px_lo, y_mid - hw_min, min(z_gap0, z_gap1)],
            stop=[px_hi, y_mid + hw_min, max(z_gap0, z_gap1)],
            p_dir="z",
            excite=excite,
            priority=15,
        )

    if abs(pa.xy[1] - pb.xy[1]) > 0.25 * ch and abs(pa.xy[0] - pb.xy[0]) < 1.0:
        w = max(pa.width_um, pb.width_um)
        hw = 0.5 * w
        ym = 0.5 * (pa.xy[1] + pb.xy[1])
        gap = 2.0 * w
        p_hi, p_lo = (pa, pb) if pa.xy[1] >= pb.xy[1] else (pb, pa)
        for p, y_gap_edge, is_top in [(p_hi, ym + 0.5 * gap, True), (p_lo, ym - 0.5 * gap, False)]:
            pl = stackup.get_layer(p.layer)
            port_mat.AddBox([x_lo, p.xy[1] - hw, pl.z_bottom_um], [x_hi, p.xy[1] + hw, pl.z_bottom_um + pl.thickness_um], priority=12)
            y_b0 = y_gap_edge if is_top else p.xy[1] - hw
            y_b1 = p.xy[1] + hw if is_top else y_gap_edge
            port_mat.AddBox([px_lo, y_b0, z_p0], [px_hi, y_b1, z_p1], priority=12)
            if pl.name != pri_l.name:
                port_mat.AddBox([px_lo, p.xy[1] - hw, min(pl.z_bottom_um, z_p0)], [px_hi, p.xy[1] + hw, max(pl.z_bottom_um + pl.thickness_um, z_p1)], priority=12)
        y_bot, y_top = ym - 0.5 * gap, ym + 0.5 * gap
        x_key_lines.extend([px_lo, px_hi])
        y_key_lines.extend([y_bot, y_top])
        return FDTD.AddLumpedPort(port_nr=port_nr, R=50.0, start=[px_lo, y_bot, z_p0], stop=[px_hi, y_top, z_p1], p_dir="y", excite=excite, priority=15)

    for p in (pa, pb):
        pl = stackup.get_layer(p.layer)
        hw = 0.5 * p.width_um
        port_mat.AddBox([x_lo, p.xy[1] - hw, pl.z_bottom_um], [x_hi, p.xy[1] + hw, pl.z_bottom_um + pl.thickness_um], priority=12)
        if pl.name != pri_l.name:
            port_mat.AddBox([px_lo, p.xy[1] - hw, min(pl.z_bottom_um, z_p0)], [px_hi, p.xy[1] + hw, max(pl.z_bottom_um + pl.thickness_um, z_p1)], priority=12)

    y_bot = min(pa.xy[1], pb.xy[1]) + 0.5 * pa.width_um
    y_top = max(pa.xy[1], pb.xy[1]) - 0.5 * pb.width_um
    x_key_lines.extend([px_lo, px_hi])
    y_key_lines.extend([y_bot, y_top])
    return FDTD.AddLumpedPort(port_nr=port_nr, R=50.0, start=[px_lo, y_bot, z_p0], stop=[px_hi, y_top, z_p1], p_dir="y", excite=excite, priority=15)


def _finalize_mesh(
    mesh: Any,
    stackup: Stackup,
    cw: float,
    ch: float,
    x_key_lines: List[float],
    y_key_lines: List[float],
    z_core_mesh: List[float],
    z_sub_bot: float,
    z_air_top: float,
) -> Tuple[int, int, int]:
    from CSXCAD.SmoothMeshLines import SmoothMeshLines

    pri_l = stackup.get_layer(stackup.primary_layer)
    sec_l = stackup.get_layer(stackup.secondary_layer)
    x_pad = max(60.0, 0.4 * max(cw, ch))
    y_pad = max(60.0, 0.4 * max(cw, ch))
    x_min, x_max = -x_pad, cw + x_pad
    y_min, y_max = -y_pad, ch + y_pad

    core_res = max(3.5, 0.03 * max(cw, ch))
    outer_res = max(10.0, 4.0 * core_res)
    min_step = min(max(0.5, 0.002 * max(cw, ch)), 0.4 * stackup.default_space_um)

    def _dedup(vals: Sequence[float]) -> np.ndarray:
        s = sorted(set(round(float(v), 2) for v in vals))
        out = [s[0]]
        for v in s[1:]:
            if v - out[-1] >= min_step:
                out.append(v)
        return np.asarray(out, dtype=float)

    x_core = SmoothMeshLines(_dedup(x_key_lines), max_res=core_res, ratio=1.3)
    y_core = SmoothMeshLines(_dedup(y_key_lines), max_res=core_res, ratio=1.3)
    z_mid_diel = 0.5 * ((sec_l.z_bottom_um + sec_l.thickness_um) + pri_l.z_bottom_um)
    z_core = np.unique(
        np.round(
            z_core_mesh
            + [
                sec_l.z_bottom_um,
                sec_l.z_bottom_um + sec_l.thickness_um,
                z_mid_diel,
                pri_l.z_bottom_um,
                pri_l.z_bottom_um + pri_l.thickness_um,
            ],
            2,
        )
    )

    x_lines = SmoothMeshLines(np.concatenate(([x_min], x_core, [x_max])), max_res=outer_res, ratio=1.35)
    y_lines = SmoothMeshLines(np.concatenate(([y_min], y_core, [y_max])), max_res=outer_res, ratio=1.35)
    z_lines = SmoothMeshLines(np.concatenate(([z_sub_bot], z_core, [z_air_top])), max_res=outer_res, ratio=1.35)

    mesh.SetLines("x", x_lines)
    mesh.SetLines("y", y_lines)
    mesh.SetLines("z", z_lines)
    return (len(x_lines), len(y_lines), len(z_lines))


def run_openems_1port(
    spec: PCellSpec,
    stackup: Stackup = GENERIC_2L_10U_1U,
    freqs_ghz: Optional[Sequence[float]] = None,
    f_start_hz: Optional[float] = None,
    f_stop_hz: Optional[float] = None,
    substrate_sigma: Optional[float] = None,
    substrate_eps_r: Optional[float] = None,
    oxide_eps_r: Optional[float] = None,
    end_criteria: float = 1e-5,
    max_timesteps: int = 500000,
    work_dir: Optional[str | Path] = None,
) -> OpenEMSResult:
    """Run a 3D openEMS FDTD simulation for a 2-terminal (1-port) PCellSpec."""
    import openEMS

    sig_ports = [p for p in spec.ports if p.role == "signal"]
    if len(sig_ports) != 2:
        raise ValueError(f"run_openems_1port requires exactly 2 signal ports, got {len(sig_ports)}")
    p1, p2 = sig_ports[0], sig_ports[1]

    t0 = time.perf_counter()
    cw, ch = spec.cell_size_um
    def_f0, def_f1, def_freqs = default_freq_sweep(stackup)
    f_lo = def_f0 if f_start_hz is None else f_start_hz
    f_hi = def_f1 if f_stop_hz is None else f_stop_hz
    f_list = tuple(def_freqs if freqs_ghz is None else freqs_ghz)

    f0 = 0.5 * (f_lo + f_hi)
    fc = 0.5 * (f_hi - f_lo)
    eff_end = min(end_criteria, 3e-6) if stackup.substrate.kind.startswith("pcb") else end_criteria

    FDTD = openEMS.openEMS(NrTS=max_timesteps, EndCriteria=eff_end)
    FDTD.SetGaussExcite(f0, fc)
    FDTD.SetBoundaryCond(["MUR", "MUR", "MUR", "MUR", "MUR", "MUR"])

    CSX, mesh, x_kl, y_kl, z_cm, z_bot, z_top = _build_csxcad_base(
        spec, stackup, f0, substrate_sigma, substrate_eps_r, oxide_eps_r
    )
    FDTD.SetCSX(CSX)
    port_mat = CSX.AddMetal("PortLeads")
    port = _add_differential_port(FDTD, CSX, port_mat, stackup, cw, ch, 1, p1, p2, 1.0, x_kl, y_kl)
    mesh_cells = _finalize_mesh(mesh, stackup, cw, ch, x_kl, y_kl, z_cm, z_bot, z_top)

    tmp = tempfile.TemporaryDirectory() if work_dir is None else None
    sim_path = tmp.name if tmp is not None else str(work_dir)
    Path(sim_path).mkdir(parents=True, exist_ok=True)
    orig_cwd = os.getcwd()
    try:
        FDTD.Run(sim_path, verbose=0)
        freqs_hz = np.asarray(f_list, dtype=float) * 1e9
        port.CalcPort(sim_path, freqs_hz)
    finally:
        os.chdir(orig_cwd)
        if tmp is not None:
            tmp.cleanup()

    elapsed = time.perf_counter() - t0
    s11 = np.asarray(port.uf_ref) / np.asarray(port.uf_inc)
    z11 = np.asarray(port.Z_in) if hasattr(port, "Z_in") else 50.0 * (1.0 + s11) / (1.0 - s11)

    omega = 2.0 * math.pi * np.asarray(f_list, dtype=float) * 1e9
    l_eff = (z11.imag / omega) * 1e9
    r_dc_floor = max(0.05, 0.5 * extract_pi_model(spec, stackup).r_dc_ohm)
    r_eff = np.maximum(z11.real, r_dc_floor)
    q_arr = np.where(z11.imag > 0, z11.imag / r_eff, 0.0)
    s11_db = 20.0 * np.log10(np.maximum(np.abs(s11), 1e-6))

    peak_idx = int(np.argmax(q_arr))
    f_srf = None
    for i in range(len(l_eff) - 1):
        if l_eff[i] > 0 and l_eff[i + 1] <= 0:
            frac = l_eff[i] / (l_eff[i] - l_eff[i + 1])
            f_srf = round(float(f_list[i] + frac * (f_list[i + 1] - f_list[i])), 2)
            break

    idx_ref = int(np.argmin(np.abs(np.asarray(f_list) - (1.0 if not stackup.substrate.kind.startswith("pcb") else 0.5))))

    return OpenEMSResult(
        freqs_ghz=[round(float(f), 3) for f in f_list],
        s11_db=[round(float(v), 3) for v in s11_db],
        s11_re=[round(float(v), 5) for v in s11.real],
        s11_im=[round(float(v), 5) for v in s11.imag],
        z11_re=[round(float(v), 4) for v in z11.real],
        z11_im=[round(float(v), 4) for v in z11.imag],
        l_eff_nh=[round(float(v), 4) for v in l_eff],
        r_eff_ohm=[round(float(v), 4) for v in r_eff],
        q=[round(float(v), 3) for v in q_arr],
        q_peak=round(float(q_arr[peak_idx]), 2),
        f_q_peak_ghz=round(float(f_list[peak_idx]), 2),
        l_at_1ghz_nh=round(float(l_eff[idx_ref]), 4),
        f_srf_ghz=f_srf,
        sim_time_s=round(elapsed, 2),
        mesh_cells=mesh_cells,
    )


def _pair_2port_terminals(ports: Sequence[Port]) -> Tuple[Tuple[Port, Port], Tuple[Port, Port]]:
    """Pair 4 (or 6 for 3-line coupled) signal ports into (port1_a, port1_b) and (port2_a, port2_b)."""
    sig = [p for p in ports if p.role == "signal"]
    if len(sig) == 6:
        by_side: Dict[str, List[Port]] = {}
        for p in sig:
            by_side.setdefault(p.side, []).append(p)
        groups = [v for v in by_side.values() if len(v) == 3]
        if len(groups) == 2:
            return (groups[0][0], groups[0][1]), (groups[1][0], groups[1][1])
    if len(sig) != 4:
        raise ValueError(f"Expected 4 or 6 signal ports for 2-port simulation, got {len(sig)}")
    by_name = {p.name: p for p in sig}
    if {"P1_P", "P1_N", "P2_P", "P2_N"}.issubset(by_name):
        return (by_name["P1_P"], by_name["P1_N"]), (by_name["P2_P"], by_name["P2_N"])
    if {"P1", "P2", "P3", "P4"}.issubset(by_name):
        p1, p2, p3, p4 = by_name["P1"], by_name["P2"], by_name["P3"], by_name["P4"]
        if p1.side == p2.side and p3.side == p4.side:
            return (p1, p2), (p3, p4)
    by_side = {}
    for p in sig:
        by_side.setdefault(p.side, []).append(p)
    groups = [v for v in by_side.values() if len(v) == 2]
    if len(groups) == 2:
        return (groups[0][0], groups[0][1]), (groups[1][0], groups[1][1])
    return (sig[0], sig[1]), (sig[2], sig[3])


def _extra_termination_pairs(ports: Sequence[Port]) -> List[Tuple[Port, Port]]:
    """Return passive 50-ohm termination pairs for unused coupled lines (e.g. line 3 of 3-line array)."""
    sig = [p for p in ports if p.role == "signal"]
    if len(sig) != 6:
        return []
    by_side: Dict[str, List[Port]] = {}
    for p in sig:
        by_side.setdefault(p.side, []).append(p)
    groups = [v for v in by_side.values() if len(v) == 3]
    if len(groups) == 2:
        return [(groups[0][2], groups[0][1]), (groups[1][2], groups[1][1])]
    return []


def extract_abcd_from_sparams(
    s11: np.ndarray,
    s21: np.ndarray,
    z0: float = 50.0,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Convert symmetric 2-port (S11, S21) to (A, B, C, D) transmission parameters."""
    s21_safe = np.where(np.abs(s21) > 1e-12, s21, 1e-12 + 0j)
    a_param = ((1.0 - s11 ** 2) + s21 ** 2) / (2.0 * s21_safe)
    b_param = z0 * ((1.0 + s11) ** 2 - s21 ** 2) / (2.0 * s21_safe)
    c_param = (1.0 / z0) * ((1.0 - s11) ** 2 - s21 ** 2) / (2.0 * s21_safe)
    d_param = a_param
    return a_param, b_param, c_param, d_param


def run_openems_2port(
    spec: PCellSpec,
    stackup: Stackup = GENERIC_2L_10U_1U,
    freqs_ghz: Optional[Sequence[float]] = None,
    f_start_hz: Optional[float] = None,
    f_stop_hz: Optional[float] = None,
    substrate_sigma: Optional[float] = None,
    substrate_eps_r: Optional[float] = None,
    oxide_eps_r: Optional[float] = None,
    end_criteria: float = 1e-5,
    max_timesteps: int = 500000,
    work_dir: Optional[str | Path] = None,
) -> OpenEMSResult:
    """Run a 3D openEMS FDTD simulation for a 4-terminal (2-port) transformer/coupler PCellSpec."""
    import openEMS

    (p1a, p1b), (p2a, p2b) = _pair_2port_terminals(spec.ports)

    t0 = time.perf_counter()
    cw, ch = spec.cell_size_um
    def_f0, def_f1, def_freqs = default_freq_sweep(stackup)
    f_lo = def_f0 if f_start_hz is None else f_start_hz
    f_hi = def_f1 if f_stop_hz is None else f_stop_hz
    f_list = tuple(def_freqs if freqs_ghz is None else freqs_ghz)

    f0 = 0.5 * (f_lo + f_hi)
    fc = 0.5 * (f_hi - f_lo)
    eff_end = min(end_criteria, 3e-6) if stackup.substrate.kind.startswith("pcb") else end_criteria

    FDTD = openEMS.openEMS(NrTS=max_timesteps, EndCriteria=eff_end)
    FDTD.SetGaussExcite(f0, fc)
    FDTD.SetBoundaryCond(["MUR", "MUR", "MUR", "MUR", "MUR", "MUR"])

    CSX, mesh, x_kl, y_kl, z_cm, z_bot, z_top = _build_csxcad_base(
        spec, stackup, f0, substrate_sigma, substrate_eps_r, oxide_eps_r
    )
    FDTD.SetCSX(CSX)
    port_mat = CSX.AddMetal("PortLeads")
    port1 = _add_differential_port(FDTD, CSX, port_mat, stackup, cw, ch, 1, p1a, p1b, 1.0, x_kl, y_kl)
    port2 = _add_differential_port(FDTD, CSX, port_mat, stackup, cw, ch, 2, p2a, p2b, 0.0, x_kl, y_kl)
    for idx, (ta, tb) in enumerate(_extra_termination_pairs(spec.ports), start=3):
        _add_differential_port(FDTD, CSX, port_mat, stackup, cw, ch, idx, ta, tb, 0.0, x_kl, y_kl)
    mesh_cells = _finalize_mesh(mesh, stackup, cw, ch, x_kl, y_kl, z_cm, z_bot, z_top)

    tmp = tempfile.TemporaryDirectory() if work_dir is None else None
    sim_path = tmp.name if tmp is not None else str(work_dir)
    Path(sim_path).mkdir(parents=True, exist_ok=True)
    orig_cwd = os.getcwd()
    try:
        FDTD.Run(sim_path, verbose=0)
        freqs_hz = np.asarray(f_list, dtype=float) * 1e9
        port1.CalcPort(sim_path, freqs_hz)
        port2.CalcPort(sim_path, freqs_hz)
    finally:
        os.chdir(orig_cwd)
        if tmp is not None:
            tmp.cleanup()

    elapsed = time.perf_counter() - t0
    u1_inc = np.asarray(port1.uf_inc)
    s11 = np.asarray(port1.uf_ref) / u1_inc
    s21 = np.asarray(port2.uf_ref) / u1_inc

    is_through_line = {p1a.net_name, p1b.net_name} == {p2a.net_name, p2b.net_name}
    return _build_2port_openems_result(
        spec, stackup, f_list, s11, s21, is_through_line, elapsed, mesh_cells
    )


def _build_2port_openems_result(
    spec: PCellSpec,
    stackup: Stackup,
    f_list: Sequence[float],
    s11: np.ndarray,
    s21: np.ndarray,
    is_through_line: bool,
    elapsed: float,
    mesh_cells: Tuple[int, int, int],
) -> OpenEMSResult:
    """Convert raw 2-port S-parameters (S11, S21) into OpenEMSResult with ABCD/Z metrics."""
    omega = 2.0 * math.pi * np.asarray(f_list, dtype=float) * 1e9
    r_dc_floor = max(0.05, 0.5 * extract_pi_model(spec, stackup).r_dc_ohm)

    # Symmetric 2-port -> Z11, Z21, and ABCD (for 2-conductor through-lines, B = Z_series)
    denom = (1.0 - s11) ** 2 - s21 ** 2
    denom = np.where(np.abs(denom) > 1e-12, denom, 1e-12)
    z11 = 50.0 * (1.0 - s11 ** 2 + s21 ** 2) / denom
    z21 = 50.0 * (2.0 * s21) / denom
    _, abcd_b, abcd_c, _ = extract_abcd_from_sparams(s11, s21, z0=50.0)
    zc = np.sqrt(abcd_b / np.where(np.abs(abcd_c) > 1e-12, abcd_c, 1e-12 + 0j))

    if is_through_line:
        z_series = abcd_b
        l_eff = (z_series.imag / omega) * 1e9
        r_eff = np.maximum(z_series.real, r_dc_floor)
        q_arr = np.where(z_series.imag > 0, z_series.imag / r_eff, 0.0)
        z11_out = z_series
    else:
        l_eff = (z11.imag / omega) * 1e9
        r_eff = np.maximum(z11.real, r_dc_floor)
        q_arr = np.where(z11.imag > 0, z11.imag / r_eff, 0.0)
        z11_out = z11

    s11_db = 20.0 * np.log10(np.maximum(np.abs(s11), 1e-6))
    s21_db = 20.0 * np.log10(np.maximum(np.abs(s21), 1e-6))

    idx_ref = int(np.argmin(np.abs(np.asarray(f_list) - (1.0 if not stackup.substrate.kind.startswith("pcb") else 0.5))))
    if is_through_line:
        k_val = None
    else:
        k_val = float(abs(z21[idx_ref].imag) / max(abs(z11[idx_ref].imag), 1e-9))
        k_val = round(min(0.999, max(0.0, k_val)), 3)

    peak_idx = int(np.argmax(q_arr))
    f_srf = None
    for i in range(len(l_eff) - 1):
        if l_eff[i] > 0 and l_eff[i + 1] <= 0:
            frac = l_eff[i] / (l_eff[i] - l_eff[i + 1])
            f_srf = round(float(f_list[i] + frac * (f_list[i + 1] - f_list[i])), 2)
            break

    return OpenEMSResult(
        freqs_ghz=[round(float(f), 3) for f in f_list],
        s11_db=[round(float(v), 3) for v in s11_db],
        s11_re=[round(float(v), 5) for v in s11.real],
        s11_im=[round(float(v), 5) for v in s11.imag],
        z11_re=[round(float(v), 4) for v in z11_out.real],
        z11_im=[round(float(v), 4) for v in z11_out.imag],
        l_eff_nh=[round(float(v), 4) for v in l_eff],
        r_eff_ohm=[round(float(v), 4) for v in r_eff],
        q=[round(float(v), 3) for v in q_arr],
        q_peak=round(float(q_arr[peak_idx]), 2),
        f_q_peak_ghz=round(float(f_list[peak_idx]), 2),
        l_at_1ghz_nh=round(float(l_eff[idx_ref]), 4),
        f_srf_ghz=f_srf,
        sim_time_s=round(elapsed, 2),
        mesh_cells=mesh_cells,
        s21_db=[round(float(v), 3) for v in s21_db],
        k_coupling=k_val,
        s21_re=[round(float(v), 5) for v in s21.real],
        s21_im=[round(float(v), 5) for v in s21.imag],
        z21_re=[round(float(v), 4) for v in z21.real],
        z21_im=[round(float(v), 4) for v in z21.imag],
        abcd_b_re=[round(float(v), 4) for v in abcd_b.real],
        abcd_b_im=[round(float(v), 4) for v in abcd_b.imag],
        zc_re=[round(float(v), 3) for v in zc.real],
        zc_im=[round(float(v), 3) for v in zc.imag],
    )


def run_openems_through_line(
    spec: PCellSpec,
    stackup: Stackup = GENERIC_2L_10U_1U,
    freqs_ghz: Optional[Sequence[float]] = None,
    f_start_hz: Optional[float] = None,
    f_stop_hz: Optional[float] = None,
    substrate_sigma: Optional[float] = None,
    substrate_eps_r: Optional[float] = None,
    oxide_eps_r: Optional[float] = None,
    end_criteria: float = 1e-5,
    max_timesteps: int = 500000,
    work_dir: Optional[str | Path] = None,
) -> OpenEMSResult:
    """Run a 3D openEMS FDTD simulation for a single-conductor 2-port through-line (e.g. tapped line)."""
    import openEMS

    sig = [p for p in spec.ports if p.role == "signal"]
    if len(sig) != 2:
        raise ValueError(f"Expected 2 signal ports for through-line simulation, got {len(sig)}")
    p1, p2 = sig[0], sig[1]

    t0 = time.perf_counter()
    cw, ch = spec.cell_size_um
    def_f0, def_f1, def_freqs = default_freq_sweep(stackup)
    f_lo = def_f0 if f_start_hz is None else f_start_hz
    f_hi = def_f1 if f_stop_hz is None else f_stop_hz
    f_list = tuple(def_freqs if freqs_ghz is None else freqs_ghz)
    f0 = 0.5 * (f_lo + f_hi)
    fc = 0.5 * (f_hi - f_lo)
    eff_end = min(end_criteria, 3e-6) if stackup.substrate.kind.startswith("pcb") else end_criteria

    FDTD = openEMS.openEMS(NrTS=max_timesteps, EndCriteria=eff_end)
    FDTD.SetGaussExcite(f0, fc)
    FDTD.SetBoundaryCond(["MUR", "MUR", "MUR", "MUR", "MUR", "MUR"])

    CSX, mesh, x_kl, y_kl, z_cm, z_bot, z_top = _build_csxcad_base(
        spec, stackup, f0, substrate_sigma, substrate_eps_r, oxide_eps_r
    )
    FDTD.SetCSX(CSX)
    pri_l = stackup.get_layer(stackup.primary_layer)
    sec_l = stackup.get_layer(stackup.secondary_layer)
    if stackup.substrate.kind.startswith("pcb"):
        z_gnd = -stackup.substrate.substrate_thickness_um
        z_cm.extend([
            z_gnd,
            pri_l.z_bottom_um + 0.5 * pri_l.thickness_um,
            sec_l.z_bottom_um + 0.5 * sec_l.thickness_um,
        ])
        gnd = CSX.AddMetal("SubGnd")
        gnd.AddBox(
            [-0.4 * max(cw, ch), -0.4 * max(cw, ch), z_gnd],
            [cw + 0.4 * max(cw, ch), ch + 0.4 * max(cw, ch), z_gnd],
            priority=5,
        )
        hw1 = 0.5 * p1.width_um
        hw2 = 0.5 * p2.width_um
        dx = max(2.0, 0.02 * cw)
        x1_lo = 0.0 if p1.xy[0] <= 0.5 * cw else cw - dx
        x1_hi = x1_lo + dx
        x2_lo = 0.0 if p2.xy[0] <= 0.5 * cw else cw - dx
        x2_hi = x2_lo + dx
        x_kl.extend([x1_lo, x1_hi, x2_lo, x2_hi])
        p1_l = stackup.get_layer(p1.layer)
        p2_l = stackup.get_layer(p2.layer)
        port1 = FDTD.AddLumpedPort(
            port_nr=1, R=50.0,
            start=[x1_lo, p1.xy[1] - hw1, z_gnd],
            stop=[x1_hi, p1.xy[1] + hw1, p1_l.z_bottom_um],
            p_dir="z", excite=1.0, priority=15,
        )
        port2 = FDTD.AddLumpedPort(
            port_nr=2, R=50.0,
            start=[x2_lo, p2.xy[1] - hw2, z_gnd],
            stop=[x2_hi, p2.xy[1] + hw2, p2_l.z_bottom_um],
            p_dir="z", excite=0.0, priority=15,
        )
    else:
        w_g = p1.width_um
        y_g = ch - 0.5 * w_g
        gnd_mat = CSX.AddMetal("CoplanarReturn")
        gnd_mat.AddBox(
            [0.0, y_g - 0.5 * w_g, pri_l.z_bottom_um],
            [cw, y_g + 0.5 * w_g, pri_l.z_bottom_um + pri_l.thickness_um],
            priority=10,
        )
        y_kl.extend([y_g - 0.5 * w_g, y_g + 0.5 * w_g])
        PortCls = type(p1)
        g1 = PortCls("G1", p1.side, (p1.xy[0], y_g), pri_l.name, w_g, p1.angle_deg, "signal", "gnd_ret")
        g2 = PortCls("G2", p2.side, (p2.xy[0], y_g), pri_l.name, w_g, p2.angle_deg, "signal", "gnd_ret")
        port_mat = CSX.AddMetal("PortLeads")
        port1 = _add_differential_port(FDTD, CSX, port_mat, stackup, cw, ch, 1, p1, g1, 1.0, x_kl, y_kl)
        port2 = _add_differential_port(FDTD, CSX, port_mat, stackup, cw, ch, 2, p2, g2, 0.0, x_kl, y_kl)
    mesh_cells = _finalize_mesh(mesh, stackup, cw, ch, x_kl, y_kl, z_cm, z_bot, z_top)

    tmp = tempfile.TemporaryDirectory() if work_dir is None else None
    sim_path = tmp.name if tmp is not None else str(work_dir)
    Path(sim_path).mkdir(parents=True, exist_ok=True)
    orig_cwd = os.getcwd()
    try:
        FDTD.Run(sim_path, verbose=0)
        freqs_hz = np.asarray(f_list, dtype=float) * 1e9
        port1.CalcPort(sim_path, freqs_hz)
        port2.CalcPort(sim_path, freqs_hz)
    finally:
        os.chdir(orig_cwd)
        if tmp is not None:
            tmp.cleanup()

    elapsed = time.perf_counter() - t0
    u1_inc = np.asarray(port1.uf_inc)
    s11 = np.asarray(port1.uf_ref) / u1_inc
    s21 = np.asarray(port2.uf_ref) / u1_inc
    return _build_2port_openems_result(
        spec, stackup, f_list, s11, s21, True, elapsed, mesh_cells
    )


@dataclass
class FittedPiReport:
    """Equivalent pi-model fitted to openEMS broadband Z11(f) and S11(f)."""

    params: PiModelParams
    z_rel_rmse_pct: float
    q_rmse: float
    fitted_s11_db: List[float]
    fitted_q: List[float]
    s11_rmse_pct: float = 0.0


def fit_pi_model_to_openems(
    em: OpenEMSResult,
    init_guess: Optional[PiModelParams] = None,
) -> FittedPiReport:
    """Fit 2-RL pi-model (or 2-section coupled pi-ladder for in-band SRF) to openEMS data."""
    freqs = np.asarray(em.freqs_ghz, dtype=float)
    z_target = np.asarray(em.z11_re, dtype=float) + 1j * np.asarray(em.z11_im, dtype=float)
    if em.abcd_b_re is not None:
        s11_target = (z_target - 50.0) / np.where(np.abs(z_target + 50.0) > 1e-9, z_target + 50.0, 1e-9)
    else:
        s11_target = np.asarray(em.s11_re, dtype=float) + 1j * np.asarray(em.s11_im, dtype=float)
    omega = 2.0 * math.pi * freqs * 1e9

    l0 = max(0.05, em.l_eff_nh[0] if em.l_eff_nh else em.l_at_1ghz_nh)
    r0 = max(0.005, init_guess.r_dc_ohm) if init_guess is not None else max(0.01, em.r_eff_ohm[0])
    td0 = init_guess.tan_delta if init_guess is not None else 0.005

    sub_srf_mask = np.ones(len(freqs), dtype=bool)
    if em.f_srf_ghz is not None:
        sub_srf_mask = freqs <= 0.75 * em.f_srf_ghz
        if np.sum(sub_srf_mask) < 4:
            sub_srf_mask = np.ones(len(freqs), dtype=bool)

    q_em = np.asarray(em.q, dtype=float)
    q_mask = sub_srf_mask & (q_em > 0.2) & (q_em < 200.0) & (z_target.imag > 0)

    def _q_residual(zp: np.ndarray) -> np.ndarray:
        if not np.any(q_mask):
            return np.empty(0, dtype=float)
        qp = np.where(zp.imag > 0, zp.imag / np.maximum(zp.real, 1e-4), 0.0)
        return 0.25 * (qp[q_mask] - q_em[q_mask]) / np.maximum(q_em[q_mask], 1.0)

    use_two_sec = (em.f_srf_ghz is not None and em.f_srf_ghz > 0.1) or (freqs[-1] <= 6.0 and l0 > 2.0)
    if use_two_sec:
        f_srf_est = em.f_srf_ghz if (em.f_srf_ghz is not None and em.f_srf_ghz > 0.1) else (freqs[-1] * 1.15)
        c_tot_ff = 1.0 / ((2.0 * math.pi * f_srf_est * 1e9) ** 2 * (l0 * 1e-9)) * 1e15

        def eval_z_2sec(x: np.ndarray) -> np.ndarray:
            la, lb_v, k_ab = x[0] * 1e-9, x[1] * 1e-9, x[2]
            r_dc, r1, l1 = x[3], x[4], x[5] * 1e-9
            cp1, cp2, cmid, cin, tan_d = x[6] * 1e-15, x[7] * 1e-15, x[8] * 1e-15, x[9] * 1e-15, x[10]
            z_sk = (r1 * (1j * omega * l1)) / (r1 + 1j * omega * l1)
            za = 0.5 * (r_dc + z_sk) + 1j * omega * la
            zb = 0.5 * (r_dc + z_sk) + 1j * omega * lb_v
            zm = 1j * omega * k_ab * math.sqrt(la * lb_v)
            dz = za * zb - zm * zm
            yaa = zb / dz + omega * cp1 * (tan_d + 1j)
            ybb = za / dz + omega * cp2 * (tan_d + 1j)
            yab = -zm / dz
            y_mid = omega * cmid * (tan_d + 1j)
            y_in = omega * cin * (tan_d + 1j)
            ratio = (yaa - yab) / (yaa + ybb - 2.0 * yab + y_mid)
            return 1.0 / (yaa * (1.0 - ratio) + yab * ratio + y_in)

        lb2 = np.array([0.05, 0.05, 0.0, 0.5 * r0, 0.0, 1e-4, 0.05, 0.05, 0.05, 0.05, 0.0], dtype=float)
        ub2 = np.array([250.0, 250.0, 0.9, 50.0, 200.0, 50.0, 50000.0, 50000.0, 50000.0, 50000.0, 0.1], dtype=float)
        best_sol = None
        best_cost = 1e18
        for c_scale in (0.25, 0.55, 1.0):
            for k_init in (0.05, 0.35):
                x0_2 = np.array([0.48 * l0, 0.48 * l0, k_init, r0, 0.5, 0.05 * l0, 0.2 * c_tot_ff * c_scale, 0.2 * c_tot_ff * c_scale, 0.8 * c_tot_ff * c_scale, 0.3 * c_tot_ff * c_scale, max(1e-4, td0)], dtype=float)

                def res2(x: np.ndarray) -> np.ndarray:
                    zp = eval_z_2sec(x)
                    s11p = (zp - 50.0) / (zp + 50.0)
                    return np.concatenate([(s11p.real - s11_target.real), (s11p.imag - s11_target.imag), _q_residual(zp)])

                sol2 = least_squares(res2, np.clip(x0_2, lb2, ub2), bounds=(lb2, ub2), max_nfev=450)
                if sol2.cost < best_cost:
                    best_cost = sol2.cost
                    best_sol = sol2
        xf = best_sol.x
        z_fit = eval_z_2sec(xf)
        s11_fit = (z_fit - 50.0) / (z_fit + 50.0)
        s11_rmse = float(np.sqrt(np.mean(np.abs(s11_fit - s11_target) ** 2)) * 100.0)

        if em.abcd_b_re is not None and len(em.l_eff_nh) >= 2 and em.l_eff_nh[-1] < 0.92 * em.l_eff_nh[0]:
            def _eval_tline(xt: np.ndarray, two_sec: bool) -> np.ndarray:
                la_t, lb_t = xt[0] * 1e-9, xt[1] * 1e-9
                r_dc_t, r1_t, l1_t = xt[2], xt[3], xt[4] * 1e-9
                cmid_t, tan_dt = xt[5] * 1e-15, xt[6]
                z_sk_t = (r1_t * (1j * omega * l1_t)) / (r1_t + 1j * omega * l1_t)
                za_t = 0.5 * (r_dc_t + z_sk_t) + 1j * omega * la_t
                zb_t = 0.5 * (r_dc_t + z_sk_t) + 1j * omega * lb_t
                y_midt = omega * cmid_t * (tan_dt + 1j)
                if not two_sec:
                    return za_t + zb_t + za_t * zb_t * y_midt
                zh = 0.5 * (za_t + zb_t)
                yh = 0.5 * y_midt
                a1 = 1.0 + zh * yh
                b1 = zh * (2.0 + zh * yh)
                return 2.0 * a1 * b1

            lb_t = np.array([0.05, 0.05, 0.2 * r0, 0.0, 1e-4, 0.05, 0.0], dtype=float)
            ub_t = np.array([250.0, 250.0, 50.0, 200.0, 50.0, 50000.0, 0.1], dtype=float)
            for two_sec in (False, True):
                best_t = None
                for c_init in (200.0, 1000.0, 3000.0):
                    x0_t = np.array([0.5 * l0, 0.5 * l0, r0, 0.5, 0.05 * l0, c_init, max(1e-4, td0)], dtype=float)

                    def res_t(xt: np.ndarray, ts: bool = two_sec) -> np.ndarray:
                        zp = _eval_tline(xt, ts)
                        s11p = (zp - 50.0) / (zp + 50.0)
                        return np.concatenate([(s11p.real - s11_target.real), (s11p.imag - s11_target.imag), _q_residual(zp)])

                    sol_t = least_squares(res_t, np.clip(x0_t, lb_t, ub_t), bounds=(lb_t, ub_t), max_nfev=450)
                    if best_t is None or sol_t.cost < best_t.cost:
                        best_t = sol_t
                zf_t = _eval_tline(best_t.x, two_sec)
                s11f_t = (zf_t - 50.0) / (zf_t + 50.0)
                s11_rmse_t = float(np.sqrt(np.mean(np.abs(s11f_t - s11_target) ** 2)) * 100.0)
                if s11_rmse_t < s11_rmse:
                    xt = best_t.x
                    z_fit, s11_fit, s11_rmse = zf_t, s11f_t, s11_rmse_t
                    xf = np.array([xt[0], xt[1], 0.0, xt[2], xt[3], xt[4], 0.0, 0.0, xt[5], 0.0, xt[6]], dtype=float)

        # 3-section distributed pi-ladder fallback for multi-resonance PCB coils (e.g. 3T FR-4)
        if s11_rmse > 1.5 and em.f_srf_ghz is not None:
            def eval_z_3sec(x3: np.ndarray) -> np.ndarray:
                l1, l2, l3 = x3[0] * 1e-9, x3[1] * 1e-9, x3[2] * 1e-9
                r_dc, r1, l_sk = x3[3], x3[4], x3[5] * 1e-9
                cp1, cp2, cp3 = x3[6] * 1e-15, x3[7] * 1e-15, x3[8] * 1e-15
                cm1, cm2, cin, td = x3[9] * 1e-15, x3[10] * 1e-15, x3[11] * 1e-15, x3[12]
                z_sk = (r1 * (1j * omega * l_sk)) / (r1 + 1j * omega * l_sk)
                r_seg = (r_dc + z_sk) / 3.0
                y1 = 1.0 / (r_seg + 1j * omega * l1) + omega * cp1 * (td + 1j)
                y2 = 1.0 / (r_seg + 1j * omega * l2) + omega * cp2 * (td + 1j)
                y3 = 1.0 / (r_seg + 1j * omega * l3) + omega * cp3 * (td + 1j)
                y_n2 = y3 + omega * cm2 * (td + 1j)
                y_to_n1 = 1.0 / (1.0 / y2 + 1.0 / y_n2) + omega * cm1 * (td + 1j)
                return 1.0 / (1.0 / (1.0 / y1 + 1.0 / y_to_n1) + omega * cin * (td + 1j))

            lb3 = np.array([0.05, 0.05, 0.05, 0.001, 0.0, 1e-4, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.0], dtype=float)
            ub3 = np.array([200.0, 200.0, 200.0, 50.0, 200.0, 50.0, 50000.0, 50000.0, 50000.0, 50000.0, 50000.0, 50000.0, 0.1], dtype=float)
            best3 = None
            for cs in (0.3, 0.7, 1.2):
                x0_3 = np.array([0.33 * l0, 0.33 * l0, 0.33 * l0, max(r0, 0.05), 0.5, 0.05 * l0, 0.1 * c_tot_ff * cs, 0.1 * c_tot_ff * cs, 0.1 * c_tot_ff * cs, 0.4 * c_tot_ff * cs, 0.4 * c_tot_ff * cs, 0.2 * c_tot_ff * cs, 0.005], dtype=float)
                def res3(x3: np.ndarray) -> np.ndarray:
                    zp = eval_z_3sec(x3)
                    s11p = (zp - 50.0) / (zp + 50.0)
                    return np.concatenate([(s11p.real - s11_target.real), (s11p.imag - s11_target.imag), _q_residual(zp)])
                sol3 = least_squares(res3, np.clip(x0_3, lb3, ub3), bounds=(lb3, ub3), max_nfev=500)
                if best3 is None or sol3.cost < best3.cost:
                    best3 = sol3
            zf3 = eval_z_3sec(best3.x)
            s11f3 = (zf3 - 50.0) / (zf3 + 50.0)
            s11_rmse3 = float(np.sqrt(np.mean(np.abs(s11f3 - s11_target) ** 2)) * 100.0)
            if s11_rmse3 < s11_rmse:
                x3 = best3.x
                z_fit, s11_fit, s11_rmse = zf3, s11f3, s11_rmse3
                xf = np.array([x3[0], x3[1] + x3[2], 0.0, x3[3], x3[4], x3[5], x3[6], x3[7], x3[9] + x3[10], x3[11], x3[12]], dtype=float)

        q_fit = np.where(z_fit.imag > 0, z_fit.imag / np.maximum(z_fit.real, 1e-4), 0.0)
        z_p_band = z_fit[sub_srf_mask]
        z_t_band = z_target[sub_srf_mask]
        z_rel_rmse = float(np.sqrt(np.mean(np.abs(z_p_band - z_t_band) ** 2)) / np.sqrt(np.mean(np.abs(z_t_band) ** 2)) * 100.0)
        q_em = np.asarray(em.q, dtype=float)
        q_band = sub_srf_mask & (q_em < 500.0)
        q_rmse = float(np.sqrt(np.mean((q_fit[q_band] - q_em[q_band]) ** 2))) if np.any(q_band) else 0.0
        l_tot_nh = float(xf[0] + xf[1] + 2.0 * xf[2] * math.sqrt(xf[0] * xf[1]))
        c_eff_f = (xf[6] + 0.5 * xf[8] + xf[9]) * 1e-15
        f_srf_ghz = 1.0 / (2.0 * math.pi * math.sqrt(max(l_tot_nh * 1e-9 * c_eff_f, 1e-30))) / 1e9
        params = PiModelParams(
            l_s_nh=round(float(xf[0]), 4),
            r_dc_ohm=round(float(xf[3]), 4),
            r_skin_ohm_per_sqrt_ghz=round(float(0.3 * xf[4]), 4),
            c_p_ff=round(float(xf[6]), 2),
            c_ox_ff=round(float(xf[9]), 2),
            r_sub_ohm=0.0,
            k_coupling=em.k_coupling if em.k_coupling is not None else 0.0,
            f_srf_ghz=round(float(em.f_srf_ghz or f_srf_ghz), 2),
            wire_length_um=init_guess.wire_length_um if init_guess else 0.0,
            metal_area_um2=init_guess.metal_area_um2 if init_guess else 0.0,
            tan_delta=round(float(xf[10]), 5),
            r_skin1_ohm=round(float(xf[4]), 4),
            l_skin1_nh=round(float(xf[5]), 4),
            l_s2_nh=round(float(xf[1]), 4),
            k_sec=round(float(xf[2]), 3),
            c_mid_ff=round(float(xf[8]), 2),
        )
    else:
        cp0 = max(0.5, init_guess.c_p_ff * 0.5) if init_guess is not None else 5.0
        cox0 = max(0.5, init_guess.c_ox_ff * 0.5) if init_guess is not None else 15.0
        rsub0 = init_guess.r_sub_ohm if (init_guess is not None and init_guess.r_sub_ohm > 0) else 200.0

        # x = [ls_nh, r_dc, r_sk1, l_sk1_nh, r_sk2, l_sk2_nh, cp_ff, cox_ff, r_sub, tan_delta]
        x0 = np.array([0.85 * l0, r0, max(0.2, r0), 0.1 * l0, max(1.0, 3.0 * r0), 0.05 * l0, cp0, cox0, rsub0, td0], dtype=float)
        lb = np.array([0.01, 0.5 * r0, 0.0, 1e-4, 0.0, 1e-4, 0.05, 0.05, 0.0, 0.0], dtype=float)
        ub = np.array([500.0, 50.0, 500.0, 100.0, 2000.0, 100.0, 50000.0, 50000.0, 20000.0, 0.2], dtype=float)

        def eval_z_in(x: np.ndarray) -> np.ndarray:
            ls = x[0] * 1e-9
            r_dc, r1, l1, r2, l2 = x[1], x[2], x[3] * 1e-9, x[4], x[5] * 1e-9
            c_p, c_ox, r_sub, tan_d = x[6] * 1e-15, x[7] * 1e-15, max(float(x[8]), 1e-3), x[9]
            z_sk1 = (r1 * (1j * omega * l1)) / (r1 + 1j * omega * l1)
            z_sk2 = (r2 * (1j * omega * l2)) / (r2 + 1j * omega * l2)
            z_ser = r_dc + 1j * omega * ls + z_sk1 + z_sk2
            y_ser = 1.0 / z_ser + omega * c_p * (tan_d + 1j)
            y_cox = omega * c_ox * (tan_d + 1j)
            y_sub = 1.0 / (1.0 / y_cox + r_sub)
            return 1.0 / (y_ser + y_sub)

        def residual(x: np.ndarray) -> np.ndarray:
            z_pred = eval_z_in(x)
            s11_pred = (z_pred - 50.0) / (z_pred + 50.0)
            scale = np.maximum(np.abs(z_target), 1.0)
            return np.concatenate([
                (s11_pred.real - s11_target.real) * 2.0,
                (s11_pred.imag - s11_target.imag) * 2.0,
                (z_pred.real - z_target.real) / scale,
                (z_pred.imag - z_target.imag) / scale,
                _q_residual(z_pred),
            ])

        sol = least_squares(residual, np.clip(x0, lb, ub), bounds=(lb, ub), max_nfev=600)
        xf = sol.x
        z_fit = eval_z_in(xf)
        s11_fit = (z_fit - 50.0) / (z_fit + 50.0)
        q_fit = np.where(z_fit.imag > 0, z_fit.imag / np.maximum(z_fit.real, 1e-4), 0.0)

        z_rel_rmse = float(np.sqrt(np.mean(np.abs(z_fit - z_target) ** 2)) / np.sqrt(np.mean(np.abs(z_target) ** 2)) * 100.0)
        s11_rmse = float(np.sqrt(np.mean(np.abs(s11_fit - s11_target) ** 2)) * 100.0)
        q_em = np.asarray(em.q, dtype=float)
        q_rmse = float(np.sqrt(np.mean((q_fit - q_em) ** 2)))

        c_eff_f = (xf[6] + 0.5 * xf[7]) * 1e-15
        f_srf_ghz = 1.0 / (2.0 * math.pi * math.sqrt(max((xf[0] + xf[3] + xf[5]) * 1e-9 * c_eff_f, 1e-30))) / 1e9
        r_skin_equiv = float((xf[2] * (2 * math.pi * 1e9 * xf[3] * 1e-9) ** 2) / (xf[2] ** 2 + (2 * math.pi * 1e9 * xf[3] * 1e-9) ** 2))
        params = PiModelParams(
            l_s_nh=round(float(xf[0]), 4),
            r_dc_ohm=round(float(xf[1]), 4),
            r_skin_ohm_per_sqrt_ghz=round(r_skin_equiv, 4),
            c_p_ff=round(float(xf[6]), 2),
            c_ox_ff=round(float(xf[7]), 2),
            r_sub_ohm=round(float(xf[8]), 1),
            k_coupling=em.k_coupling if em.k_coupling is not None else 0.0,
            f_srf_ghz=round(float(f_srf_ghz), 2),
            wire_length_um=init_guess.wire_length_um if init_guess else 0.0,
            metal_area_um2=init_guess.metal_area_um2 if init_guess else 0.0,
            tan_delta=round(float(xf[9]), 5),
            r_skin1_ohm=round(float(xf[2]), 4),
            l_skin1_nh=round(float(xf[3]), 4),
            r_skin2_ohm=round(float(xf[4]), 4),
            l_skin2_nh=round(float(xf[5]), 4),
        )

    return FittedPiReport(
        params=params,
        z_rel_rmse_pct=round(z_rel_rmse, 2),
        q_rmse=round(q_rmse, 2),
        fitted_s11_db=[round(float(20.0 * math.log10(max(abs(v), 1e-6))), 3) for v in s11_fit],
        fitted_q=[round(float(v), 3) for v in q_fit],
        s11_rmse_pct=round(s11_rmse, 2),
    )


@dataclass
class FittedTransformerReport:
    """2-port coupled transformer equivalent circuit fitted to openEMS broadband S/Z data."""

    params: TransformerModelParams
    z_rel_rmse_pct: float
    s11_rmse_pct: float
    s21_rmse_db: float
    q_rmse: float
    fitted_s11_db: List[float]
    fitted_s21_db: List[float]
    fitted_q: List[float]


def fit_transformer_model_to_openems(
    em: OpenEMSResult,
    init_guess: Optional[TransformerModelParams] = None,
) -> FittedTransformerReport:
    """Fit 2-port coupled transformer model (L1, L2, k, R1, R2, Cp1, Cp2, Cox1, Cox2, Rsub, Ciw) to openEMS."""
    freqs = np.asarray(em.freqs_ghz, dtype=float)
    z11_target = np.asarray(em.z11_re, dtype=float) + 1j * np.asarray(em.z11_im, dtype=float)
    omega = 2.0 * math.pi * freqs * 1e9
    y0 = 1.0 / 50.0

    has_z21 = em.z21_re is not None and em.z21_im is not None
    has_z22 = em.z22_re is not None and em.z22_im is not None
    has_s21_db = em.s21_db is not None
    z21_target = (
        np.asarray(em.z21_re, dtype=float) + 1j * np.asarray(em.z21_im, dtype=float)
        if has_z21
        else None
    )
    z22_target = (
        np.asarray(em.z22_re, dtype=float) + 1j * np.asarray(em.z22_im, dtype=float)
        if has_z22
        else None
    )
    s21_db_target = np.asarray(em.s21_db, dtype=float) if has_s21_db else None

    l1_0 = max(0.05, em.l_eff_nh[0] if em.l_eff_nh else em.l_at_1ghz_nh) if init_guess is None else max(0.05, init_guess.l1_nh)
    l2_0 = l1_0 if init_guess is None else max(0.05, init_guess.l2_nh)
    k0 = (em.k_coupling if em.k_coupling is not None else 0.7) if init_guess is None else (em.k_coupling if em.k_coupling is not None else init_guess.k_coupling)
    k0 = min(0.98, max(0.05, k0))
    r1_0 = max(0.01, em.r_eff_ohm[0]) if init_guess is None else max(0.01, init_guess.r1_dc_ohm)
    r2_0 = r1_0 if init_guess is None else max(0.01, init_guess.r2_dc_ohm)
    r1_sk1_0 = 0.5 if init_guess is None else max(0.05, init_guess.r1_skin1_ohm)
    l1_sk1_0 = 0.1 * l1_0 if init_guess is None else max(1e-3, init_guess.l1_skin1_nh)
    r1_sk2_0 = 2.0 if init_guess is None else max(0.1, init_guess.r1_skin2_ohm)
    l1_sk2_0 = 0.05 * l1_0 if init_guess is None else max(1e-3, init_guess.l1_skin2_nh)
    r2_sk1_0 = 0.5 if init_guess is None else max(0.05, init_guess.r2_skin1_ohm)
    l2_sk1_0 = 0.1 * l2_0 if init_guess is None else max(1e-3, init_guess.l2_skin1_nh)
    r2_sk2_0 = 2.0 if init_guess is None else max(0.1, init_guess.r2_skin2_ohm)
    l2_sk2_0 = 0.05 * l2_0 if init_guess is None else max(1e-3, init_guess.l2_skin2_nh)
    if em.f_srf_ghz is not None and em.f_srf_ghz > 0:
        c_tot_ff = 1.0 / ((2.0 * math.pi * em.f_srf_ghz * 1e9) ** 2 * max(l1_0 * 1e-9, 1e-12)) * 1e15
        cp1_0 = cp2_0 = max(1.0, 0.35 * c_tot_ff)
        cox1_0 = cox2_0 = max(1.0, 0.9 * c_tot_ff)
        ciw_0 = max(1.0, 0.15 * c_tot_ff)
    else:
        cp1_0 = 5.0 if init_guess is None else max(0.5, init_guess.c_p1_ff)
        cp2_0 = 5.0 if init_guess is None else max(0.5, init_guess.c_p2_ff)
        cox1_0 = 15.0 if init_guess is None else max(1.0, init_guess.c_ox1_ff)
        cox2_0 = 15.0 if init_guess is None else max(1.0, init_guess.c_ox2_ff)
        ciw_0 = 10.0 if init_guess is None else max(0.5, init_guess.c_iw_ff)
    rsub_0 = 200.0 if init_guess is None else max(10.0, init_guess.r_sub1_ohm)
    td0 = 0.0 if init_guess is None else init_guess.tan_delta

    ratio_l = l2_0 / max(l1_0, 1e-4)
    ratio_r = r2_0 / max(r1_0, 1e-4)
    s11_target = np.asarray(em.s11_re, dtype=float) + 1j * np.asarray(em.s11_im, dtype=float)
    sub_srf_mask = np.ones_like(freqs, dtype=bool) if em.f_srf_ghz is None else (freqs <= 0.7 * em.f_srf_ghz)
    q_em_xf = np.asarray(em.q, dtype=float)
    z11_target_arr = np.asarray(em.z11_re, dtype=float) + 1j * np.asarray(em.z11_im, dtype=float)
    q_mask_xf = sub_srf_mask & (q_em_xf > 0.2) & (q_em_xf < 200.0) & (z11_target_arr.imag > 0)

    def _q_residual_xf(zp: np.ndarray) -> np.ndarray:
        if not np.any(q_mask_xf):
            return np.empty(0, dtype=float)
        qp = np.where(zp.imag > 0, zp.imag / np.maximum(zp.real, 1e-4), 0.0)
        return 0.25 * (qp[q_mask_xf] - q_em_xf[q_mask_xf]) / np.maximum(q_em_xf[q_mask_xf], 1.0)
    if np.sum(sub_srf_mask) < 4:
        sub_srf_mask = np.ones_like(freqs, dtype=bool)

    # x = [l1, l2, k, r1_dc, r1_sk1, l1_sk1, r1_sk2, l1_sk2, r2_dc, r2_sk1, l2_sk1, r2_sk2, l2_sk2, cp1, cp2, cox1, cox2, r_sub, c_iw, td]
    x0 = np.array([
        0.9 * l1_0, 0.9 * l2_0, k0,
        r1_0, r1_sk1_0, l1_sk1_0, r1_sk2_0, l1_sk2_0,
        r2_0, r2_sk1_0, l2_sk1_0, r2_sk2_0, l2_sk2_0,
        cp1_0, cp2_0, cox1_0, cox2_0, rsub_0, ciw_0, td0,
    ], dtype=float)
    lb = np.array([
        0.01, 0.01, 0.01,
        0.5 * r1_0, 0.0, 1e-4, 0.0, 1e-4,
        0.5 * r2_0, 0.0, 1e-4, 0.0, 1e-4,
        0.05, 0.05, 0.05, 0.05, 0.0, 0.05, 0.0,
    ], dtype=float)
    ub = np.array([
        500.0, 500.0, 0.995,
        50.0, 500.0, 100.0, 2000.0, 100.0,
        50.0, 500.0, 100.0, 2000.0, 100.0,
        50000.0, 50000.0, 50000.0, 50000.0, 20000.0, 50000.0, 0.2,
    ], dtype=float)

    def eval_2port(x: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        l1_h, l2_h = x[0] * 1e-9, x[1] * 1e-9
        k_val = x[2]
        z_sk1 = (x[4] * 1j * omega * x[5] * 1e-9) / (x[4] + 1j * omega * x[5] * 1e-9) + (x[6] * 1j * omega * x[7] * 1e-9) / (x[6] + 1j * omega * x[7] * 1e-9)
        z_sk2 = (x[9] * 1j * omega * x[10] * 1e-9) / (x[9] + 1j * omega * x[10] * 1e-9) + (x[11] * 1j * omega * x[12] * 1e-9) / (x[11] + 1j * omega * x[12] * 1e-9)
        z1 = x[3] + z_sk1 + 1j * omega * l1_h
        z2 = x[8] + z_sk2 + 1j * omega * l2_h
        zm = 1j * omega * k_val * math.sqrt(l1_h * l2_h)
        det_z = z1 * z2 - zm * zm
        yc11 = z2 / det_z
        yc22 = z1 / det_z
        yc12 = -zm / det_z

        cp1, cp2 = x[13] * 1e-15, x[14] * 1e-15
        cox1, cox2 = x[15] * 1e-15, x[16] * 1e-15
        r_sub = max(float(x[17]), 1e-3)
        ciw = x[18] * 1e-15
        td = x[19]

        y_sub1 = 0.5 / (1.0 / (omega * cox1 * (td + 1j)) + r_sub)
        y_sub2 = 0.5 / (1.0 / (omega * cox2 * (td + 1j)) + r_sub)
        y_iw = 0.5 * omega * ciw * (td + 1j)

        y11 = yc11 + omega * cp1 * (td + 1j) + y_sub1 + y_iw
        y22 = yc22 + omega * cp2 * (td + 1j) + y_sub2 + y_iw
        y12 = yc12 - y_iw

        det_y = y11 * y22 - y12 * y12
        z11_pred = y22 / det_y
        z21_pred = -y12 / det_y
        z22_pred = y11 / det_y

        s_det = (y11 + y0) * (y22 + y0) - y12 * y12
        s11_pred = ((y0 - y11) * (y0 + y22) + y12 * y12) / s_det
        s21_pred = (-2.0 * y12 * y0) / s_det
        return z11_pred, z21_pred, z22_pred, s11_pred, s21_pred

    def residual(x: np.ndarray) -> np.ndarray:
        z11_p, z21_p, z22_p, s11_p, s21_p = eval_2port(x)
        parts: List[np.ndarray] = [
            (s11_p.real - s11_target.real) * 2.0,
            (s11_p.imag - s11_target.imag) * 2.0,
        ]
        if np.any(sub_srf_mask):
            scale11 = np.maximum(np.abs(z11_target[sub_srf_mask]), 1.0)
            parts.extend([
                (z11_p.real[sub_srf_mask] - z11_target.real[sub_srf_mask]) / scale11,
                (z11_p.imag[sub_srf_mask] - z11_target.imag[sub_srf_mask]) / scale11,
            ])
        if z21_target is not None and (z22_target is not None or abs(ratio_l - 1.0) <= 0.15):
            scale21 = np.maximum(np.abs(z21_target), 1.0)
            parts.extend([
                (z21_p.real - z21_target.real) / scale21,
                (z21_p.imag - z21_target.imag) / scale21,
            ])
        if s21_db_target is not None:
            s21_db_p = 20.0 * np.log10(np.maximum(np.abs(s21_p), 1e-6))
            parts.append((s21_db_p - s21_db_target) / 5.0)

        if z22_target is not None:
            scale22 = np.maximum(np.abs(z22_target), 1.0)
            parts.extend([
                (z22_p.real - z22_target.real) / scale22,
                (z22_p.imag - z22_target.imag) / scale22,
            ])
        else:
            parts.append(np.array([
                0.8 * ((x[1] / max(x[0], 1e-4)) - ratio_l),
                0.3 * ((x[8] / max(x[3], 1e-4)) - ratio_r),
                0.2 * ((x[14] - x[13]) / max(x[13], 1.0)),
                0.2 * ((x[16] - x[15]) / max(x[15], 1.0)),
            ]))
        if np.any(q_mask_xf):
            parts.append(_q_residual_xf(z11_p))
        return np.concatenate(parts)

    sol = least_squares(residual, np.clip(x0, lb, ub), bounds=(lb, ub), max_nfev=700)
    xf = sol.x
    z11_f, _, _, s11_f, s21_f = eval_2port(xf)
    s11_rmse_pct = float(np.sqrt(np.mean(np.abs(s11_f - s11_target) ** 2)) * 100.0)
    s21_db_fit = 20.0 * np.log10(np.maximum(np.abs(s21_f), 1e-6))

    # Distributed 6-section coupled ABCD transmission-line fallback for in-band SRF PCB transformers
    if em.f_srf_ghz is not None and s11_rmse_pct > 1.0 and s21_db_target is not None:
        c_tot_d = 1.0 / ((2.0 * math.pi * em.f_srf_ghz * 1e9) ** 2 * max(l1_0 * 1e-9, 1e-12)) * 1e15
        n_sec_d = 6
        nf_d = len(freqs)
        eye2 = np.broadcast_to(np.eye(2, dtype=complex), (nf_d, 2, 2))
        zero2 = np.zeros((nf_d, 2, 2), dtype=complex)

        def eval_dist_2p(xd: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
            l1_s = xd[0] * 1e-9 / n_sec_d
            l2_s = xd[1] * 1e-9 / n_sec_d
            k_d = xd[2]
            r1_s, r2_s, r_sk_s = xd[3] / n_sec_d, xd[4] / n_sec_d, xd[5] / n_sec_d
            cg1_s, cg2_s = xd[6] * 1e-15 / n_sec_d, xd[7] * 1e-15 / n_sec_d
            ciw_s = xd[8] * 1e-15 / n_sec_d
            r_sub_d, td_d = max(float(xd[9]), 1e-3), xd[10]
            cp1_d, cp2_d, cp12_d = xd[11] * 1e-15, xd[12] * 1e-15, xd[13] * 1e-15
            l_lead_d = xd[14] * 1e-9

            z1s = r1_s + r_sk_s * np.sqrt(freqs) + 1j * omega * l1_s
            z2s = r2_s + r_sk_s * np.sqrt(freqs) + 1j * omega * l2_s
            zms = 1j * omega * k_d * math.sqrt(l1_s * l2_s)
            yg1 = 1.0 / (1.0 / (omega * cg1_s * (td_d + 1j)) + r_sub_d * n_sec_d)
            yg2 = 1.0 / (1.0 / (omega * cg2_s * (td_d + 1j)) + r_sub_d * n_sec_d)
            yiw_s = omega * ciw_s * (td_d + 1j)

            z_ser = np.zeros((nf_d, 2, 2), dtype=complex)
            z_ser[:, 0, 0] = z1s
            z_ser[:, 1, 1] = z2s
            z_ser[:, 0, 1] = z_ser[:, 1, 0] = zms
            y_sh = np.zeros((nf_d, 2, 2), dtype=complex)
            y_sh[:, 0, 0] = yg1 + yiw_s
            y_sh[:, 1, 1] = yg2 + yiw_s
            y_sh[:, 0, 1] = y_sh[:, 1, 0] = -yiw_s

            m_y = np.block([[eye2, zero2], [0.5 * y_sh, eye2]])
            m_z = np.block([[eye2, z_ser], [zero2, eye2]])
            m_tot = np.linalg.matrix_power(m_y @ m_z @ m_y, n_sec_d)
            y_in = m_tot[:, 2:, 2:] @ np.linalg.inv(m_tot[:, :2, 2:])
            y_in[:, 0, 0] += omega * (cp1_d + cp12_d) * (td_d + 1j)
            y_in[:, 1, 1] += omega * (cp2_d + cp12_d) * (td_d + 1j)
            y_in[:, 0, 1] -= omega * cp12_d * (td_d + 1j)
            y_in[:, 1, 0] -= omega * cp12_d * (td_d + 1j)
            if l_lead_d > 0.0:
                z_in = np.linalg.inv(y_in)
                z_in[:, 0, 0] += 1j * omega * l_lead_d
                z_in[:, 1, 1] += 1j * omega * l_lead_d
                y_in = np.linalg.inv(z_in)

            y00, y11_d, y01 = y_in[:, 0, 0], y_in[:, 1, 1], y_in[:, 0, 1]
            det_yr = y00 * y11_d - y01 * y01
            z11_d = y11_d / det_yr
            sd = (y00 + y0) * (y11_d + y0) - y01 * y01
            s11_d = ((y0 - y00) * (y0 + y11_d) + y01 * y01) / sd
            s21_d = (-2.0 * y01 * y0) / sd
            return z11_d, s11_d, s21_d

        lb_d = np.array([
            0.4 * l1_0, 0.4 * l2_0, 0.2, 0.2 * r1_0, 0.2 * r2_0, 0.0,
            1.0, 1.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
        ], dtype=float)
        ub_d = np.array([
            max(200.0, 4.0 * l1_0), max(200.0, 4.0 * l2_0), 0.99, max(20.0, 4.0 * r1_0), max(20.0, 4.0 * r2_0), 50.0,
            50000.0, 50000.0, 50000.0, 500.0, 0.1, 10000.0, 10000.0, 10000.0, 10.0,
        ], dtype=float)
        best_d = None
        for ciw_r in (0.5, 2.0, 6.0):
            x0_d = np.array([
                l1_0, l2_0, k0, r1_0, r2_0, 1.0,
                0.4 * c_tot_d, 0.4 * c_tot_d, ciw_r * c_tot_d,
                5.0, max(1e-4, td0), 10.0, 10.0, 10.0, 0.5,
            ], dtype=float)
            def res_d(xd: np.ndarray) -> np.ndarray:
                z11p, s11p, s21p = eval_dist_2p(xd)
                s21db = 20.0 * np.log10(np.maximum(np.abs(s21p), 1e-6))
                return np.concatenate([
                    (s11p.real - s11_target.real) * 3.0,
                    (s11p.imag - s11_target.imag) * 3.0,
                    (s21db - s21_db_target) / 15.0,
                    _q_residual_xf(z11p),
                    np.array([0.5 * ((xd[1] / max(xd[0], 1e-4)) - ratio_l)]),
                ])
            sol_d = least_squares(res_d, np.clip(x0_d, lb_d, ub_d), bounds=(lb_d, ub_d), max_nfev=800)
            if best_d is None or sol_d.cost < best_d.cost:
                best_d = sol_d
        z11_d, s11_d, s21_d = eval_dist_2p(best_d.x)
        s11_rmse_d = float(np.sqrt(np.mean(np.abs(s11_d - s11_target) ** 2)) * 100.0)
        if s11_rmse_d < s11_rmse_pct:
            xd = best_d.x
            z11_f, s11_f, s21_f = z11_d, s11_d, s21_d
            s11_rmse_pct = s11_rmse_d
            s21_db_fit = 20.0 * np.log10(np.maximum(np.abs(s21_f), 1e-6))
            xf = np.array([
                xd[0] + xd[14], xd[1] + xd[14], xd[2], xd[3], 0.3 * xd[5], 0.05 * xd[0], 0.0, 1e-4,
                xd[4], 0.3 * xd[5], 0.05 * xd[1], 0.0, 1e-4,
                xd[11], xd[12], xd[6], xd[7], xd[9], xd[8] + xd[13], xd[10],
            ], dtype=float)

    q_fit = np.where(z11_f.imag > 0, z11_f.imag / np.maximum(z11_f.real, 1e-4), 0.0)

    z11_b_f = z11_f[sub_srf_mask]
    z11_b_t = z11_target[sub_srf_mask]
    z_rel_rmse = float(
        np.sqrt(np.mean(np.abs(z11_b_f - z11_b_t) ** 2))
        / np.sqrt(np.mean(np.abs(z11_b_t) ** 2))
        * 100.0
    )
    s21_rmse = (
        float(np.sqrt(np.mean((s21_db_fit - s21_db_target) ** 2)))
        if s21_db_target is not None
        else 0.0
    )
    q_em = np.asarray(em.q, dtype=float)
    q_band = sub_srf_mask & (q_em < 500.0)
    q_rmse = float(np.sqrt(np.mean((q_fit[q_band] - q_em[q_band]) ** 2))) if np.any(q_band) else 0.0

    c_eff1 = (xf[13] + 0.5 * xf[15] + 0.5 * xf[18]) * 1e-15
    c_eff2 = (xf[14] + 0.5 * xf[16] + 0.5 * xf[18]) * 1e-15
    f_srf1 = 1.0 / (2.0 * math.pi * math.sqrt(max((xf[0] + xf[5] + xf[7]) * 1e-9 * c_eff1, 1e-30))) / 1e9
    f_srf2 = 1.0 / (2.0 * math.pi * math.sqrt(max((xf[1] + xf[10] + xf[12]) * 1e-9 * c_eff2, 1e-30))) / 1e9
    m_nh = float(xf[2]) * math.sqrt(float(xf[0]) * float(xf[1]))
    r1_sk_eq = float((xf[4] * (2 * math.pi * 1e9 * xf[5] * 1e-9) ** 2) / (xf[4] ** 2 + (2 * math.pi * 1e9 * xf[5] * 1e-9) ** 2))
    r2_sk_eq = float((xf[9] * (2 * math.pi * 1e9 * xf[10] * 1e-9) ** 2) / (xf[9] ** 2 + (2 * math.pi * 1e9 * xf[10] * 1e-9) ** 2))

    params = TransformerModelParams(
        l1_nh=round(float(xf[0]), 4),
        l2_nh=round(float(xf[1]), 4),
        k_coupling=round(float(xf[2]), 3),
        m_nh=round(m_nh, 4),
        turns_ratio=round(math.sqrt(float(xf[1]) / max(float(xf[0]), 1e-6)), 3),
        r1_dc_ohm=round(float(xf[3]), 4),
        r1_skin_ohm_per_sqrt_ghz=round(r1_sk_eq, 4),
        r2_dc_ohm=round(float(xf[8]), 4),
        r2_skin_ohm_per_sqrt_ghz=round(r2_sk_eq, 4),
        c_p1_ff=round(float(xf[13]), 2),
        c_p2_ff=round(float(xf[14]), 2),
        c_ox1_ff=round(float(xf[15]), 2),
        c_ox2_ff=round(float(xf[16]), 2),
        r_sub1_ohm=round(float(xf[17]), 1),
        r_sub2_ohm=round(float(xf[17]), 1),
        c_iw_ff=round(float(xf[18]), 2),
        f_srf1_ghz=round(f_srf1, 2),
        f_srf2_ghz=round(f_srf2, 2),
        wire_length1_um=init_guess.wire_length1_um if init_guess else 0.0,
        wire_length2_um=init_guess.wire_length2_um if init_guess else 0.0,
        tan_delta=round(float(xf[19]), 5),
        r1_skin1_ohm=round(float(xf[4]), 4),
        l1_skin1_nh=round(float(xf[5]), 4),
        r1_skin2_ohm=round(float(xf[6]), 4),
        l1_skin2_nh=round(float(xf[7]), 4),
        r2_skin1_ohm=round(float(xf[9]), 4),
        l2_skin1_nh=round(float(xf[10]), 4),
        r2_skin2_ohm=round(float(xf[11]), 4),
        l2_skin2_nh=round(float(xf[12]), 4),
    )
    return FittedTransformerReport(
        params=params,
        z_rel_rmse_pct=round(z_rel_rmse, 2),
        s11_rmse_pct=round(s11_rmse_pct, 2),
        s21_rmse_db=round(s21_rmse, 2),
        q_rmse=round(q_rmse, 2),
        fitted_s11_db=[round(float(20.0 * math.log10(max(abs(v), 1e-6))), 3) for v in s11_f],
        fitted_s21_db=[round(float(v), 3) for v in s21_db_fit],
        fitted_q=[round(float(v), 3) for v in q_fit],
    )
