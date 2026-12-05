"""3D full-wave openEMS FDTD simulation runner and FoM extractor for PCellSpec."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple
import json
import math
import os
import tempfile

import numpy as np
from scipy.optimize import least_squares

from .geometry import PCellSpec
from .physics import PiModelParams
from .stackup import GENERIC_2L_10U_1U, Stackup


@dataclass
class OpenEMSResult:
    """Broadband S-parameters and extracted inductor FoMs from openEMS FDTD."""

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


def _polygon_bbox_points(poly_pts: np.ndarray) -> Tuple[List[float], List[float]]:
    xs = [float(p[0]) for p in poly_pts]
    ys = [float(p[1]) for p in poly_pts]
    return xs, ys


def run_openems_1port(
    spec: PCellSpec,
    stackup: Stackup = GENERIC_2L_10U_1U,
    freqs_ghz: Sequence[float] = tuple(np.linspace(0.5, 30.0, 60).round(3)),
    f_start_hz: float = 0.5e9,
    f_stop_hz: float = 30e9,
    substrate_sigma: float = 10.0,
    substrate_eps_r: float = 11.9,
    oxide_eps_r: float = 4.0,
    end_criteria: float = 1e-4,
    max_timesteps: int = 300000,
    work_dir: Optional[str | Path] = None,
) -> OpenEMSResult:
    """Run a 3D openEMS FDTD simulation for a 2-terminal (1-port) PCellSpec."""
    import time
    import CSXCAD
    import openEMS
    from CSXCAD.SmoothMeshLines import SmoothMeshLines

    sig_ports = [p for p in spec.ports if p.role == "signal"]
    if len(sig_ports) != 2:
        raise ValueError(f"run_openems_1port requires exactly 2 signal ports, got {len(sig_ports)}")
    p1, p2 = sig_ports[0], sig_ports[1]

    t0 = time.perf_counter()
    cw, ch = spec.cell_size_um
    unit = 1e-6

    f0 = 0.5 * (f_start_hz + f_stop_hz)
    fc = 0.5 * (f_stop_hz - f_start_hz)

    FDTD = openEMS.openEMS(NrTS=max_timesteps, EndCriteria=end_criteria)
    FDTD.SetGaussExcite(f0, fc)
    FDTD.SetBoundaryCond(["MUR", "MUR", "MUR", "MUR", "MUR", "MUR"])

    CSX = CSXCAD.ContinuousStructure()
    FDTD.SetCSX(CSX)
    mesh = CSX.GetGrid()
    mesh.SetDeltaUnit(unit)

    # Substrate and oxide dielectric stack
    z_sub_bot = -40.0
    z_sub_top = 0.0
    pri_l = stackup.get_layer(stackup.primary_layer)
    sec_l = stackup.get_layer(stackup.secondary_layer)
    z_ox_top = max(pri_l.z_bottom_um + pri_l.thickness_um, sec_l.z_bottom_um + sec_l.thickness_um) + 10.0

    x_pad = 60.0
    y_pad = 60.0
    x_min, x_max = -x_pad, cw + x_pad
    y_min, y_max = -y_pad, ch + y_pad
    z_air_top = z_ox_top + 60.0

    sub = CSX.AddMaterial("Silicon", epsilon=substrate_eps_r, kappa=substrate_sigma)
    sub.AddBox([x_min, y_min, z_sub_bot], [x_max, y_max, z_sub_top], priority=1)

    ox = CSX.AddMaterial("SiO2", epsilon=oxide_eps_r)
    ox.AddBox([x_min, y_min, z_sub_top], [x_max, y_max, z_ox_top], priority=2)

    # Bottom substrate ground reference
    gnd = CSX.AddMetal("SubGnd")
    gnd.AddBox([x_min, y_min, z_sub_bot], [x_max, y_max, z_sub_bot], priority=5)

    # Create conducting metal materials from Stackup sheet resistances
    metal_props: Dict[str, object] = {}
    for lname, lspec in stackup.layers.items():
        thickness_m = lspec.thickness_um * unit
        sigma = 1.0 / max(lspec.sheet_ohm_per_sq * thickness_m, 1e-12)
        mat = CSX.AddConductingSheet(lname, conductivity=sigma, thickness=thickness_m) if False else CSX.AddMaterial(
            lname, kappa=sigma
        )
        metal_props[lname] = mat

    # Extrude trace polygons and record exact trace edge coordinates so 1um gaps are never bridged
    x_key_lines: List[float] = [0.0, cw]
    y_key_lines: List[float] = [0.0, ch]
    for trace in spec.traces:
        lspec = stackup.get_layer(trace.layer)
        mat = metal_props[lspec.name]
        z0 = lspec.z_bottom_um
        z1 = z0 + lspec.thickness_um
        for poly in trace.to_polygons(lspec.gds_layer, lspec.gds_datatype):
            xs, ys = _polygon_bbox_points(poly.points)
            mat.AddLinPoly([xs, ys], "z", z0, z1 - z0, priority=10)
        hw = 0.5 * trace.width_um
        for px, py in trace.resolved_points():
            x_key_lines.extend([px - hw, px + hw])
            y_key_lines.extend([py - hw, py + hw])

    # Add vias & landing pads (model via array as an area-weighted conductive column so Yee grid never drops sub-um cuts)
    vspec = stackup.get_via()
    bot_l = stackup.get_layer(vspec.bottom_layer)
    top_l = stackup.get_layer(vspec.top_layer)
    for via in spec.vias:
        v_polys, bp, tp = via.to_polygons(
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

    # Port bridge: bring P1 and P2 onto primary layer z-band and place a differential lumped port between them
    z_p0 = pri_l.z_bottom_um
    z_p1 = pri_l.z_bottom_um + pri_l.thickness_um
    port_mat = CSX.AddMetal("PortLeads")

    # Extend both ports slightly south (-4..0 um) and bridge vertically if a port is on secondary layer
    for p in (p1, p2):
        pl = stackup.get_layer(p.layer)
        hw = 0.5 * p.width_um
        port_mat.AddBox([p.xy[0] - hw, -4.0, pl.z_bottom_um], [p.xy[0] + hw, 0.5, pl.z_bottom_um + pl.thickness_um], priority=12)
        if pl.name != pri_l.name:
            port_mat.AddBox([p.xy[0] - hw, -4.0, pl.z_bottom_um], [p.xy[0] + hw, -1.0, z_p1], priority=12)

    # Differential port spanning inner edges between p1 and p2 along x at y = -4..-1
    x_left_port = min(p1.xy[0], p2.xy[0]) + 0.5 * p1.width_um
    x_right_port = max(p1.xy[0], p2.xy[0]) - 0.5 * p2.width_um
    if x_right_port <= x_left_port:
        raise ValueError("Ports overlap horizontally; cannot place differential port")

    port = FDTD.AddLumpedPort(
        port_nr=1,
        R=50.0,
        start=[x_left_port, -4.0, z_p0],
        stop=[x_right_port, -1.0, z_p1],
        p_dir="x",
        excite=1.0,
        priority=15,
    )

    # Graded mesh: snap exact trace edges/gaps + max_res=3.0 um in core, expanding smoothly outside
    def _dedup_lines(vals: Sequence[float], min_step: float = 0.5) -> np.ndarray:
        s = sorted(set(round(float(v), 2) for v in vals))
        out = [s[0]]
        for v in s[1:]:
            if v - out[-1] >= min_step:
                out.append(v)
        return np.asarray(out, dtype=float)

    x_edges = _dedup_lines(x_key_lines + [0.0, x_left_port, x_right_port, cw])
    y_edges = _dedup_lines(y_key_lines + [-4.0, -1.0, 0.0, ch])
    x_core = SmoothMeshLines(x_edges, max_res=3.5, ratio=1.3)
    y_core = SmoothMeshLines(y_edges, max_res=3.5, ratio=1.3)
    z_core = np.unique(
        np.round(
            [
                z_sub_bot,
                -20.0,
                -5.0,
                0.0,
                sec_l.z_bottom_um,
                sec_l.z_bottom_um + sec_l.thickness_um,
                pri_l.z_bottom_um,
                pri_l.z_bottom_um + pri_l.thickness_um,
                z_ox_top,
            ],
            2,
        )
    )

    x_lines = SmoothMeshLines(np.concatenate(([x_min], x_core, [x_max])), max_res=10.0, ratio=1.35)
    y_lines = SmoothMeshLines(np.concatenate(([y_min], y_core, [y_max])), max_res=10.0, ratio=1.35)
    z_lines = SmoothMeshLines(np.concatenate(([z_sub_bot], z_core, [z_air_top])), max_res=10.0, ratio=1.35)

    mesh.SetLines("x", x_lines)
    mesh.SetLines("y", y_lines)
    mesh.SetLines("z", z_lines)

    if work_dir is None:
        tmp = tempfile.TemporaryDirectory()
        sim_path = tmp.name
    else:
        tmp = None
        sim_path = str(work_dir)
        Path(sim_path).mkdir(parents=True, exist_ok=True)

    orig_cwd = os.getcwd()
    try:
        FDTD.Run(sim_path, verbose=0)
        freqs_hz = np.asarray(freqs_ghz, dtype=float) * 1e9
        port.CalcPort(sim_path, freqs_hz)
    finally:
        os.chdir(orig_cwd)
        if tmp is not None:
            tmp.cleanup()

    elapsed = time.perf_counter() - t0
    s11 = np.asarray(port.uf_ref) / np.asarray(port.uf_inc)
    z11 = np.asarray(port.Z_in) if hasattr(port, "Z_in") else 50.0 * (1.0 + s11) / (1.0 - s11)

    omega = 2.0 * math.pi * np.asarray(freqs_ghz, dtype=float) * 1e9
    l_eff = (z11.imag / omega) * 1e9
    r_eff = z11.real
    q_arr = z11.imag / np.maximum(z11.real, 1e-9)
    s11_db = 20.0 * np.log10(np.maximum(np.abs(s11), 1e-6))

    peak_idx = int(np.argmax(q_arr))
    f_srf = None
    for i in range(len(l_eff) - 1):
        if l_eff[i] > 0 and l_eff[i + 1] <= 0:
            frac = l_eff[i] / (l_eff[i] - l_eff[i + 1])
            f_srf = round(float(freqs_ghz[i] + frac * (freqs_ghz[i + 1] - freqs_ghz[i])), 2)
            break

    idx_1g = int(np.argmin(np.abs(np.asarray(freqs_ghz) - 1.0)))

    return OpenEMSResult(
        freqs_ghz=[round(float(f), 3) for f in freqs_ghz],
        s11_db=[round(float(v), 3) for v in s11_db],
        s11_re=[round(float(v), 5) for v in s11.real],
        s11_im=[round(float(v), 5) for v in s11.imag],
        z11_re=[round(float(v), 4) for v in z11.real],
        z11_im=[round(float(v), 4) for v in z11.imag],
        l_eff_nh=[round(float(v), 4) for v in l_eff],
        r_eff_ohm=[round(float(v), 4) for v in r_eff],
        q=[round(float(v), 3) for v in q_arr],
        q_peak=round(float(q_arr[peak_idx]), 2),
        f_q_peak_ghz=round(float(freqs_ghz[peak_idx]), 2),
        l_at_1ghz_nh=round(float(l_eff[idx_1g]), 4),
        f_srf_ghz=f_srf,
        sim_time_s=round(elapsed, 2),
        mesh_cells=(len(x_lines), len(y_lines), len(z_lines)),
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
    """Fit 1-port pi-model (Ls, Rdc, Rskin, Cp, Cox, Rsub) to openEMS Z11(f)."""
    freqs = np.asarray(em.freqs_ghz, dtype=float)
    z_target = np.asarray(em.z11_re, dtype=float) + 1j * np.asarray(em.z11_im, dtype=float)
    omega = 2.0 * math.pi * freqs * 1e9

    l0 = max(0.05, em.l_at_1ghz_nh) if init_guess is None else init_guess.l_s_nh
    r0 = max(0.05, em.r_eff_ohm[0]) if init_guess is None else init_guess.r_dc_ohm
    x0 = np.array([l0, r0, 0.2, 5.0, 10.0, 200.0], dtype=float)
    lb = np.array([0.01, 0.01, 0.0, 0.1, 0.1, 10.0], dtype=float)
    ub = np.array([50.0, 20.0, 10.0, 500.0, 500.0, 5000.0], dtype=float)

    def eval_z_in(x: np.ndarray) -> np.ndarray:
        l_h = x[0] * 1e-9
        r_dc, r_sk = x[1], x[2]
        c_p = x[3] * 1e-15
        c_ox = x[4] * 1e-15
        r_sub = x[5]
        z_ser = (r_dc + r_sk * np.sqrt(freqs)) + 1j * omega * l_h
        y_ser = 1.0 / z_ser + 1j * omega * c_p
        y_sub = 1.0 / (-1j / (omega * c_ox) + r_sub)
        y11 = y_ser + y_sub
        return 1.0 / y11

    def residual(x: np.ndarray) -> np.ndarray:
        z_pred = eval_z_in(x)
        scale = np.maximum(np.abs(z_target), 1.0)
        return np.concatenate([(z_pred.real - z_target.real) / scale, (z_pred.imag - z_target.imag) / scale])

    sol = least_squares(residual, x0, bounds=(lb, ub), max_nfev=400)
    xf = sol.x
    z_fit = eval_z_in(xf)
    s11_fit = (z_fit - 50.0) / (z_fit + 50.0)
    q_fit = z_fit.imag / np.maximum(z_fit.real, 1e-9)

    z_rel_rmse = float(np.sqrt(np.mean(np.abs(z_fit - z_target) ** 2)) / np.sqrt(np.mean(np.abs(z_target) ** 2)) * 100.0)
    q_rmse = float(np.sqrt(np.mean((q_fit - np.asarray(em.q, dtype=float)) ** 2)))

    c_eff_f = (xf[3] + 0.5 * xf[4]) * 1e-15
    f_srf_ghz = 1.0 / (2.0 * math.pi * math.sqrt(max(xf[0] * 1e-9 * c_eff_f, 1e-30))) / 1e9

    params = PiModelParams(
        l_s_nh=round(float(xf[0]), 4),
        r_dc_ohm=round(float(xf[1]), 4),
        r_skin_ohm_per_sqrt_ghz=round(float(xf[2]), 4),
        c_p_ff=round(float(xf[3]), 2),
        c_ox_ff=round(float(xf[4]), 2),
        r_sub_ohm=round(float(xf[5]), 1),
        k_coupling=0.0,
        f_srf_ghz=round(float(f_srf_ghz), 2),
        wire_length_um=init_guess.wire_length_um if init_guess else 0.0,
        metal_area_um2=init_guess.metal_area_um2 if init_guess else 0.0,
    )
    return FittedPiReport(
        params=params,
        z_rel_rmse_pct=round(z_rel_rmse, 2),
        q_rmse=round(q_rmse, 2),
        fitted_s11_db=[round(float(20.0 * math.log10(max(abs(v), 1e-6))), 3) for v in s11_fit],
        fitted_q=[round(float(v), 3) for v in q_fit],
    )

