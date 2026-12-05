"""Abutment and composition engine for modular/tileable inductor & transformer PCells."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Literal, Sequence, Tuple
import networkx as nx

from .drc import VerificationReport, verify_pcell
from .geometry import PCellSpec, Point2D, Port, PortSide, TracePath, ViaArray
from .pcell import PCell
from .stackup import GENERIC_2L_10U_1U, Stackup


@dataclass(frozen=True)
class TilePlacement:
    """Placement of a PCell tile on a (row, col) abutment grid."""

    pcell: PCell
    row: int
    col: int
    rot_deg: Literal[0, 90, 180, 270] = 0
    mirror_x: bool = False
    mirror_y: bool = False


def _transform_point(
    pt: Point2D,
    cell_w: float,
    cell_h: float,
    rot_deg: int,
    mirror_x: bool,
    mirror_y: bool,
    dx: float,
    dy: float,
) -> Point2D:
    x, y = pt
    if mirror_x:
        x = cell_w - x
    if mirror_y:
        y = cell_h - y

    if rot_deg == 0:
        rx, ry = x, y
    elif rot_deg == 90:
        rx, ry = cell_h - y, x
    elif rot_deg == 180:
        rx, ry = cell_w - x, cell_h - y
    elif rot_deg == 270:
        rx, ry = y, cell_w - x
    else:
        raise ValueError(f"rot_deg must be 0, 90, 180, or 270; got {rot_deg}")

    return (round(rx + dx, 6), round(ry + dy, 6))


def _infer_side(xy: Point2D, total_w: float, total_h: float, tol: float = 1e-3) -> PortSide:
    x, y = xy
    if abs(y - total_h) <= tol:
        return "N"
    if abs(y) <= tol:
        return "S"
    if abs(x - total_w) <= tol:
        return "E"
    if abs(x) <= tol:
        return "W"
    return "INTERNAL"


class AbutmentComposer(PCell):
    """Composes multiple PCell tiles into a single stitched inductor/transformer PCell."""

    def __init__(
        self,
        name: str,
        placements: Sequence[TilePlacement],
        promote_outer_abut_to_signal: bool = True,
    ) -> None:
        if not placements:
            raise ValueError("AbutmentComposer requires at least one TilePlacement")
        self.name = name
        self.placements = list(placements)
        self.promote_outer_abut_to_signal = promote_outer_abut_to_signal

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        cell_w, cell_h = stackup.default_cell_size_um
        max_row = max(p.row for p in self.placements)
        max_col = max(p.col for p in self.placements)
        total_w = (max_col + 1) * cell_w
        total_h = (max_row + 1) * cell_h

        raw_traces: List[TracePath] = []
        raw_vias: List[ViaArray] = []
        raw_ports: List[Tuple[int, Port]] = []

        # 1. Transform each tile into global composite coordinates with unique per-tile net prefix
        for idx, pl in enumerate(self.placements):
            tile_spec = pl.pcell.build(stackup)
            tw, th = tile_spec.cell_size_um
            if abs(tw - cell_w) > 1e-3 or abs(th - cell_h) > 1e-3:
                raise ValueError(
                    f"Tile {tile_spec.name} size {tile_spec.cell_size_um} does not match {stackup.default_cell_size_um}"
                )
            dx = pl.col * cell_w
            dy = pl.row * cell_h
            prefix = f"t{idx}_"

            for tr in tile_spec.traces:
                new_pts = tuple(
                    _transform_point(pt, cell_w, cell_h, pl.rot_deg, pl.mirror_x, pl.mirror_y, dx, dy)
                    for pt in tr.points
                )
                raw_traces.append(
                    TracePath(
                        points=new_pts,
                        width_um=tr.width_um,
                        layer=tr.layer,
                        net_name=prefix + tr.net_name,
                        bend_style=tr.bend_style,
                        chamfer_um=tr.chamfer_um,
                    )
                )

            for via in tile_spec.vias:
                nc = _transform_point(
                    via.center, cell_w, cell_h, pl.rot_deg, pl.mirror_x, pl.mirror_y, dx, dy
                )
                raw_vias.append(
                    ViaArray(
                        center=nc,
                        via_name=via.via_name,
                        rows=via.rows,
                        cols=via.cols,
                        net_name=prefix + via.net_name,
                    )
                )

            for pt in tile_spec.ports:
                nxy = _transform_point(
                    pt.xy, cell_w, cell_h, pl.rot_deg, pl.mirror_x, pl.mirror_y, dx, dy
                )
                raw_ports.append(
                    (
                        idx,
                        Port(
                            name=f"t{idx}_{pt.name}",
                            side=_infer_side(nxy, total_w, total_h),
                            xy=nxy,
                            layer=pt.layer,
                            width_um=pt.width_um,
                            angle_deg=(pt.angle_deg + pl.rot_deg) % 360,
                            role=pt.role,
                            net_name=prefix + pt.net_name,
                        ),
                    )
                )

        # 2. Stitch matching interior ports at identical (x, y, layer)
        net_graph = nx.Graph()
        for tr in raw_traces:
            net_graph.add_node(tr.net_name)
        for via in raw_vias:
            net_graph.add_node(via.net_name)
        for _, port in raw_ports:
            net_graph.add_node(port.net_name)

        coord_buckets: Dict[Tuple[int, int, str], List[Tuple[int, Port]]] = {}
        for idx, port in raw_ports:
            key = (round(port.xy[0] * 1000), round(port.xy[1] * 1000), stackup.get_layer(port.layer).name)
            coord_buckets.setdefault(key, []).append((idx, port))

        stitched_port_names: set[str] = set()
        for key, group in coord_buckets.items():
            if len(group) >= 2:
                # Stitch all ports meeting at this seam coordinate
                base_net = group[0][1].net_name
                for _, p in group[1:]:
                    net_graph.add_edge(base_net, p.net_name)
                for _, p in group:
                    stitched_port_names.add(p.name)

        # Map each local net to its canonical stitched net name
        net_map: Dict[str, str] = {}
        for comp_idx, comp in enumerate(nx.connected_components(net_graph)):
            canon = f"net{comp_idx}"
            for n in comp:
                net_map[n] = canon

        final_traces = [
            TracePath(
                points=tr.points,
                width_um=tr.width_um,
                layer=tr.layer,
                net_name=net_map[tr.net_name],
                bend_style=tr.bend_style,
                chamfer_um=tr.chamfer_um,
            )
            for tr in raw_traces
        ]
        final_vias = [
            ViaArray(
                center=via.center,
                via_name=via.via_name,
                rows=via.rows,
                cols=via.cols,
                net_name=net_map[via.net_name],
            )
            for via in raw_vias
        ]

        final_ports: List[Port] = []
        ext_counter = 1
        for _, port in raw_ports:
            if port.name in stitched_port_names:
                continue
            outer_side = _infer_side(port.xy, total_w, total_h)
            role = port.role
            pname = port.name
            if role == "abut" and outer_side != "INTERNAL" and self.promote_outer_abut_to_signal:
                role = "signal"
                pname = f"P{ext_counter}"
                ext_counter += 1
            elif role in ("signal", "tap"):
                pname = f"P{ext_counter}"
                ext_counter += 1

            final_ports.append(
                Port(
                    name=pname,
                    side=outer_side,
                    xy=port.xy,
                    layer=port.layer,
                    width_um=port.width_um,
                    angle_deg=port.angle_deg,
                    role=role,
                    net_name=net_map[port.net_name],
                )
            )

        return PCellSpec(
            name=self.name,
            traces=final_traces,
            vias=final_vias,
            ports=final_ports,
            cell_size_um=(total_w, total_h),
            metadata={
                "num_tiles": len(self.placements),
                "grid": (max_row + 1, max_col + 1),
                "stitched_seams": len(stitched_port_names) // 2,
            },
        )

    def verify(self, stackup: Stackup = GENERIC_2L_10U_1U) -> VerificationReport:
        return verify_pcell(self.build(stackup), stackup, allow_open_abut_ports=False)
