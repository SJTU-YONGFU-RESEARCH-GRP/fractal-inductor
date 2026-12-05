"""Polygon-level DRC (gdstk) and net/port topology checks (networkx)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Set, Tuple
import gdstk
import networkx as nx

from .geometry import PCellSpec, ViaArray
from .lvs import LVSReport, verify_lvs
from .stackup import Stackup


@dataclass
class VerificationReport:
    """Summary of geometric DRC and polygon-extracted LVS checks."""

    drc_passed: bool
    drc_errors: List[str] = field(default_factory=list)
    lvs_passed: bool = True
    lvs_report: LVSReport | None = None
    num_components: int = 0
    num_external_ports: int = 0
    num_abut_ports: int = 0
    unintended_shorts: List[str] = field(default_factory=list)
    floating_traces: int = 0
    is_complete_device: bool = False
    device_kind: str = "motif"

    @property
    def passed(self) -> bool:
        return self.drc_passed and self.lvs_passed and len(self.unintended_shorts) == 0


def _snap(pt: Tuple[float, float], tol: float = 1e-3) -> Tuple[int, int]:
    return (round(pt[0] / tol), round(pt[1] / tol))


def _polys_overlap(p1: gdstk.Polygon, p2: gdstk.Polygon) -> bool:
    bb1 = p1.bounding_box()
    bb2 = p2.bounding_box()
    if bb1 is None or bb2 is None:
        return False
    if bb1[1][0] < bb2[0][0] - 1e-6 or bb2[1][0] < bb1[0][0] - 1e-6:
        return False
    if bb1[1][1] < bb2[0][1] - 1e-6 or bb2[1][1] < bb1[0][1] - 1e-6:
        return False
    inter = gdstk.boolean(p1, p2, "and", precision=1e-4)
    return len(inter) > 0


def verify_pcell(
    spec: PCellSpec,
    stackup: Stackup,
    allow_open_abut_ports: bool = True,
) -> VerificationReport:
    """Run geometric DRC and networkx connectivity/port validation on a PCellSpec."""
    drc_errors: List[str] = []
    w_box, h_box = spec.cell_size_um
    eps = 1e-3

    # 1. Check trace widths and collect per-layer segment polygons
    # Tuple: (owner_id, net_name, polygon, seg_idx, unit_dir_or_none)
    layer_segments: Dict[
        str, List[Tuple[int, str, gdstk.Polygon, int, Optional[Tuple[float, float]]]]
    ] = {}
    for t_idx, trace in enumerate(spec.traces):
        lspec = stackup.get_layer(trace.layer)
        if trace.width_um + eps < lspec.min_width_um:
            drc_errors.append(
                f"Trace {t_idx} ({trace.net_name}) on {lspec.name} width {trace.width_um:.2f} < min {lspec.min_width_um:.2f}"
            )
        pts = trace.resolved_points()
        dirs: List[Tuple[float, float]] = []
        for k in range(len(pts) - 1):
            dx = pts[k + 1][0] - pts[k][0]
            dy = pts[k + 1][1] - pts[k][1]
            length = (dx * dx + dy * dy) ** 0.5
            if length >= 1e-6:
                dirs.append((dx / length, dy / length))
        segs = trace.segment_polygons(lspec.gds_layer, lspec.gds_datatype)
        for s_idx, s in enumerate(segs):
            bb = s.bounding_box()
            if bb is not None:
                if (
                    bb[0][0] < -eps
                    or bb[0][1] < -eps
                    or bb[1][0] > w_box + eps
                    or bb[1][1] > h_box + eps
                ):
                    drc_errors.append(
                        f"Trace {t_idx} ({trace.net_name}) on {lspec.name} exceeds cell bounds {spec.cell_size_um}"
                    )
            dvec = dirs[s_idx] if s_idx < len(dirs) else None
            layer_segments.setdefault(lspec.name, []).append(
                (t_idx, trace.net_name, s, s_idx, dvec)
            )

    # 2. Check via bounding boxes and add via landing pads to layer polygons
    via_nodes: List[Tuple[int, ViaArray, str, str]] = []
    for v_idx, via in enumerate(spec.vias):
        vspec = stackup.get_via(via.via_name)
        bot_l = stackup.get_layer(vspec.bottom_layer)
        top_l = stackup.get_layer(vspec.top_layer)
        _, bot_pads, top_pads = via.to_polygons(
            vspec.gds_pair,
            bot_l.gds_pair,
            top_l.gds_pair,
            vspec.width_um,
            vspec.space_um,
            vspec.enclosure_um,
        )
        for p in bot_pads:
            layer_segments.setdefault(bot_l.name, []).append((100000 + v_idx, via.net_name, p, -1, None))
        for p in top_pads:
            layer_segments.setdefault(top_l.name, []).append((100000 + v_idx, via.net_name, p, -1, None))
        via_nodes.append((v_idx, via, bot_l.name, top_l.name))

    # 3. Minimum spacing check per layer (between non-touching segments)
    for lname, items in layer_segments.items():
        lspec = stackup.get_layer(lname)
        min_sp = lspec.min_space_um
        shrink = min_sp - 2e-3
        if shrink <= 0:
            continue
        expanded = [gdstk.offset(item[2], shrink, join="round", precision=1e-4) for item in items]
        touch_tol = [gdstk.offset(item[2], 5e-3, join="round", precision=1e-4) for item in items]
        for i in range(len(items)):
            idx_i, net_i, poly_i, s_i, dir_i = items[i]
            for j in range(i + 1, len(items)):
                idx_j, net_j, poly_j, s_j, dir_j = items[j]
                # Same-net touching/abutting segments (zero-distance or overlapping) are valid connections
                if net_i == net_j and any(_polys_overlap(tp, poly_j) for tp in touch_tol[i]):
                    continue
                # Same-trace segments separated by a single bevel/bridge segment in a monotone/90-deg bend
                if (
                    idx_i == idx_j
                    and idx_i < 100000
                    and abs(s_j - s_i) == 2
                    and dir_i is not None
                    and dir_j is not None
                    and (dir_i[0] * dir_j[0] + dir_i[1] * dir_j[1]) >= -0.5
                ):
                    continue
                # Otherwise check clearance
                for ep in expanded[i]:
                    if _polys_overlap(ep, poly_j):
                        drc_errors.append(
                            f"Spacing violation on {lname} between {net_i} (id={idx_i}) and {net_j} (id={idx_j}) < {min_sp:.2f} um"
                        )
                        break

    # 4. Build networkx connectivity graph
    g = nx.Graph()
    for t_idx, trace in enumerate(spec.traces):
        pts = trace.resolved_points()
        lspec = stackup.get_layer(trace.layer)
        t_node = ("trace", t_idx)
        g.add_node(t_node, kind="trace", net=trace.net_name, layer=lspec.name)
        for pt in pts:
            ep_node = ("pt", lspec.name, _snap(pt))
            g.add_node(ep_node, kind="pt", layer=lspec.name)
            g.add_edge(t_node, ep_node)

    # Connect overlapping traces/pads on same layer
    for lname, items in layer_segments.items():
        for i in range(len(items)):
            idx_i, _, poly_i, _, _ = items[i]
            node_i = ("via" if idx_i >= 100000 else "trace", idx_i - 100000 if idx_i >= 100000 else idx_i)
            for j in range(i + 1, len(items)):
                idx_j, _, poly_j, _, _ = items[j]
                if idx_i == idx_j:
                    continue
                node_j = ("via" if idx_j >= 100000 else "trace", idx_j - 100000 if idx_j >= 100000 else idx_j)
                if _polys_overlap(poly_i, poly_j):
                    g.add_edge(node_i, node_j)

    # Connect vias across bottom/top layers
    for v_idx, via, bot_name, top_name in via_nodes:
        v_node = ("via", v_idx)
        g.add_node(v_node, kind="via", net=via.net_name)
        g.add_edge(v_node, ("pt", bot_name, _snap(via.center)))
        g.add_edge(v_node, ("pt", top_name, _snap(via.center)))

    # Connect ports
    ext_ports = [p for p in spec.ports if p.role in ("signal", "tap")]
    abut_ports = [p for p in spec.ports if p.role == "abut"]
    for p_idx, port in enumerate(spec.ports):
        lspec = stackup.get_layer(port.layer)
        p_node = ("port", port.name)
        g.add_node(p_node, kind="port", role=port.role, net=port.net_name, layer=lspec.name)
        g.add_edge(p_node, ("pt", lspec.name, _snap(port.xy)))

    # Check unintended shorts between distinct declared nets
    unintended_shorts: List[str] = []
    comps = list(nx.connected_components(g))
    for comp in comps:
        nets_in_comp: Set[str] = set()
        for n in comp:
            net = g.nodes[n].get("net")
            if net:
                nets_in_comp.add(net)
        if len(nets_in_comp) > 1:
            unintended_shorts.append(f"Shorted nets in component: {sorted(nets_in_comp)}")

    # Count floating traces (traces not connected to any port)
    floating_traces = 0
    for comp in comps:
        has_port = any(g.nodes[n].get("kind") == "port" for n in comp)
        trace_count = sum(1 for n in comp if g.nodes[n].get("kind") == "trace")
        if trace_count > 0 and not has_port:
            floating_traces += trace_count

    # Run polygon-extracted LVS check
    lvs_report = verify_lvs(spec, stackup)
    all_shorts = list(dict.fromkeys(unintended_shorts + lvs_report.shorts))

    # Classify device completeness
    is_complete = (
        len(drc_errors) == 0
        and lvs_report.lvs_passed
        and len(all_shorts) == 0
        and floating_traces == 0
        and len(ext_ports) >= 2
        and (len(abut_ports) == 0)
    )

    if not is_complete:
        kind = "motif"
    elif len(ext_ports) == 2:
        kind = "1-port"
    elif len(ext_ports) in (3, 4):
        kind = "2-port"
    else:
        kind = f"{len(ext_ports)}-terminal"

    return VerificationReport(
        drc_passed=len(drc_errors) == 0,
        drc_errors=drc_errors,
        lvs_passed=lvs_report.lvs_passed,
        lvs_report=lvs_report,
        num_components=len(comps),
        num_external_ports=len(ext_ports),
        num_abut_ports=len(abut_ports),
        unintended_shorts=all_shorts,
        floating_traces=floating_traces,
        is_complete_device=is_complete,
        device_kind=kind,
    )
