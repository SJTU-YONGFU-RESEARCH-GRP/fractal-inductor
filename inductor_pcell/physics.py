"""Analytical 3D PEEC / 2-RL pi-equivalent and 2-port transformer circuit models."""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence, Tuple
import math
import numpy as np

from .geometry import PCellSpec, TracePath, ViaArray
from .stackup import Stackup

MU0 = 4.0e-7 * math.pi
EPS0 = 8.854187817e-12

_GP, _GW = np.polynomial.legendre.leggauss(4)
_GT = 0.5 * (_GP + 1.0)
_GWT = 0.5 * _GW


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
    # 2-RL passive skin-effect / eddy-current ladder parameters
    r_skin1_ohm: float = 0.0
    l_skin1_nh: float = 0.0
    r_skin2_ohm: float = 0.0
    l_skin2_nh: float = 0.0
    # Optional 2-section distributed pi-ladder (for wideband PCB resonances)
    l_s2_nh: float = 0.0
    k_sec: float = 0.0
    c_mid_ff: float = 0.0


@dataclass(frozen=True)
class TransformerModelParams:
    """2-port coupled transformer lumped equivalent circuit parameters."""

    l1_nh: float
    l2_nh: float
    k_coupling: float
    m_nh: float
    turns_ratio: float
    r1_dc_ohm: float
    r1_skin_ohm_per_sqrt_ghz: float
    r2_dc_ohm: float
    r2_skin_ohm_per_sqrt_ghz: float
    c_p1_ff: float
    c_p2_ff: float
    c_ox1_ff: float
    c_ox2_ff: float
    r_sub1_ohm: float
    r_sub2_ohm: float
    c_iw_ff: float
    f_srf1_ghz: float
    f_srf2_ghz: float
    wire_length1_um: float
    wire_length2_um: float
    tan_delta: float = 0.0
    r1_skin1_ohm: float = 0.0
    l1_skin1_nh: float = 0.0
    r1_skin2_ohm: float = 0.0
    l1_skin2_nh: float = 0.0
    r2_skin1_ohm: float = 0.0
    l2_skin1_nh: float = 0.0
    r2_skin2_ohm: float = 0.0
    l2_skin2_nh: float = 0.0


def _orient_net_traces(spec: PCellSpec, net_name: str) -> List[Tuple[TracePath, float]]:
    """Orient trace polylines along the signal-port current path for PEEC mutual signs."""
    traces = [t for t in spec.traces if t.net_name == net_name]
    sig_ports = [p for p in spec.ports if p.net_name == net_name and p.role == "signal"]
    if len(sig_ports) < 2 or len(traces) <= 1:
        return [(t, 1.0) for t in traces]

    def near(a: Tuple[float, float], b: Tuple[float, float], tol: float = 1.5) -> bool:
        return math.hypot(a[0] - b[0], a[1] - b[1]) <= tol

    vias = [v.center for v in spec.vias if v.net_name == net_name]

    def connected(a: Tuple[float, float], b: Tuple[float, float]) -> bool:
        if near(a, b):
            return True
        return any(near(a, vc, 6.0) and near(b, vc, 6.0) for vc in vias)

    ends = [(t.resolved_points()[0], t.resolved_points()[-1]) for t in traces]
    n = len(traces)
    adj: List[List[int]] = [[] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if any(connected(ends[i][a], ends[j][b]) for a in (0, 1) for b in (0, 1)):
                adj[i].append(j)
                adj[j].append(i)

    p0, p1 = sig_ports[0].xy, sig_ports[1].xy
    starts = [i for i in range(n) if near(ends[i][0], p0) or near(ends[i][1], p0)]
    goals = {i for i in range(n) if near(ends[i][0], p1) or near(ends[i][1], p1)}
    if not starts or not goals:
        return [(t, 1.0) for t in traces]

    q = deque([(s, [s]) for s in starts])
    seen = set(starts)
    path: Optional[List[int]] = None
    while q:
        cur, p = q.popleft()
        if cur in goals:
            path = p
            break
        for nxt in adj[cur]:
            if nxt not in seen:
                seen.add(nxt)
                q.append((nxt, p + [nxt]))

    if not path:
        return [(t, 1.0) for t in traces]

    oriented: List[Tuple[TracePath, float]] = []
    cur_pt = p0
    for idx in path:
        a0, a1 = ends[idx]
        d0 = math.hypot(a0[0] - cur_pt[0], a0[1] - cur_pt[1])
        d1 = math.hypot(a1[0] - cur_pt[0], a1[1] - cur_pt[1])
        if near(a0, cur_pt) or (not near(a1, cur_pt) and d0 <= d1):
            oriented.append((traces[idx], 1.0))
            cur_pt = a1
        else:
            oriented.append((traces[idx], -1.0))
            cur_pt = a0
    return oriented


def _build_peec_segments(
    spec: PCellSpec, stackup: Stackup, net_name: str
) -> List[Tuple[float, float, float, float, float, float, float, float]]:
    """Extract current-oriented 3D filament segments (x0, y0, z, dx, dy, len, w, t) for a net."""
    segs: List[Tuple[float, float, float, float, float, float, float, float]] = []
    for tr, sign in _orient_net_traces(spec, net_name):
        ls = stackup.get_layer(tr.layer)
        z = ls.z_bottom_um + 0.5 * ls.thickness_um
        pts = tr.resolved_points()
        if sign < 0:
            pts = pts[::-1]
        for i in range(len(pts) - 1):
            dx = pts[i + 1][0] - pts[i][0]
            dy = pts[i + 1][1] - pts[i][1]
            length = math.hypot(dx, dy)
            if length > 1e-6:
                segs.append((pts[i][0], pts[i][1], z, dx, dy, length, tr.width_um, ls.thickness_um))
    return segs


def _peec_mutual_nh(
    segs_a: Sequence[Tuple[float, float, float, float, float, float, float, float]],
    segs_b: Sequence[Tuple[float, float, float, float, float, float, float, float]],
    stackup: Stackup,
    same_net: bool,
) -> float:
    """Compute 3D Neumann/Greenhouse self or mutual inductance (nH) using 4-pt Gauss quadrature."""
    if not segs_a or not segs_b:
        return 0.0
    sub = stackup.substrate
    use_pcb_img = sub.kind.startswith("pcb") and sub.has_bottom_ground
    z_gnd = stackup.get_layer(stackup.secondary_layer).z_bottom_um if use_pcb_img else None

    l_tot = 0.0
    for i, (x0a, y0a, za, dxa, dya, la, wa, ta) in enumerate(segs_a):
        if same_net:
            la_m = la * 1e-6
            wt_m = (wa + ta) * 1e-6
            l_tot += (MU0 / (2.0 * math.pi)) * la_m * (
                math.log(max(2.0 * la_m / max(wt_m, 1e-9), 1.05)) + 0.5 + 0.2235 * wt_m / max(la_m, 1e-9)
            )
            if z_gnd is not None:
                dz_img = 2.0 * (za - z_gnd)
                xa_pts = x0a + _GT * dxa
                ya_pts = y0a + _GT * dya
                rx = xa_pts[:, None] - xa_pts[None, :]
                ry = ya_pts[:, None] - ya_pts[None, :]
                dist = np.sqrt(rx * rx + ry * ry + dz_img * dz_img) * 1e-6
                l_tot -= (MU0 / (4.0 * math.pi)) * (la_m * la_m) * float(np.sum((_GWT[:, None] * _GWT[None, :]) / dist))

        j_start = i + 1 if same_net else 0
        for j in range(j_start, len(segs_b)):
            x0b, y0b, zb, dxb, dyb, _, wb, tb = segs_b[j]
            dot = dxa * dxb + dya * dyb
            if abs(dot) < 1e-9:
                continue
            rx = (x0a + _GT * dxa)[:, None] - (x0b + _GT * dxb)[None, :]
            ry = (y0a + _GT * dya)[:, None] - (y0b + _GT * dyb)[None, :]
            dz = za - zb
            gmr2 = (0.2235 * 0.5 * (wa + ta + wb + tb)) ** 2
            dist = np.sqrt(rx * rx + ry * ry + dz * dz + 0.1 * gmr2) * 1e-6
            m_ij = (MU0 / (4.0 * math.pi)) * (dot * 1e-12) * float(np.sum((_GWT[:, None] * _GWT[None, :]) / dist))
            if z_gnd is not None:
                dz_img = za + zb - 2.0 * z_gnd
                dist_img = np.sqrt(rx * rx + ry * ry + dz_img * dz_img) * 1e-6
                m_ij -= (MU0 / (4.0 * math.pi)) * (dot * 1e-12) * float(np.sum((_GWT[:, None] * _GWT[None, :]) / dist_img))
            l_tot += (2.0 if same_net else 1.0) * m_ij

    return l_tot * 1e9


def _ordered_signal_nets(spec: PCellSpec) -> List[str]:
    nets: List[str] = []
    for p in spec.ports:
        if p.role == "signal" and p.net_name not in nets:
            nets.append(p.net_name)
    for t in spec.traces:
        if t.net_name not in nets:
            nets.append(t.net_name)
    return nets


def _compute_winding_branch(
    spec: PCellSpec,
    traces: Sequence[TracePath],
    vias: Sequence[ViaArray],
    stackup: Stackup,
    net_name: Optional[str] = None,
) -> Dict[str, float]:
    """Compute physical length, resistance, 3D PEEC inductance, and oxide/sub parasitics."""
    wire_length_um = 0.0
    r_dc_ohm = 0.0
    r_skin_coeff = 0.0
    metal_area_um2 = 0.0
    z_weighted = 0.0

    for trace in traces:
        lspec = stackup.get_layer(trace.layer)
        pts = trace.resolved_points()
        seg_len = sum(
            math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1])
            for i in range(len(pts) - 1)
        )
        wire_length_um += seg_len
        z_weighted += lspec.z_bottom_um * max(seg_len, 1e-6)
        r_sq_seg = lspec.sheet_ohm_per_sq * (seg_len / max(trace.width_um, 1e-6))
        r_dc_ohm += r_sq_seg
        rho_ohm_m = lspec.sheet_ohm_per_sq * (lspec.thickness_um * 1e-6)
        delta_1ghz_um = math.sqrt(max(rho_ohm_m, 1e-12) / (math.pi * 1e9 * MU0)) * 1e6
        skin_factor = max(0.12, (lspec.thickness_um / max(2.0 * delta_1ghz_um, 1e-6)) - 1.0)
        r_skin_coeff += skin_factor * r_sq_seg
        metal_area_um2 += sum(
            p.area() for p in trace.to_polygons(lspec.gds_layer, lspec.gds_datatype)
        )

    pri_l = stackup.get_layer(stackup.primary_layer)
    sec_l = stackup.get_layer(stackup.secondary_layer)
    denom_len = max(wire_length_um, 1e-6)
    avg_z_um = (z_weighted / denom_len) if traces else pri_l.z_bottom_um

    sub = stackup.substrate
    for via in vias:
        n_cuts = max(1, via.rows * via.cols)
        r_dc_ohm += sub.via_resistance_ohm / n_cuts

    # Current-oriented 3D PEEC inductance
    target_net = net_name or (traces[0].net_name if traces else "net0")
    segs = _build_peec_segments(spec, stackup, target_net)
    l_s_nh = max(0.01, _peec_mutual_nh(segs, segs, stackup, same_net=True))

    # First-order physical 2-RL skin-effect ladder scaled to R_skin and L_s
    r_skin1 = max(0.05, 0.8 * r_skin_coeff)
    r_skin2 = max(0.1, 3.0 * r_skin_coeff)
    l_skin1 = min(0.15 * l_s_nh, r_skin1 / (2.0 * math.pi * 4.0))
    l_skin2 = min(0.10 * l_s_nh, r_skin2 / (2.0 * math.pi * 16.0))
    l_core_nh = max(0.01, l_s_nh - 0.5 * (l_skin1 + l_skin2))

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
        c_ox_ff = (EPS0 * sub.dielectric_eps_r * (metal_area_um2 * 1e-12) / max(avg_z_um * 1e-6, 1e-9)) * 1e15
        c_p_ff = max(1.0, 0.25 * c_ox_ff)
        r_sub_ohm = 250.0 * (10.0 / max(sub.substrate_sigma_s_per_m, 0.1)) if sub.substrate_sigma_s_per_m > 0 else 0.0

    c_eff_f = (c_p_ff + 0.5 * c_ox_ff) * 1e-15
    f_srf_ghz = 1.0 / (2.0 * math.pi * math.sqrt(max(l_s_nh * 1e-9 * c_eff_f, 1e-30))) / 1e9

    return {
        "l_s_nh": l_core_nh,
        "r_dc_ohm": r_dc_ohm,
        "r_skin_coeff": r_skin_coeff,
        "r_skin1_ohm": r_skin1,
        "l_skin1_nh": l_skin1,
        "r_skin2_ohm": r_skin2,
        "l_skin2_nh": l_skin2,
        "c_p_ff": c_p_ff,
        "c_ox_ff": c_ox_ff,
        "r_sub_ohm": r_sub_ohm,
        "f_srf_ghz": f_srf_ghz,
        "wire_length_um": wire_length_um,
        "metal_area_um2": metal_area_um2,
    }


def extract_pi_model(spec: PCellSpec, stackup: Stackup) -> PiModelParams:
    """Compute sizing-aware 3D PEEC pi-model parameters from PCellSpec geometry."""
    nets = _ordered_signal_nets(spec)
    primary_net = nets[0] if nets else "net0"
    if len(nets) >= 2:
        t_sel = [t for t in spec.traces if t.net_name == primary_net]
        v_sel = [v for v in spec.vias if v.net_name == primary_net]
        m = _compute_winding_branch(spec, t_sel, v_sel, stackup, net_name=primary_net)
        segs1 = _build_peec_segments(spec, stackup, nets[0])
        segs2 = _build_peec_segments(spec, stackup, nets[1])
        l1 = max(0.01, _peec_mutual_nh(segs1, segs1, stackup, same_net=True))
        l2 = max(0.01, _peec_mutual_nh(segs2, segs2, stackup, same_net=True))
        m12 = abs(_peec_mutual_nh(segs1, segs2, stackup, same_net=False))
        k_coupling = min(0.95, m12 / math.sqrt(l1 * l2))
    else:
        m = _compute_winding_branch(spec, spec.traces, spec.vias, stackup, net_name=primary_net)
        k_coupling = 0.0

    return PiModelParams(
        l_s_nh=round(m["l_s_nh"], 4),
        r_dc_ohm=round(m["r_dc_ohm"], 4),
        r_skin_ohm_per_sqrt_ghz=round(m["r_skin_coeff"], 4),
        c_p_ff=round(m["c_p_ff"], 2),
        c_ox_ff=round(m["c_ox_ff"], 2),
        r_sub_ohm=round(m["r_sub_ohm"], 1),
        k_coupling=round(k_coupling, 3),
        f_srf_ghz=round(m["f_srf_ghz"], 2),
        wire_length_um=round(m["wire_length_um"], 2),
        metal_area_um2=round(m["metal_area_um2"], 2),
        tan_delta=round(stackup.substrate.dielectric_loss_tangent, 5),
        r_skin1_ohm=round(m["r_skin1_ohm"], 4),
        l_skin1_nh=round(m["l_skin1_nh"], 4),
        r_skin2_ohm=round(m["r_skin2_ohm"], 4),
        l_skin2_nh=round(m["l_skin2_nh"], 4),
    )


def extract_transformer_model(spec: PCellSpec, stackup: Stackup) -> TransformerModelParams:
    """Compute sizing-aware 3D PEEC 2-port coupled transformer parameters."""
    ordered_nets = _ordered_signal_nets(spec)
    if len(ordered_nets) >= 2:
        net1, net2 = ordered_nets[0], ordered_nets[1]
        t1 = [t for t in spec.traces if t.net_name == net1]
        v1 = [v for v in spec.vias if v.net_name == net1]
        t2 = [t for t in spec.traces if t.net_name == net2]
        v2 = [v for v in spec.vias if v.net_name == net2]
        m1 = _compute_winding_branch(spec, t1, v1, stackup, net_name=net1)
        m2 = _compute_winding_branch(spec, t2, v2, stackup, net_name=net2)
        segs1 = _build_peec_segments(spec, stackup, net1)
        segs2 = _build_peec_segments(spec, stackup, net2)
        l1_tot = max(0.01, _peec_mutual_nh(segs1, segs1, stackup, same_net=True))
        l2_tot = max(0.01, _peec_mutual_nh(segs2, segs2, stackup, same_net=True))
        m12 = abs(_peec_mutual_nh(segs1, segs2, stackup, same_net=False))
        k_coupling = min(0.95, max(0.05, m12 / math.sqrt(l1_tot * l2_tot)))
        layers1 = {stackup.get_layer(t.layer).name for t in t1}
        layers2 = {stackup.get_layer(t.layer).name for t in t2}
        is_broadside = layers1 != layers2
    else:
        net0 = ordered_nets[0] if ordered_nets else "net0"
        m_full = _compute_winding_branch(spec, spec.traces, spec.vias, stackup, net_name=net0)
        m1 = {
            **m_full,
            "l_s_nh": 0.5 * m_full["l_s_nh"],
            "r_dc_ohm": 0.5 * m_full["r_dc_ohm"],
            "r_skin_coeff": 0.5 * m_full["r_skin_coeff"],
            "r_skin1_ohm": 0.5 * m_full["r_skin1_ohm"],
            "l_skin1_nh": 0.5 * m_full["l_skin1_nh"],
            "r_skin2_ohm": 0.5 * m_full["r_skin2_ohm"],
            "l_skin2_nh": 0.5 * m_full["l_skin2_nh"],
            "wire_length_um": 0.5 * m_full["wire_length_um"],
            "metal_area_um2": 0.5 * m_full["metal_area_um2"],
        }
        m2 = dict(m1)
        k_coupling = 0.35
        is_broadside = False

    sub = stackup.substrate
    pri_l = stackup.get_layer(stackup.primary_layer)
    sec_l = stackup.get_layer(stackup.secondary_layer)
    z_gap_um = max(0.5, abs(pri_l.z_bottom_um - (sec_l.z_bottom_um + sec_l.thickness_um)))
    overlap_area_um2 = min(m1["metal_area_um2"], m2["metal_area_um2"])
    if len(ordered_nets) >= 2:
        scale_iw = 0.35 if is_broadside else 0.10
        c_iw_ff = max(
            1.0,
            scale_iw * (EPS0 * sub.dielectric_eps_r * (overlap_area_um2 * 1e-12) / max(z_gap_um * 1e-6, 1e-9)) * 1e15,
        )
    else:
        c_iw_ff = max(1.0, 0.15 * m1["c_p_ff"])

    l1_nh = max(0.01, m1["l_s_nh"])
    l2_nh = max(0.01, m2["l_s_nh"])
    m_nh = k_coupling * math.sqrt(l1_nh * l2_nh)
    turns_ratio = math.sqrt(l2_nh / l1_nh)

    return TransformerModelParams(
        l1_nh=round(l1_nh, 4),
        l2_nh=round(l2_nh, 4),
        k_coupling=round(k_coupling, 3),
        m_nh=round(m_nh, 4),
        turns_ratio=round(turns_ratio, 3),
        r1_dc_ohm=round(m1["r_dc_ohm"], 4),
        r1_skin_ohm_per_sqrt_ghz=round(m1["r_skin_coeff"], 4),
        r2_dc_ohm=round(m2["r_dc_ohm"], 4),
        r2_skin_ohm_per_sqrt_ghz=round(m2["r_skin_coeff"], 4),
        c_p1_ff=round(m1["c_p_ff"], 2),
        c_p2_ff=round(m2["c_p_ff"], 2),
        c_ox1_ff=round(m1["c_ox_ff"], 2),
        c_ox2_ff=round(m2["c_ox_ff"], 2),
        r_sub1_ohm=round(m1["r_sub_ohm"], 1),
        r_sub2_ohm=round(m2["r_sub_ohm"], 1),
        c_iw_ff=round(c_iw_ff, 2),
        f_srf1_ghz=round(m1["f_srf_ghz"], 2),
        f_srf2_ghz=round(m2["f_srf_ghz"], 2),
        wire_length1_um=round(m1["wire_length_um"], 2),
        wire_length2_um=round(m2["wire_length_um"], 2),
        tan_delta=round(sub.dielectric_loss_tangent, 5),
        r1_skin1_ohm=round(m1["r_skin1_ohm"], 4),
        l1_skin1_nh=round(m1["l_skin1_nh"], 4),
        r1_skin2_ohm=round(m1["r_skin2_ohm"], 4),
        l1_skin2_nh=round(m1["l_skin2_nh"], 4),
        r2_skin1_ohm=round(m2["r_skin1_ohm"], 4),
        l2_skin1_nh=round(m2["l_skin1_nh"], 4),
        r2_skin2_ohm=round(m2["r_skin2_ohm"], 4),
        l2_skin2_nh=round(m2["l_skin2_nh"], 4),
    )


def _series_impedance(
    w: float,
    f_ghz: float,
    r_dc: float,
    r_skin_sqrt: float,
    l_nh: float,
    r_sk1: float = 0.0,
    l_sk1_nh: float = 0.0,
    r_sk2: float = 0.0,
    l_sk2_nh: float = 0.0,
) -> complex:
    if r_sk1 > 0 or r_sk2 > 0:
        z = complex(r_dc, w * l_nh * 1e-9)
        if r_sk1 > 0 and l_sk1_nh > 0:
            z_l1 = complex(0.0, w * l_sk1_nh * 1e-9)
            z += (r_sk1 * z_l1) / (r_sk1 + z_l1)
        if r_sk2 > 0 and l_sk2_nh > 0:
            z_l2 = complex(0.0, w * l_sk2_nh * 1e-9)
            z += (r_sk2 * z_l2) / (r_sk2 + z_l2)
        return z
    r_s = r_dc + r_skin_sqrt * math.sqrt(f_ghz)
    return complex(r_s, w * l_nh * 1e-9)


def sweep_sparameters(
    params: PiModelParams,
    freqs_ghz: Tuple[float, ...] = (0.5, 1.0, 2.0, 4.0, 6.0, 8.0, 10.0, 14.0, 18.0, 22.0, 26.0, 30.0),
    z0: float = 50.0,
) -> Dict[str, List[float]]:
    """Compute broadband S11/S21 (dB), L_eff (nH), and Q(f) from the 1- or 2-section pi-model."""
    s11_db: List[float] = []
    s21_db: List[float] = []
    q_vals: List[float] = []
    l_eff_vals: List[float] = []

    c_p = params.c_p_ff * 1e-15
    c_ox = params.c_ox_ff * 1e-15
    is_two_sec = params.l_s2_nh > 0

    for f_ghz in freqs_ghz:
        w = 2.0 * math.pi * f_ghz * 1e9
        if is_two_sec:
            z_skin = _series_impedance(
                w, f_ghz, params.r_dc_ohm, params.r_skin_ohm_per_sqrt_ghz, 0.0,
                params.r_skin1_ohm, params.l_skin1_nh, params.r_skin2_ohm, params.l_skin2_nh,
            )
            la_h = params.l_s_nh * 1e-9
            lb_h = params.l_s2_nh * 1e-9
            za = 0.5 * z_skin + complex(0.0, w * la_h)
            zb = 0.5 * z_skin + complex(0.0, w * lb_h)
            zm = complex(0.0, w * params.k_sec * math.sqrt(la_h * lb_h))
            dz = za * zb - zm * zm
            cp2 = (params.r_sub_ohm if params.r_sub_ohm > 0 else params.c_p_ff) * 1e-15
            # Note: for 2-sec PCB model, c_p=Cp1, c_ox=Cin, c_mid=Cmid
            yaa = zb / dz + complex(w * c_p * params.tan_delta, w * c_p)
            ybb = za / dz + complex(w * c_p * params.tan_delta, w * c_p)
            yab = -zm / dz
            y_mid = complex(w * (params.c_mid_ff * 1e-15) * params.tan_delta, w * (params.c_mid_ff * 1e-15))
            y_in_cap = complex(w * c_ox * params.tan_delta, w * c_ox)
            ratio = (yaa - yab) / (yaa + ybb - 2.0 * yab + y_mid)
            y11 = yaa * (1.0 - ratio) + yab * ratio + y_in_cap
            y12 = -y11 * 0.5
        else:
            z_series = _series_impedance(
                w, f_ghz, params.r_dc_ohm, params.r_skin_ohm_per_sqrt_ghz, params.l_s_nh,
                params.r_skin1_ohm, params.l_skin1_nh, params.r_skin2_ohm, params.l_skin2_nh,
            )
            y_cp = complex(w * c_p * params.tan_delta, w * c_p)
            y_series = (1.0 / z_series) + y_cp
            y_cox = complex(w * c_ox * params.tan_delta, max(w * c_ox, 1e-18))
            y_sub = 1.0 / ((1.0 / y_cox) + params.r_sub_ohm)
            y11 = y_series + y_sub
            y12 = -y_series

        det_y = (y11 + 1.0 / z0) ** 2 - y12 ** 2
        s11 = ((1.0 / z0 - y11) * (1.0 / z0 + y11) + y12 ** 2) / det_y
        s21 = (-2.0 * y12 / z0) / det_y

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


def sweep_transformer_sparameters(
    params: TransformerModelParams,
    freqs_ghz: Tuple[float, ...] = (0.5, 1.0, 2.0, 4.0, 6.0, 8.0, 10.0, 14.0, 18.0, 22.0, 26.0, 30.0),
    z0: float = 50.0,
) -> Dict[str, List[float]]:
    """Compute broadband differential 2-port S11/S21/S22 (dB), L_eff (nH), and Q(f) for a coupled transformer."""
    s11_db: List[float] = []
    s21_db: List[float] = []
    s22_db: List[float] = []
    q_vals: List[float] = []
    l_eff_vals: List[float] = []

    l1_h = params.l1_nh * 1e-9
    l2_h = params.l2_nh * 1e-9
    m_h = params.k_coupling * math.sqrt(l1_h * l2_h)
    cp1 = params.c_p1_ff * 1e-15
    cp2 = params.c_p2_ff * 1e-15
    cox1 = params.c_ox1_ff * 1e-15
    cox2 = params.c_ox2_ff * 1e-15
    ciw = params.c_iw_ff * 1e-15
    y0 = 1.0 / z0

    for f_ghz in freqs_ghz:
        w = 2.0 * math.pi * f_ghz * 1e9
        z1 = _series_impedance(
            w, f_ghz, params.r1_dc_ohm, params.r1_skin_ohm_per_sqrt_ghz, params.l1_nh,
            params.r1_skin1_ohm, params.l1_skin1_nh, params.r1_skin2_ohm, params.l1_skin2_nh,
        )
        z2 = _series_impedance(
            w, f_ghz, params.r2_dc_ohm, params.r2_skin_ohm_per_sqrt_ghz, params.l2_nh,
            params.r2_skin1_ohm, params.l2_skin1_nh, params.r2_skin2_ohm, params.l2_skin2_nh,
        )
        zm = complex(0.0, w * m_h)
        det_z = z1 * z2 - zm * zm
        if abs(det_z) < 1e-30:
            det_z = complex(1e-30, 0.0)

        yc11 = z2 / det_z
        yc22 = z1 / det_z
        yc12 = -zm / det_z

        y_cp1 = complex(w * cp1 * params.tan_delta, w * cp1)
        y_cp2 = complex(w * cp2 * params.tan_delta, w * cp2)
        y_cox1 = complex(w * cox1 * params.tan_delta, max(w * cox1, 1e-18))
        y_cox2 = complex(w * cox2 * params.tan_delta, max(w * cox2, 1e-18))
        y_sub1 = 0.5 / ((1.0 / y_cox1) + params.r_sub1_ohm)
        y_sub2 = 0.5 / ((1.0 / y_cox2) + params.r_sub2_ohm)
        y_iw = 0.5 * complex(w * ciw * params.tan_delta, w * ciw)

        y11 = yc11 + y_cp1 + y_sub1 + y_iw
        y22 = yc22 + y_cp2 + y_sub2 + y_iw
        y12 = yc12 - y_iw

        det_y = (y11 + y0) * (y22 + y0) - y12 * y12
        s11 = ((y0 - y11) * (y0 + y22) + y12 * y12) / det_y
        s22 = ((y0 + y11) * (y0 - y22) + y12 * y12) / det_y
        s21 = (-2.0 * y12 * y0) / det_y

        det_ymat = y11 * y22 - y12 * y12
        z11 = y22 / det_ymat if abs(det_ymat) > 1e-30 else z1
        q_f = z11.imag / max(z11.real, 1e-9)
        l_eff = (z11.imag / w) * 1e9

        s11_db.append(round(20.0 * math.log10(max(abs(s11), 1e-6)), 3))
        s21_db.append(round(20.0 * math.log10(max(abs(s21), 1e-6)), 3))
        s22_db.append(round(20.0 * math.log10(max(abs(s22), 1e-6)), 3))
        q_vals.append(round(q_f, 3))
        l_eff_vals.append(round(l_eff, 4))

    return {
        "freqs_ghz": list(freqs_ghz),
        "s11_db": s11_db,
        "s21_db": s21_db,
        "s22_db": s22_db,
        "q": q_vals,
        "l_eff_nh": l_eff_vals,
    }
