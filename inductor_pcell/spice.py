"""SPICE .subckt equivalent circuit netlist generator for 1-port, tapped, and coupled topologies."""

from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional, Tuple
import math
import re
import numpy as np
from scipy.optimize import nnls

from .geometry import PCellSpec
from .physics import (
    PiModelParams,
    TransformerModelParams,
    extract_pi_model,
    extract_transformer_model,
)
from .stackup import Stackup


def _sanitize_name(name: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_]", "_", name)
    if not cleaned or cleaned[0].isdigit():
        cleaned = f"ind_{cleaned}"
    return cleaned


def _synthesize_skin_ladder(
    r_dc: float,
    r_skin: float,
    l_nh: float,
    f_min_ghz: float = 0.5,
    f_max_ghz: float = 30.0,
) -> Tuple[float, List[Tuple[float, float]]]:
    """Fallback Foster RL skin-effect ladder when explicit 2-RL parameters are absent."""
    if r_skin <= 1e-6:
        return max(1e-4, l_nh), []

    freqs = np.linspace(f_min_ghz, f_max_ghz, 40)
    w = 2.0 * math.pi * freqs * 1e9
    f_corners = np.geomspace(max(0.05, f_min_ghz * 0.7), max(0.5, f_max_ghz * 0.85), 3)
    w_corners = 2.0 * math.pi * f_corners * 1e9

    a_mat = np.zeros((len(freqs), 3), dtype=float)
    for k, wc in enumerate(w_corners):
        ratio2 = (w / wc) ** 2
        a_mat[:, k] = ratio2 / (1.0 + ratio2)

    r_target = r_skin * np.sqrt(freqs)
    r_ladder, _ = nnls(a_mat, r_target)

    sections: List[Tuple[float, float]] = []
    im_ladder = np.zeros_like(w)
    for k in range(3):
        rk = float(r_ladder[k])
        if rk > 1e-5:
            lk_h = rk / float(w_corners[k])
            sections.append((rk, lk_h * 1e9))
            im_ladder += (w * lk_h) / (1.0 + (w / float(w_corners[k])) ** 2)

    if sections:
        l_offset_h = float(np.dot(w, im_ladder) / max(np.dot(w, w), 1e-30))
        l_core_nh = max(0.1 * l_nh, l_nh - l_offset_h * 1e9)
    else:
        l_core_nh = max(1e-4, l_nh)
    return l_core_nh, sections


def _emit_series_branch(
    lines: List[str],
    prefix: str,
    n_in: str,
    n_out: str,
    r_dc: float,
    r_skin: float,
    l_nh: float,
    f_min_ghz: float,
    f_max_ghz: float,
    r_sk1: float = 0.0,
    l_sk1_nh: float = 0.0,
    r_sk2: float = 0.0,
    l_sk2_nh: float = 0.0,
) -> Tuple[str, float]:
    """Emit R_dc + 2-RL skin-effect ladder + L_core between n_in and n_out."""
    if r_sk1 > 0 or r_sk2 > 0:
        sections: List[Tuple[float, float]] = []
        if r_sk1 > 0 and l_sk1_nh > 0:
            sections.append((r_sk1, l_sk1_nh))
        if r_sk2 > 0 and l_sk2_nh > 0:
            sections.append((r_sk2, l_sk2_nh))
        l_core_nh = max(1e-4, l_nh)
    else:
        l_core_nh, sections = _synthesize_skin_ladder(r_dc, r_skin, l_nh, f_min_ghz, f_max_ghz)

    curr = n_in
    nxt = f"{prefix}_dc"
    lines.append(f"R{prefix}_dc {curr} {nxt} {{{max(r_dc, 1e-5):.6g}*scale_r}}")
    curr = nxt

    for idx, (rk, lk_nh) in enumerate(sections, start=1):
        nxt = f"{prefix}_sk{idx}"
        lines.append(f"R{prefix}_sk{idx} {curr} {nxt} {{{rk:.6g}*scale_r}}")
        lines.append(f"L{prefix}_sk{idx} {curr} {nxt} {{{lk_nh:.6g}n*scale_l}}")
        curr = nxt

    ind_name = f"L{prefix}"
    lines.append(f"{ind_name} {curr} {n_out} {{{l_core_nh:.6g}n*scale_l}}")
    return ind_name, l_core_nh


def _emit_shunt_sub(
    lines: List[str],
    prefix: str,
    node: str,
    gnd_node: str,
    c_ox_ff: float,
    r_sub_ohm: float,
) -> None:
    """Emit oxide capacitance + substrate resistance shunt branch from node to gnd_node."""
    if c_ox_ff <= 0:
        return
    if r_sub_ohm > 1e-3:
        mid = f"{prefix}_sub"
        lines.append(f"C{prefix}_ox {node} {mid} {{{c_ox_ff:.6g}f*scale_c}}")
        lines.append(f"R{prefix}_sub {mid} {gnd_node} {{{r_sub_ohm:.6g}*scale_r}}")
    else:
        lines.append(f"C{prefix}_ox {node} {gnd_node} {{{c_ox_ff:.6g}f*scale_c}}")


def _band_for_stackup(stackup: Stackup) -> Tuple[float, float]:
    if stackup.substrate.kind.startswith("pcb"):
        return 0.005, 0.5
    return 0.1, 20.0


def classify_topology_kind(spec: PCellSpec) -> str:
    """Classify PCellSpec into '1-port', 'tapped', '2-port', or 'n-port'."""
    sig_ports = [p for p in spec.ports if p.role == "signal"]
    tap_ports = [p for p in spec.ports if p.role == "tap"]
    nets = {t.net_name for t in spec.traces}
    if len(nets) >= 3 or len(sig_ports) >= 5:
        return "n-port"
    if len(nets) == 2 and len(sig_ports) >= 4:
        return "2-port"
    if len(tap_ports) >= 1 and len(sig_ports) >= 2:
        return "tapped"
    return "1-port"


def _pair_port_terminals(spec: PCellSpec) -> List[Tuple[str, str]]:
    """Order signal ports into terminal pairs per winding net."""
    sig_ports = [p for p in spec.ports if p.role == "signal"]
    by_net: Dict[str, List[str]] = {}
    for p in sig_ports:
        by_net.setdefault(p.net_name, []).append(p.name)
    pairs: List[Tuple[str, str]] = []
    for pnames in by_net.values():
        if len(pnames) >= 2:
            pairs.append((pnames[0], pnames[1]))
    if not pairs and len(sig_ports) >= 2:
        pairs.append((sig_ports[0].name, sig_ports[1].name))
    return pairs


def generate_spice_subckt(
    spec: PCellSpec,
    stackup: Stackup,
    pi_params: Optional[PiModelParams] = None,
    xfmr_params: Optional[TransformerModelParams] = None,
    subckt_name: Optional[str] = None,
) -> str:
    """Generate a parametric passive SPICE3/ngspice-compatible .subckt equivalent circuit netlist."""
    pi = extract_pi_model(spec, stackup) if pi_params is None else pi_params
    topo_kind = classify_topology_kind(spec)
    f_min, f_max = _band_for_stackup(stackup)

    raw_name = subckt_name or f"{spec.name}_{stackup.name}"
    cname = _sanitize_name(raw_name)

    ext_ports = [p.name for p in spec.ports if p.role in ("signal", "tap")]
    if not ext_ports:
        ext_ports = [p.name for p in spec.ports]
    if not ext_ports:
        ext_ports = ["P1", "P2"]

    lines: List[str] = [
        f"* Sizing-aware lumped SPICE subcircuit for {spec.name} ({stackup.name})",
        f"* Topology kind: {topo_kind} | Cell: {spec.cell_size_um[0]}x{spec.cell_size_um[1]} um",
        f"* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing",
        f".subckt {cname} {' '.join(ext_ports)} GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0",
    ]

    if topo_kind == "2-port":
        xf = extract_transformer_model(spec, stackup) if xfmr_params is None else xfmr_params
        pairs = _pair_port_terminals(spec)
        if len(pairs) >= 2:
            (p1a, p1b), (p2a, p2b) = pairs[0], pairs[1]
        else:
            p1a, p1b = ext_ports[0], ext_ports[1]
            p2a, p2b = ext_ports[2], ext_ports[3]

        l1_name, l1_core = _emit_series_branch(
            lines, "_pri", p1a, p1b,
            xf.r1_dc_ohm, xf.r1_skin_ohm_per_sqrt_ghz, xf.l1_nh, f_min, f_max,
            xf.r1_skin1_ohm, xf.l1_skin1_nh, xf.r1_skin2_ohm, xf.l1_skin2_nh,
        )
        l2_name, l2_core = _emit_series_branch(
            lines, "_sec", p2a, p2b,
            xf.r2_dc_ohm, xf.r2_skin_ohm_per_sqrt_ghz, xf.l2_nh, f_min, f_max,
            xf.r2_skin1_ohm, xf.l2_skin1_nh, xf.r2_skin2_ohm, xf.l2_skin2_nh,
        )
        k_eff = xf.k_coupling * math.sqrt((xf.l1_nh * xf.l2_nh) / max(l1_core * l2_core, 1e-12))
        k_eff = min(0.999, max(0.0, k_eff))
        if k_eff > 1e-4:
            lines.append(f"K_pri_sec {l1_name} {l2_name} {k_eff:.6g}")

        if xf.c_p1_ff > 0:
            lines.append(f"Cp1 {p1a} {p1b} {{{xf.c_p1_ff:.6g}f*scale_c}}")
        if xf.c_p2_ff > 0:
            lines.append(f"Cp2 {p2a} {p2b} {{{xf.c_p2_ff:.6g}f*scale_c}}")
        if xf.c_iw_ff > 0:
            lines.append(f"Ciw_p {p1a} {p2a} {{{xf.c_iw_ff:.6g}f*scale_c}}")
            lines.append(f"Ciw_n {p1b} {p2b} {{{xf.c_iw_ff:.6g}f*scale_c}}")

        _emit_shunt_sub(lines, "_p1a", p1a, "GND", xf.c_ox1_ff, xf.r_sub1_ohm)
        _emit_shunt_sub(lines, "_p1b", p1b, "GND", xf.c_ox1_ff, xf.r_sub1_ohm)
        _emit_shunt_sub(lines, "_p2a", p2a, "GND", xf.c_ox2_ff, xf.r_sub2_ohm)
        _emit_shunt_sub(lines, "_p2b", p2b, "GND", xf.c_ox2_ff, xf.r_sub2_ohm)

    elif topo_kind == "tapped":
        sig_ports = [p.name for p in spec.ports if p.role == "signal"]
        tap_ports = [p.name for p in spec.ports if p.role == "tap"]
        p1, p2 = sig_ports[0], sig_ports[1]
        ct = tap_ports[0]
        k_sym = 0.35
        l_total_base = pi.l_s_nh + pi.l_s2_nh
        l_half = l_total_base / (2.0 * (1.0 + k_sym))
        r_dc_half = 0.5 * pi.r_dc_ohm
        r_sk_half = 0.5 * pi.r_skin_ohm_per_sqrt_ghz

        l1_name, l1_core = _emit_series_branch(
            lines, "_h1", p1, ct, r_dc_half, r_sk_half, l_half, f_min, f_max,
            0.5 * pi.r_skin1_ohm, 0.5 * pi.l_skin1_nh, 0.5 * pi.r_skin2_ohm, 0.5 * pi.l_skin2_nh,
        )
        l2_name, l2_core = _emit_series_branch(
            lines, "_h2", ct, p2, r_dc_half, r_sk_half, l_half, f_min, f_max,
            0.5 * pi.r_skin1_ohm, 0.5 * pi.l_skin1_nh, 0.5 * pi.r_skin2_ohm, 0.5 * pi.l_skin2_nh,
        )
        k_eff = min(0.999, k_sym * math.sqrt((l_half * l_half) / max(l1_core * l2_core, 1e-12)))
        lines.append(f"K_sym {l1_name} {l2_name} {k_eff:.6g}")

        if pi.c_p_ff > 0:
            lines.append(f"Cp {p1} {p2} {{{pi.c_p_ff:.6g}f*scale_c}}")
        _emit_shunt_sub(lines, "_p1", p1, "GND", pi.c_ox_ff, pi.r_sub_ohm)
        _emit_shunt_sub(lines, "_p2", p2, "GND", pi.c_ox_ff, pi.r_sub_ohm)
        _emit_shunt_sub(lines, "_ct", ct, "GND", 0.5 * pi.c_ox_ff, pi.r_sub_ohm)
        for idx, extra_tap in enumerate(tap_ports[1:], start=2):
            lines.append(f"R_tap{idx} {ct} {extra_tap} {{{max(0.05, 0.1 * pi.r_dc_ohm):.6g}*scale_r}}")

    elif topo_kind == "n-port":
        pairs = _pair_port_terminals(spec)
        n_lines = max(1, len(pairs))
        l_line = pi.l_s_nh / n_lines
        r_dc_line = pi.r_dc_ohm / n_lines
        r_sk_line = pi.r_skin_ohm_per_sqrt_ghz / n_lines
        cp_line = pi.c_p_ff / n_lines
        cox_line = pi.c_ox_ff / n_lines

        l_names: List[Tuple[str, float]] = []
        for idx, (pa, pb) in enumerate(pairs):
            ln, lc = _emit_series_branch(
                lines, f"_l{idx}", pa, pb, r_dc_line, r_sk_line, l_line, f_min, f_max,
                pi.r_skin1_ohm / n_lines, pi.l_skin1_nh / n_lines,
                pi.r_skin2_ohm / n_lines, pi.l_skin2_nh / n_lines,
            )
            l_names.append((ln, lc))
            if cp_line > 0:
                lines.append(f"Cp_{idx} {pa} {pb} {{{cp_line:.6g}f*scale_c}}")
            _emit_shunt_sub(lines, f"_p{idx}a", pa, "GND", cox_line, pi.r_sub_ohm)
            _emit_shunt_sub(lines, f"_p{idx}b", pb, "GND", cox_line, pi.r_sub_ohm)

        k_adj = pi.k_coupling if pi.k_coupling > 0 else 0.55
        for i in range(len(l_names) - 1):
            ln_a, lc_a = l_names[i]
            ln_b, lc_b = l_names[i + 1]
            k_eff = min(0.999, k_adj * (l_line / max(math.sqrt(lc_a * lc_b), 1e-12)))
            lines.append(f"K_{i}_{i+1} {ln_a} {ln_b} {k_eff:.6g}")
            pa, pb = pairs[i]
            qa, qb = pairs[i + 1]
            lines.append(f"Ciw_{i}_{i+1}a {pa} {qa} {{{max(1.0, 0.2 * cp_line):.6g}f*scale_c}}")
            lines.append(f"Ciw_{i}_{i+1}b {pb} {qb} {{{max(1.0, 0.2 * cp_line):.6g}f*scale_c}}")

    else:
        p1 = ext_ports[0]
        p2 = ext_ports[1] if len(ext_ports) >= 2 else f"{p1}_ret"
        if pi.l_s2_nh > 0:
            # 2-section coupled distributed pi-ladder
            la_name, _ = _emit_series_branch(
                lines, "_sa", p1, "_mid",
                0.5 * pi.r_dc_ohm, 0.5 * pi.r_skin_ohm_per_sqrt_ghz, pi.l_s_nh, f_min, f_max,
                0.5 * pi.r_skin1_ohm, 0.5 * pi.l_skin1_nh, 0.5 * pi.r_skin2_ohm, 0.5 * pi.l_skin2_nh,
            )
            lb_name, _ = _emit_series_branch(
                lines, "_sb", "_mid", p2,
                0.5 * pi.r_dc_ohm, 0.5 * pi.r_skin_ohm_per_sqrt_ghz, pi.l_s2_nh, f_min, f_max,
                0.5 * pi.r_skin1_ohm, 0.5 * pi.l_skin1_nh, 0.5 * pi.r_skin2_ohm, 0.5 * pi.l_skin2_nh,
            )
            if pi.k_sec > 1e-4:
                lines.append(f"K_sec {la_name} {lb_name} {min(0.999, pi.k_sec):.6g}")
            if pi.c_p_ff > 0:
                lines.append(f"Cp1 {p1} _mid {{{pi.c_p_ff:.6g}f*scale_c}}")
                lines.append(f"Cp2 _mid {p2} {{{pi.c_p_ff:.6g}f*scale_c}}")
            if pi.c_mid_ff > 0:
                lines.append(f"C_mid _mid GND {{{pi.c_mid_ff:.6g}f*scale_c}}")
        else:
            _emit_series_branch(
                lines, "_s", p1, p2,
                pi.r_dc_ohm, pi.r_skin_ohm_per_sqrt_ghz, pi.l_s_nh, f_min, f_max,
                pi.r_skin1_ohm, pi.l_skin1_nh, pi.r_skin2_ohm, pi.l_skin2_nh,
            )
            if pi.c_p_ff > 0:
                lines.append(f"Cp {p1} {p2} {{{pi.c_p_ff:.6g}f*scale_c}}")
        _emit_shunt_sub(lines, "_p1", p1, "GND", pi.c_ox_ff, pi.r_sub_ohm)
        _emit_shunt_sub(lines, "_p2", p2, "GND", pi.c_ox_ff, pi.r_sub_ohm)

    lines.append(f".ends {cname}")
    return "\n".join(lines) + "\n"


def write_spice_subckt(
    path: str | Path,
    spec: PCellSpec,
    stackup: Stackup,
    pi_params: Optional[PiModelParams] = None,
    xfmr_params: Optional[TransformerModelParams] = None,
    subckt_name: Optional[str] = None,
) -> Path:
    """Write SPICE .subckt equivalent netlist to disk."""
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    text = generate_spice_subckt(spec, stackup, pi_params=pi_params, xfmr_params=xfmr_params, subckt_name=subckt_name)
    out.write_text(text, encoding="utf-8")
    return out
