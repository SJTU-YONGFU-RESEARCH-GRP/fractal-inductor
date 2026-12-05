"""Standalone 1-layer and 2-layer inductor & transformer PCells (1-port, 2-port, N-port)."""

from __future__ import annotations

from typing import List, Optional, Tuple
from ..geometry import BendStyle, PCellSpec, Point2D, Port, TracePath, ViaArray, max_via_array
from ..pcell import PCell
from ..stackup import GENERIC_2L_10U_1U, Stackup


class SingleLayerSpiral(PCell):
    """1-port planar spiral on primary metal (with optional 2-layer underpass exit)."""

    def __init__(
        self,
        turns: int = 2,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "octagonal",
        exit_via_underpass: bool = False,
    ) -> None:
        self.turns = turns
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style
        self.exit_via_underpass = exit_via_underpass

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um
        pitch = w + s

        pts: List[Point2D] = []
        # Start at bottom edge, slightly left of center
        x_start = 0.5 * cw - 0.5 * pitch
        pts.append((x_start, 0.0))

        left = 0.5 * w + 1.0
        right = cw - 0.5 * w - 1.0
        bottom = 0.5 * w + 1.0
        top = ch - 0.5 * w - 1.0

        for t in range(self.turns):
            l_t = left + t * pitch
            r_t = right - t * pitch
            b_t = bottom + t * pitch
            t_t = top - t * pitch
            if l_t + 0.5 * w >= r_t - 0.5 * w or b_t + 0.5 * w >= t_t - 0.5 * w:
                break
            if t == 0:
                pts.append((x_start, b_t))
                pts.append((l_t, b_t))
            else:
                pts.append((l_t, b_t))
            pts.append((l_t, t_t))
            pts.append((r_t, t_t))
            pts.append((r_t, b_t + pitch))
            if t < self.turns - 1:
                pts.append((l_t + pitch, b_t + pitch))

        inner_pt = pts[-1]
        traces = [
            TracePath(
                points=tuple(pts),
                width_um=w,
                layer=stackup.primary_layer,
                net_name="coil",
                bend_style=self.bend_style,
            )
        ]
        vias: List[ViaArray] = []
        ports: List[Port] = [
            Port(name="P1", side="S", xy=(x_start, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil")
        ]

        if self.exit_via_underpass:
            exit_x = 0.5 * cw + 0.5 * pitch
            vspec = stackup.get_via(stackup.default_via)
            vias.append(max_via_array(inner_pt, w, vspec, net_name="coil"))
            traces.append(
                TracePath(
                    points=(inner_pt, (exit_x, inner_pt[1]), (exit_x, 0.0)),
                    width_um=w,
                    layer=stackup.secondary_layer,
                    net_name="coil",
                    bend_style=self.bend_style,
                )
            )
            ports.append(
                Port(name="P2", side="S", xy=(exit_x, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil")
            )
        else:
            ports.append(
                Port(name="P2", side="INTERNAL", xy=inner_pt, layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="coil")
            )

        return PCellSpec(
            name=f"SingleLayerSpiral_{self.turns}T_{self.bend_style}",
            traces=traces,
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "1-port_spiral", "turns": self.turns},
        )


class DifferentialSymmetricInductor(PCell):
    """2-layer symmetric differential inductor with M1/M2 crossover and optional center tap."""

    def __init__(
        self,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "octagonal",
        center_tap: bool = True,
    ) -> None:
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style
        self.center_tap = center_tap

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um
        pitch = w + s

        cx = 0.5 * cw
        x_p1 = cx - 0.6 * pitch
        x_p2 = cx + 0.6 * pitch
        x_left = 0.5 * w + 1.0
        x_right = cw - 0.5 * w - 1.0
        y_bot = 0.5 * w + 2.0
        y_top = ch - 0.5 * w - 2.0
        y_cross = y_top - pitch

        # Left half outer -> top crossover entry
        left_outer = TracePath(
            points=((x_p1, 0.0), (x_p1, y_bot), (x_left, y_bot), (x_left, y_top), (cx - 0.8 * pitch, y_top)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )
        # Right half outer -> top crossover entry
        right_outer = TracePath(
            points=((x_p2, 0.0), (x_p2, y_bot), (x_right, y_bot), (x_right, y_top), (cx + 0.8 * pitch, y_top)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )

        # Crossover: left_top -> right_inner (on M2), right_top -> left_inner (on M1 underpass)
        x_in_l = x_left + pitch
        x_in_r = x_right - pitch
        y_in_b = y_bot + pitch

        cross_m2 = TracePath(
            points=((cx - 0.8 * pitch, y_top), (cx + 0.8 * pitch, y_cross), (x_in_r, y_cross)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )
        cross_m1 = TracePath(
            points=((cx + 0.8 * pitch, y_top), (cx - 0.8 * pitch, y_cross), (x_in_l, y_cross)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )

        # Inner loop on M2 connecting x_in_l and x_in_r along bottom
        inner_loop = TracePath(
            points=((x_in_l, y_cross), (x_in_l, y_in_b), (x_in_r, y_in_b), (x_in_r, y_cross)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array((cx + 0.8 * pitch, y_top), w, vspec, net_name="coil"),
            max_via_array((x_in_l, y_cross), w, vspec, net_name="coil"),
        ]
        traces = [left_outer, right_outer, cross_m2, cross_m1, inner_loop]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
        ]

        if self.center_tap:
            traces.append(
                TracePath(
                    points=((cx, y_in_b), (cx, ch)),
                    width_um=w,
                    layer=stackup.secondary_layer,
                    net_name="coil",
                    bend_style="manhattan",
                )
            )
            vias.append(max_via_array((cx, y_in_b), w, vspec, net_name="coil"))
            ports.append(
                Port(name="CT", side="N", xy=(cx, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="tap", net_name="coil")
            )

        return PCellSpec(
            name=f"DiffSymInductor_{self.bend_style}",
            traces=traces,
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "differential_symmetric", "center_tap": self.center_tap},
        )


class InterleavedTransformer(PCell):
    """2-port (4-terminal) planar interleaved primary & secondary transformer."""

    def __init__(
        self,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "octagonal",
    ) -> None:
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um
        pitch = w + s

        # Primary (outer ring, South ports)
        p_l = 0.5 * w + 1.0
        p_r = cw - 0.5 * w - 1.0
        p_b = 0.5 * w + 1.0
        p_t = ch - 0.5 * w - 1.0
        px1 = 0.5 * cw - 0.6 * pitch
        px2 = 0.5 * cw + 0.6 * pitch

        pri_trace = TracePath(
            points=((px1, 0.0), (px1, p_b), (p_l, p_b), (p_l, p_t), (p_r, p_t), (p_r, p_b), (px2, p_b), (px2, 0.0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style=self.bend_style,
        )

        # Secondary (inner interleaved ring, North ports)
        s_l = p_l + pitch
        s_r = p_r - pitch
        s_b = p_b + pitch
        s_t = p_t - pitch
        sx1 = 0.5 * cw - 0.6 * pitch
        sx2 = 0.5 * cw + 0.6 * pitch

        sec_inner = TracePath(
            points=((sx1, s_t), (s_l, s_t), (s_l, s_b), (s_r, s_b), (s_r, s_t), (sx2, s_t)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="sec",
            bend_style=self.bend_style,
        )
        # Exit secondary North ports on secondary_layer to cross over primary top trace cleanly
        sec_exit_1 = TracePath(
            points=((sx1, s_t), (sx1, ch)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
        )
        sec_exit_2 = TracePath(
            points=((sx2, s_t), (sx2, ch)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
        )

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array((sx1, s_t), w, vspec, net_name="sec"),
            max_via_array((sx2, s_t), w, vspec, net_name="sec"),
        ]
        ports = [
            Port(name="P1_P", side="S", xy=(px1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="S", xy=(px2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="N", xy=(sx1, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="N", xy=(sx2, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="signal", net_name="sec"),
        ]

        return PCellSpec(
            name=f"InterleavedTransformer_{self.bend_style}",
            traces=[pri_trace, sec_inner, sec_exit_1, sec_exit_2],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "2-port_interleaved_transformer"},
        )


class BroadsideStackedTransformer(PCell):
    """2-layer broadside-coupled transformer (primary on M2, secondary directly below on M1)."""

    def __init__(
        self,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "octagonal",
    ) -> None:
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um
        pitch = w + s

        l = 0.5 * w + 2.0
        r = cw - 0.5 * w - 2.0
        b = 0.5 * w + 2.0
        t = ch - 0.5 * w - 2.0
        x1 = 0.5 * cw - 0.6 * pitch
        x2 = 0.5 * cw + 0.6 * pitch

        pri = TracePath(
            points=((x1, 0.0), (x1, b), (l, b), (l, t), (r, t), (r, b), (x2, b), (x2, 0.0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style=self.bend_style,
        )
        sec = TracePath(
            points=((x1, ch), (x1, t), (l, t), (l, b), (r, b), (r, t), (x2, t), (x2, ch)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
            bend_style=self.bend_style,
        )

        ports = [
            Port(name="P1_P", side="S", xy=(x1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="S", xy=(x2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="N", xy=(x1, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="N", xy=(x2, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="signal", net_name="sec"),
        ]

        return PCellSpec(
            name=f"BroadsideTransformer_{self.bend_style}",
            traces=[pri, sec],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "2-port_broadside_transformer"},
        )


class MultiPortCoupledArray(PCell):
    """N-port coupled-line / meander array across 1 or 2 layers."""

    def __init__(
        self,
        num_lines: int = 3,
        two_layer: bool = True,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
    ) -> None:
        self.num_lines = num_lines
        self.two_layer = two_layer
        self.width_um = width_um
        self.space_um = space_um

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um
        pitch = w + s

        total_span = (self.num_lines - 1) * pitch
        y0 = 0.5 * (ch - total_span)
        if y0 - 0.5 * w < 0:
            raise ValueError(f"{self.num_lines} lines with pitch {pitch} exceed cell height {ch}")

        traces: List[TracePath] = []
        ports: List[Port] = []
        for i in range(self.num_lines):
            y = y0 + i * pitch
            layer = stackup.primary_layer if (not self.two_layer or i % 2 == 0) else stackup.secondary_layer
            net = f"line{i}"
            traces.append(TracePath(points=((0.0, y), (cw, y)), width_um=w, layer=layer, net_name=net))
            ports.append(Port(name=f"W{i+1}", side="W", xy=(0.0, y), layer=layer, width_um=w, angle_deg=180.0, role="signal", net_name=net))
            ports.append(Port(name=f"E{i+1}", side="E", xy=(cw, y), layer=layer, width_um=w, angle_deg=0.0, role="signal", net_name=net))

        return PCellSpec(
            name=f"MultiPortCoupledArray_{self.num_lines}L",
            traces=traces,
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": f"{2 * self.num_lines}-terminal_coupled_array", "num_lines": self.num_lines},
        )
