"""Polygon-based Layout Versus Schematic (LVS) extraction and verification."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Set, Tuple
import gdstk
import networkx as nx

from .geometry import PCellSpec, Port
from .stackup import Stackup


@dataclass
class LVSReport:
    """Result of physical polygon extraction vs. expected port/net schematic."""

    lvs_passed: bool
    opens: List[str] = field(default_factory=list)
    shorts: List[str] = field(default_factory=list)
    floating_islands: int = 0
    missing_port_shapes: List[str] = field(default_factory=list)
    extracted_nets: Dict[str, List[str]] = field(default_factory=dict)


def _polys_touch_or_overlap(p1: gdstk.Polygon, p2: gdstk.Polygon, tol: float = 2e-3) -> bool:
    bb1 = p1.bounding_box()
    bb2 = p2.bounding_box()
    if bb1 is None or bb2 is None:
        return False
    if bb1[1][0] < bb2[0][0] - tol or bb2[1][0] < bb1[0][0] - tol:
        return False
    if bb1[1][1] < bb2[0][1] - tol or bb2[1][1] < bb1[0][1] - tol:
        return False
    expanded = gdstk.offset(p1, tol, join="miter", precision=1e-4)
    for ep in expanded:
        if len(gdstk.boolean(ep, p2, "and", precision=1e-4)) > 0:
            return True
    return False


def verify_lvs(spec: PCellSpec, stackup: Stackup) -> LVSReport:
    """Extract physical connectivity directly from polygons and check against port schematic."""
    # 1. Collect all physical metal polygons per layer (ignoring net_name labels!)
    layer_polys: Dict[str, List[gdstk.Polygon]] = {}
    for trace in spec.traces:
        lspec = stackup.get_layer(trace.layer)
        layer_polys.setdefault(lspec.name, []).extend(
            trace.to_polygons(lspec.gds_layer, lspec.gds_datatype)
        )

    via_cuts: List[Tuple[str, str, gdstk.Polygon]] = []
    for via in spec.vias:
        vspec = stackup.get_via(via.via_name)
        bot_l = stackup.get_layer(vspec.bottom_layer)
        top_l = stackup.get_layer(vspec.top_layer)
        v_polys, bot_pads, top_pads = via.to_polygons(
            vspec.gds_pair,
            bot_l.gds_pair,
            top_l.gds_pair,
            vspec.width_um,
            vspec.space_um,
            vspec.enclosure_um,
        )
        layer_polys.setdefault(bot_l.name, []).extend(bot_pads)
        layer_polys.setdefault(top_l.name, []).extend(top_pads)
        for vp in v_polys:
            via_cuts.append((bot_l.name, top_l.name, vp))

    # Merge touching polygons per layer into physical shapes using gdstk.boolean("or")
    merged_layer_polys: Dict[str, List[gdstk.Polygon]] = {}
    for lname, polys in layer_polys.items():
        if polys:
            merged_layer_polys[lname] = gdstk.boolean(polys, [], "or", precision=1e-4)
        else:
            merged_layer_polys[lname] = []

    # 2. Build physical connectivity graph over merged metal islands
    g = nx.Graph()
    for lname, polys in merged_layer_polys.items():
        for idx in range(len(polys)):
            g.add_node(("shape", lname, idx), kind="shape", layer=lname)

        # Touching islands within tolerance
        for i in range(len(polys)):
            for j in range(i + 1, len(polys)):
                if _polys_touch_or_overlap(polys[i], polys[j]):
                    g.add_edge(("shape", lname, i), ("shape", lname, j))

    # Bridge bottom & top metal shapes through via cuts
    for bot_name, top_name, vp in via_cuts:
        bot_hits = [
            ("shape", bot_name, idx)
            for idx, mp in enumerate(merged_layer_polys.get(bot_name, []))
            if _polys_touch_or_overlap(vp, mp, tol=1e-4)
        ]
        top_hits = [
            ("shape", top_name, idx)
            for idx, mp in enumerate(merged_layer_polys.get(top_name, []))
            if _polys_touch_or_overlap(vp, mp, tol=1e-4)
        ]
        if bot_hits and top_hits:
            anchor = bot_hits[0]
            for node in bot_hits[1:] + top_hits:
                g.add_edge(anchor, node)

    # 3. Map every declared port to the physical shape it touches
    missing_port_shapes: List[str] = []
    port_to_node: Dict[str, Tuple[str, str, int]] = {}
    for port in spec.ports:
        lspec = stackup.get_layer(port.layer)
        px, py = port.xy
        probe = gdstk.rectangle((px - 0.05, py - 0.05), (px + 0.05, py + 0.05))
        matched = None
        for idx, mp in enumerate(merged_layer_polys.get(lspec.name, [])):
            if _polys_touch_or_overlap(probe, mp, tol=0.05):
                matched = ("shape", lspec.name, idx)
                break
        if matched is None:
            missing_port_shapes.append(f"Port '{port.name}' at {port.xy} on {lspec.name} has no metal shape")
        else:
            port_to_node[port.name] = matched

    # 4. Extract physical connected components
    shape_to_phys_net: Dict[Tuple[str, str, int], str] = {}
    extracted_nets: Dict[str, List[str]] = {}
    floating_islands = 0

    for comp_idx, comp in enumerate(nx.connected_components(g)):
        phys_name = f"phys_{comp_idx}"
        for n in comp:
            shape_to_phys_net[n] = phys_name
        ports_here = [pname for pname, snode in port_to_node.items() if snode in comp]
        extracted_nets[phys_name] = sorted(ports_here)
        if len(ports_here) == 0:
            floating_islands += 1

    # 5. Compare extracted physical nets vs expected schematic nets
    expected_groups: Dict[str, List[Port]] = {}
    for port in spec.ports:
        expected_groups.setdefault(port.net_name, []).append(port)

    opens: List[str] = []
    phys_to_expected: Dict[str, Set[str]] = {}
    for exp_net, plist in expected_groups.items():
        phys_ids: Set[str] = set()
        for p in plist:
            if p.name in port_to_node:
                p_id = shape_to_phys_net[port_to_node[p.name]]
                phys_ids.add(p_id)
                phys_to_expected.setdefault(p_id, set()).add(exp_net)
        if len(phys_ids) > 1:
            opens.append(f"Open on schematic net '{exp_net}': ports {[p.name for p in plist]} split across {sorted(phys_ids)}")

    shorts: List[str] = []
    for p_id, exp_set in phys_to_expected.items():
        if len(exp_set) > 1:
            shorts.append(f"Physical short on {p_id}: schematic nets {sorted(exp_set)} are connected")

    passed = (
        len(opens) == 0
        and len(shorts) == 0
        and floating_islands == 0
        and len(missing_port_shapes) == 0
    )

    return LVSReport(
        lvs_passed=passed,
        opens=opens,
        shorts=shorts,
        floating_islands=floating_islands,
        missing_port_shapes=missing_port_shapes,
        extracted_nets=extracted_nets,
    )
