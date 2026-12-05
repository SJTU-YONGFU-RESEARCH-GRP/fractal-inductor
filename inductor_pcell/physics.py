"""Analytical PEEC / pi-equivalent circuit model and S-parameter sweep (pre-openEMS)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Tuple
import math
import numpy as np

from .geometry import PCellSpec
from .stackup import Stackup

MU0 = 4.0e-7 * math.pi
EPS0 = 8.854187817e-12


@dataclass(frozen=True)
class PiModelParams:
    """Lumped equivalent circuit parameters derived from geometry and stackup."""

    l_s_nh: float
    r_dc_ohm: float
    r_skin_ohm_per_sqrt_ghz: float
    c_p_ff: float
    c_ox_ff: float
    r_sub_ohm: float
    k_coupling: float
    f_srf_ghz: float
    wire_length_um: float
    metal_area_um2: float
    tan_delta: float = 0.0


def extract_pi_model(spec: PCellSpec, stackup: Stackup) -> PiModelParams:
    """Compute first-order physical pi-model parameters from PCellSpec geometry."""
    wire_length_um = 0.0
    r_dc_ohm = 0.0
    r_skin_coeff = 0.0
    metal_area_um2 = 0.0
    avg_width_um = stackup.default_width_um

    widths: List[float] = []
    for trace in spec.traces:
        lspec = stackup.get_layer(trace.layer)
        pts = trace.resolved_points()
        seg_len = sum(
            math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1])
            for i in range(len(pts) - 1)
        )
        wire_length_um += seg_len
        widths.append(trace.width_um)
        r_sq_seg = lspec.sheet_ohm_per_sq * (seg_len / max(trace.width_um, 1e-6))
        r_dc_ohm += r_sq_seg
        # Skin-effect multiplier from 1 GHz skin depth vs metal thickness
        rho_ohm_m = lspec.sheet_ohm_per_sq * (lspec.thickness_um * 1e-6)
        delta_1ghz_um = math.sqrt(max(rho_ohm_m, 1e-12) / (math.pi * 1e9 * MU0)) * 1e6
        skin_factor = max(0.12, (lspec.thickness_um / max(2.0 * delta_1ghz_um, 1e-6)) - 1.0)
        r_skin_coeff += skin_factor * r_sq_seg
        metal_area_um2 += sum(
            p.area() for p in trace.to_polygons(lspec.gds_layer, lspec.gds_datatype)
        )

    if widths:
        avg_width_um = sum(widths) / len(widths)

    sub = stackup.substrate
    # Via ESR contribution
    for via in spec.vias:
        n_cuts = max(1, via.rows * via.cols)
        r_dc_ohm += sub.via_resistance_ohm / n_cuts

    # Modified Grover/Wheeler-style inductance estimate for planar/loop traces
    l_m = wire_length_um * 1e-6
    w_m = avg_width_um * 1e-6
    t_m = stackup.get_layer(stackup.primary_layer).thickness_um * 1e-6
    if l_m > 0:
        l_h = (MU0 / (2.0 * math.pi)) * l_m * (math.log(2.0 * l_m / max(w_m + t_m, 1e-9)) + 0.5)
    else:
        l_h = 1e-12
    l_s_nh = max(0.01, l_h * 1e9)

    # Dielectric / oxide capacitance & substrate loss from Stackup.substrate
    pri_l = stackup.get_layer(stackup.primary_layer)
    sec_l = stackup.get_layer(stackup.secondary_layer)
    if sub.kind.startswith("pcb"):
        z_diel_um = max(sub.substrate_thickness_um, abs(pri_l.z_bottom_um - sec_l.z_bottom_um))
        c_plate_ff = (EPS0 * sub.dielectric_eps_r * (metal_area_um2 * 1e-12) / max(z_diel_um * 1e-6, 1e-9)) * 1e15
        if sub.has_bottom_ground:
            c_ox_ff = max(1.0, c_plate_ff)
            c_p_ff = max(1.0, 0.35 * c_ox_ff)
        else:
            c_ox_ff = max(1.0, 0.25 * c_plate_ff)
            c_p_ff = max(1.0, 0.85 * c_plate_ff)
        r_sub_ohm = 0.0
    else:
        z_avg_um = pri_l.z_bottom_um
        c_ox_ff = (EPS0 * sub.dielectric_eps_r * (metal_area_um2 * 1e-12) / max(z_avg_um * 1e-6, 1e-9)) * 1e15
        c_p_ff = max(1.0, 0.25 * c_ox_ff)
        r_sub_ohm = 250.0 * (10.0 / max(sub.substrate_sigma_s_per_m, 0.1)) if sub.substrate_sigma_s_per_m > 0 else 0.0

    tan_delta = sub.dielectric_loss_tangent

    # Coupling estimate for multi-winding devices
    nets = {t.net_name for t in spec.traces}
    k_coupling = 0.72 if len(nets) >= 2 else 0.0

    c_eff_f = (c_p_ff + 0.5 * c_ox_ff) * 1e-15
    f_srf_ghz = 1.0 / (2.0 * math.pi * math.sqrt(max(l_s_nh * 1e-9 * c_eff_f, 1e-30))) / 1e9

    return PiModelParams(
        l_s_nh=round(l_s_nh, 4),
        r_dc_ohm=round(r_dc_ohm, 4),
        r_skin_ohm_per_sqrt_ghz=round(r_skin_coeff, 4),
        c_p_ff=round(c_p_ff, 2),
        c_ox_ff=round(c_ox_ff, 2),
        r_sub_ohm=round(r_sub_ohm, 1),
        k_coupling=round(k_coupling, 3),
        f_srf_ghz=round(f_srf_ghz, 2),
        wire_length_um=round(wire_length_um, 2),
        metal_area_um2=round(metal_area_um2, 2),
        tan_delta=round(tan_delta, 5),
    )


def sweep_sparameters(
    params: PiModelParams,
    freqs_ghz: Tuple[float, ...] = (0.5, 1.0, 2.0, 4.0, 6.0, 8.0, 10.0, 14.0, 18.0, 22.0, 26.0, 30.0),
    z0: float = 50.0,
) -> Dict[str, List[float]]:
    """Compute broadband S11/S21 (dB), L_eff (nH), and Q(f) from the pi-model."""
    s11_db: List[float] = []
    s21_db: List[float] = []
    q_vals: List[float] = []
    l_eff_vals: List[float] = []

    l_h = params.l_s_nh * 1e-9
    c_p = params.c_p_ff * 1e-15
    c_ox = params.c_ox_ff * 1e-15

    for f_ghz in freqs_ghz:
        w = 2.0 * math.pi * f_ghz * 1e9
        r_s = params.r_dc_ohm + params.r_skin_ohm_per_sqrt_ghz * math.sqrt(f_ghz)
        z_series = complex(r_s, w * l_h)
        y_cp = complex(w * c_p * params.tan_delta, w * c_p)
        y_series = (1.0 / z_series) + y_cp

        # Substrate / dielectric shunt branch per port
        y_cox = complex(w * c_ox * params.tan_delta, max(w * c_ox, 1e-18))
        y_sub = 1.0 / ((1.0 / y_cox) + params.r_sub_ohm)
        # 2-port pi network Y-matrix
        y11 = y_series + y_sub
        y12 = -y_series
        det_y = (y11 + 1.0 / z0) ** 2 - y12 ** 2

        s11 = ((1.0 / z0 - y11) * (1.0 / z0 + y11) + y12 ** 2) / det_y
        s21 = (-2.0 * y12 / z0) / det_y

        # Differential / 1-port Z_in = 1 / y11
        z_in = 1.0 / y11
        q_f = z_in.imag / max(z_in.real, 1e-9)
        l_eff = (z_in.imag / w) * 1e9

        s11_db.append(round(20.0 * math.log10(max(abs(s11), 1e-6)), 2))
        s21_db.append(round(20.0 * math.log10(max(abs(s21), 1e-6)), 2))
        q_vals.append(round(q_f, 2))
        l_eff_vals.append(round(l_eff, 4))

    return {
        "freqs_ghz": list(freqs_ghz),
        "s11_db": s11_db,
        "s21_db": s21_db,
        "q": q_vals,
        "l_eff_nh": l_eff_vals,
    }
