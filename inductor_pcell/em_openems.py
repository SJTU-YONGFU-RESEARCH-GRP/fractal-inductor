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
from .physics import EPS0, PiModelParams, extract_pi_model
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


def default_freq_sweep(stackup: Stackup) -> Tuple[float, float, Tuple[float, ...]]:
    """Return (f_start_hz, f_stop_hz, freqs_ghz) tailored to IC vs PCB stackup scale."""
    if stackup.substrate.kind.startswith("pcb"):
        freqs = tuple(np.linspace(0.05, 5.0, 60).round(3))
        return 0.05e9, 5.0e9, freqs
    freqs = tuple(np.linspace(0.5, 30.0, 60).round(3))
    return 0.5e9, 30.0e9, freqs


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
    lead_ext = max(4.0, 0.25 * max(pa.width_um, pb.width_um))
    lead_end = max(1.0, 0.25 * lead_ext)
    overlap = max(0.5, 0.05 * max(pa.width_um, pb.width_um))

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
    min_step = max(0.5, 0.005 * max(cw, ch))

    def _dedup(vals: Sequence[float]) -> np.ndarray:
        s = sorted(set(round(float(v), 2) for v in vals))
        out = [s[0]]
        for v in s[1:]:
            if v - out[-1] >= min_step:
                out.append(v)
        return np.asarray(out, dtype=float)

    x_core = SmoothMeshLines(_dedup(x_key_lines), max_res=core_res, ratio=1.3)
    y_core = SmoothMeshLines(_dedup(y_key_lines), max_res=core_res, ratio=1.3)
    z_core = np.unique(
        np.round(
            z_core_mesh
            + [
                sec_l.z_bottom_um,
                sec_l.z_bottom_um + sec_l.thickness_um,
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
    end_criteria: float = 1e-4,
    max_timesteps: int = 300000,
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
    eff_end = min(end_criteria, 1e-5) if stackup.substrate.kind.startswith("pcb") else end_criteria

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
    """Pair 4 signal ports into (port1_a, port1_b) and (port2_a, port2_b)."""
    sig = [p for p in ports if p.role == "signal"]
    if len(sig) != 4:
        raise ValueError(f"Expected 4 signal ports for 2-port simulation, got {len(sig)}")
    by_name = {p.name: p for p in sig}
    if {"P1_P", "P1_N", "P2_P", "P2_N"}.issubset(by_name):
        return (by_name["P1_P"], by_name["P1_N"]), (by_name["P2_P"], by_name["P2_N"])
    if {"P1", "P2", "P3", "P4"}.issubset(by_name):
        p1, p2, p3, p4 = by_name["P1"], by_name["P2"], by_name["P3"], by_name["P4"]
        if p1.side == p2.side and p3.side == p4.side:
            return (p1, p2), (p3, p4)
    by_side: Dict[str, List[Port]] = {}
    for p in sig:
        by_side.setdefault(p.side, []).append(p)
    groups = [v for v in by_side.values() if len(v) == 2]
    if len(groups) == 2:
        return (groups[0][0], groups[0][1]), (groups[1][0], groups[1][1])
    return (sig[0], sig[1]), (sig[2], sig[3])


def run_openems_2port(
    spec: PCellSpec,
    stackup: Stackup = GENERIC_2L_10U_1U,
    freqs_ghz: Optional[Sequence[float]] = None,
    f_start_hz: Optional[float] = None,
    f_stop_hz: Optional[float] = None,
    substrate_sigma: Optional[float] = None,
    substrate_eps_r: Optional[float] = None,
    oxide_eps_r: Optional[float] = None,
    end_criteria: float = 1e-4,
    max_timesteps: int = 300000,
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
    eff_end = min(end_criteria, 1e-5) if stackup.substrate.kind.startswith("pcb") else end_criteria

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

    # Symmetric 2-port -> Z11, Z21: Z11 = Z0 * (1 - S11^2 + S21^2) / ((1 - S11)^2 - S21^2)
    denom = (1.0 - s11) ** 2 - s21 ** 2
    denom = np.where(np.abs(denom) > 1e-12, denom, 1e-12)
    z11 = 50.0 * (1.0 - s11 ** 2 + s21 ** 2) / denom
    z21 = 50.0 * (2.0 * s21) / denom

    omega = 2.0 * math.pi * np.asarray(f_list, dtype=float) * 1e9
    l_eff = (z11.imag / omega) * 1e9
    r_dc_floor = max(0.05, 0.5 * extract_pi_model(spec, stackup).r_dc_ohm)
    r_eff = np.maximum(z11.real, r_dc_floor)
    q_arr = np.where(z11.imag > 0, z11.imag / r_eff, 0.0)
    s11_db = 20.0 * np.log10(np.maximum(np.abs(s11), 1e-6))
    s21_db = 20.0 * np.log10(np.maximum(np.abs(s21), 1e-6))

    idx_ref = int(np.argmin(np.abs(np.asarray(f_list) - (1.0 if not stackup.substrate.kind.startswith("pcb") else 0.5))))
    k_val = float(abs(z21[idx_ref].imag) / max(abs(z11[idx_ref].imag), 1e-9))
    k_val = min(0.999, max(0.0, k_val))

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
        s21_db=[round(float(v), 3) for v in s21_db],
        k_coupling=round(k_val, 3),
    )


@dataclass
class FittedPiReport:
    """Equivalent pi-model fitted to openEMS broadband Z11(f) and S11(f)."""

    params: PiModelParams
    z_rel_rmse_pct: float
    q_rmse: float
    fitted_s11_db: List[float]
    fitted_q: List[float]


def fit_pi_model_to_openems(
    em: OpenEMSResult,
    init_guess: Optional[PiModelParams] = None,
) -> FittedPiReport:
    """Fit 1-port pi-model (Ls, Rdc, Rskin, Cp, Cox, Rsub, tan_delta) to openEMS broadband data."""
    freqs = np.asarray(em.freqs_ghz, dtype=float)
    z_target = np.asarray(em.z11_re, dtype=float) + 1j * np.asarray(em.z11_im, dtype=float)
    s11_target = np.asarray(em.s11_re, dtype=float) + 1j * np.asarray(em.s11_im, dtype=float)
    omega = 2.0 * math.pi * freqs * 1e9

    l0 = max(0.05, em.l_at_1ghz_nh) if init_guess is None else max(0.05, init_guess.l_s_nh)
    if em.l_at_1ghz_nh > 0.05:
        l0 = em.l_at_1ghz_nh
    r0 = max(0.01, em.r_eff_ohm[0]) if init_guess is None else max(0.01, init_guess.r_dc_ohm)
    td0 = init_guess.tan_delta if init_guess is not None else 0.005

    if em.f_srf_ghz is not None and em.f_srf_ghz > 0.1:
        c_eff_ff = 1.0 / ((2.0 * math.pi * em.f_srf_ghz * 1e9) ** 2 * (l0 * 1e-9)) * 1e15
        cp0 = max(0.5, 0.7 * c_eff_ff)
        cox0 = max(0.5, 0.6 * c_eff_ff)
    else:
        cp0 = init_guess.c_p_ff if init_guess is not None else 5.0
        cox0 = init_guess.c_ox_ff if init_guess is not None else 10.0

    rsub0 = init_guess.r_sub_ohm if (init_guess is not None and init_guess.r_sub_ohm > 0) else 200.0
    x0 = np.array([l0, r0, 0.15, cp0, cox0, rsub0, max(1e-4, td0)], dtype=float)
    lb = np.array([0.01, 0.001, 0.0, 0.05, 0.05, 1.0, 0.0], dtype=float)
    ub = np.array([500.0, 50.0, 20.0, 50000.0, 50000.0, 10000.0, 0.08], dtype=float)

    def eval_z_in(x: np.ndarray) -> np.ndarray:
        l_h = x[0] * 1e-9
        r_dc, r_sk = x[1], x[2]
        c_p = x[3] * 1e-15
        c_ox = x[4] * 1e-15
        r_sub = x[5]
        tan_d = x[6]
        z_ser = (r_dc + r_sk * np.sqrt(freqs)) + 1j * omega * l_h
        y_cp = omega * c_p * tan_d + 1j * omega * c_p
        y_ser = 1.0 / z_ser + y_cp
        y_cox = omega * c_ox * tan_d + 1j * omega * c_ox
        y_sub = 1.0 / (1.0 / y_cox + r_sub)
        y11 = y_ser + y_sub
        return 1.0 / y11

    sub_srf_mask = np.ones(len(freqs), dtype=bool)
    if em.f_srf_ghz is not None:
        sub_srf_mask = freqs <= 0.75 * em.f_srf_ghz
        if np.sum(sub_srf_mask) < 4:
            sub_srf_mask = np.ones(len(freqs), dtype=bool)

    def residual(x: np.ndarray) -> np.ndarray:
        z_pred = eval_z_in(x)
        s11_pred = (z_pred - 50.0) / (z_pred + 50.0)
        res_s = np.concatenate([(s11_pred.real - s11_target.real), (s11_pred.imag - s11_target.imag)])
        z_sub_p = z_pred[sub_srf_mask]
        z_sub_t = z_target[sub_srf_mask]
        scale = np.maximum(np.abs(z_sub_t), 1.0)
        res_z = np.concatenate([(z_sub_p.real - z_sub_t.real) / scale, (z_sub_p.imag - z_sub_t.imag) / scale])
        return np.concatenate([res_s, 0.5 * res_z])

    sol = least_squares(residual, np.clip(x0, lb, ub), bounds=(lb, ub), max_nfev=600)
    xf = sol.x
    z_fit = eval_z_in(xf)
    s11_fit = (z_fit - 50.0) / (z_fit + 50.0)
    q_fit = np.where(z_fit.imag > 0, z_fit.imag / np.maximum(z_fit.real, 1e-4), 0.0)

    # Evaluate relative impedance error in the inductive operating band (f <= 0.75 * f_SRF)
    z_p_band = z_fit[sub_srf_mask]
    z_t_band = z_target[sub_srf_mask]
    z_rel_rmse = float(np.sqrt(np.mean(np.abs(z_p_band - z_t_band) ** 2)) / np.sqrt(np.mean(np.abs(z_t_band) ** 2)) * 100.0)
    q_em = np.asarray(em.q, dtype=float)
    q_band = sub_srf_mask & (q_em < 500.0)
    q_rmse = float(np.sqrt(np.mean((q_fit[q_band] - q_em[q_band]) ** 2))) if np.any(q_band) else 0.0

    c_eff_f = (xf[3] + 0.5 * xf[4]) * 1e-15
    f_srf_ghz = 1.0 / (2.0 * math.pi * math.sqrt(max(xf[0] * 1e-9 * c_eff_f, 1e-30))) / 1e9

    params = PiModelParams(
        l_s_nh=round(float(xf[0]), 4),
        r_dc_ohm=round(float(xf[1]), 4),
        r_skin_ohm_per_sqrt_ghz=round(float(xf[2]), 4),
        c_p_ff=round(float(xf[3]), 2),
        c_ox_ff=round(float(xf[4]), 2),
        r_sub_ohm=round(float(xf[5]), 1),
        k_coupling=em.k_coupling if em.k_coupling is not None else 0.0,
        f_srf_ghz=round(float(f_srf_ghz), 2),
        wire_length_um=init_guess.wire_length_um if init_guess else 0.0,
        metal_area_um2=init_guess.metal_area_um2 if init_guess else 0.0,
        tan_delta=round(float(xf[6]), 5),
    )
    return FittedPiReport(
        params=params,
        z_rel_rmse_pct=round(z_rel_rmse, 2),
        q_rmse=round(q_rmse, 2),
        fitted_s11_db=[round(float(20.0 * math.log10(max(abs(v), 1e-6))), 3) for v in s11_fit],
        fitted_q=[round(float(v), 3) for v in q_fit],
    )
