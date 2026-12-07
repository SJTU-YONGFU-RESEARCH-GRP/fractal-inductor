"""Standalone 1-layer and 2-layer inductor & transformer PCells (1-port, 2-port, N-port)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional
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
        # Symmetric South port pair: P1 enters at x_p1, P2 exits straight South at x_p2
        x_p1 = 0.5 * cw - 0.5 * pitch
        x_p2 = 0.5 * cw + 0.5 * pitch
        pts.append((x_p1, 0.0))

        margin = max(2.0, s)
        left = 0.5 * w + margin
        right = cw - 0.5 * w - margin
        bottom = 0.5 * w + margin
        top = ch - 0.5 * w - margin

        for t in range(self.turns):
            l_t = left + t * pitch
            r_t = right - t * pitch
            b_t = bottom + t * pitch
            t_t = top - t * pitch
            if l_t + 0.5 * w >= r_t - 0.5 * w or b_t + 0.5 * w >= t_t - 0.5 * w:
                break
            if t == 0:
                pts.append((x_p1, b_t))
            pts.append((l_t, b_t))
            pts.append((l_t, t_t))
            pts.append((r_t, t_t))
            pts.append((r_t, b_t + pitch))
            if t == self.turns - 1:
                pts.append((x_p2, b_t + pitch))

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
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil")
        ]

        if self.exit_via_underpass:
            vspec = stackup.get_via(stackup.default_via)
            vias.append(max_via_array(inner_pt, w, vspec, net_name="coil"))
            traces.append(
                TracePath(
                    points=(inner_pt, (x_p2, 0.0)),
                    width_um=w,
                    layer=stackup.secondary_layer,
                    net_name="coil",
                    bend_style="manhattan",
                )
            )
            ports.append(
                Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil")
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
        margin_x = max(1.0, 0.5 * s)
        margin_y = max(2.0, s)
        x_left = 0.5 * w + margin_x
        x_right = cw - 0.5 * w - margin_x
        y_bot = 0.5 * w + margin_y
        y_top = ch - 0.5 * w - margin_y
        y_cross = y_top - 1.5 * pitch
        dx_cross = pitch
        cross_chamfer = 0.4 * w if self.bend_style == "octagonal" else None

        # Continuous M2 path: P1 -> left outer -> top -> M2 crossover -> inner right -> inner bottom -> inner left
        x_in_l = x_left + pitch
        x_in_r = x_right - pitch
        y_in_b = y_bot + pitch

        m2_continuous = TracePath(
            points=(
                (x_p1, 0.0),
                (x_p1, y_bot),
                (x_left, y_bot),
                (x_left, y_top),
                (cx - dx_cross, y_top),
                (cx + dx_cross, y_cross),
                (x_in_r, y_cross),
                (x_in_r, y_in_b),
                (x_in_l, y_in_b),
                (x_in_l, y_cross),
            ),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=self.bend_style,
            chamfer_um=cross_chamfer,
        )
        # Right half outer -> top crossover entry (continuous M2 up to via drop)
        right_outer = TracePath(
            points=((x_p2, 0.0), (x_p2, y_bot), (x_right, y_bot), (x_right, y_top), (cx + dx_cross, y_top)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=self.bend_style,
            chamfer_um=cross_chamfer,
        )
        # M1 underpass bridge connecting right_outer to inner left
        cross_m1 = TracePath(
            points=((cx + dx_cross, y_top), (cx - dx_cross, y_cross), (x_in_l, y_cross)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style="manhattan",
        )

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array((cx + dx_cross, y_top), w, vspec, net_name="coil"),
            max_via_array((x_in_l, y_cross), w, vspec, net_name="coil"),
        ]
        traces = [m2_continuous, right_outer, cross_m1]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
        ]

        if self.center_tap:
            # Route CT South on M1 so it never crosses the top M1 underpass bridge (cross_m1)
            traces.append(
                TracePath(
                    points=((cx, y_in_b), (cx, 0.0)),
                    width_um=w,
                    layer=stackup.secondary_layer,
                    net_name="coil",
                    bend_style="manhattan",
                )
            )
            vias.append(max_via_array((cx, y_in_b), w, vspec, net_name="coil"))
            ports.append(
                Port(name="CT", side="S", xy=(cx, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="tap", net_name="coil")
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
        margin = max(2.0, s)
        p_l = 0.5 * w + margin
        p_r = cw - 0.5 * w - margin
        p_b = 0.5 * w + margin
        p_t = ch - 0.5 * w - margin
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

        edge_margin = max(2.0, s)
        l = 0.5 * w + edge_margin
        r = cw - 0.5 * w - edge_margin
        b = 0.5 * w + edge_margin
        t = ch - 0.5 * w - edge_margin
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


class Figure8DifferentialInductor(PCell):
    """Counter-wound Figure-8 differential inductor for far-field magnetic EMI cancellation.

    Both differential ports (P1, P2) terminate on ``primary_layer`` with a
    maximized via-array return transition so external routing stays on the
    thick top metal.
    """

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

        margin = max(2.0, s)
        left = 0.5 * w + margin
        right = cw - 0.5 * w - margin
        y_pad = 0.5 * w + margin
        # Raise bottom by 1.1*pitch so P2 can return to primary_layer at (x_r_in, y_pad) with clean DRC clearance
        bottom = y_pad + 1.1 * pitch
        top = ch - 0.5 * w - margin
        cx = 0.5 * cw
        cy = 0.5 * ch
        # Offset > 1*pitch from center so M1 CT trace (x=cx) and M1 exit_m1 (x=x_r_in) plus CT via pad stay > s apart
        x_l_in = cx - 1.15 * pitch
        x_r_in = cx + 1.15 * pitch

        # Counter-wound Figure-8: Left lobe CW -> horizontal M2 bridge at y=cy -> Right lobe CCW -> M1 underpass -> M2 exit to P2
        p_bridge_l = (x_l_in, cy)
        p_bridge_r = (x_r_in, cy)
        p_via_exit = (0.5 * (x_r_in + right), top)
        p_via_p2 = (0.5 * (x_r_in + right), y_pad)

        coil_m2 = TracePath(
            points=(
                (x_l_in, 0.0),
                (x_l_in, bottom),
                (left, bottom),
                (left, top),
                (x_l_in, top),
                p_bridge_l,
                p_bridge_r,
                (x_r_in, bottom),
                (right, bottom),
                (right, top),
                p_via_exit,
            ),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )
        # Wide 2*w M1 underpass in open right-lobe interior (halves M1 resistance and avoids M2 overlap)
        exit_m1 = TracePath(
            points=(p_via_exit, p_via_p2),
            width_um=2.0 * w,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style="manhattan",
        )
        p2_m2 = TracePath(
            points=(p_via_p2, (x_r_in, y_pad), (x_r_in, 0.0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style="manhattan",
        )
        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array(p_via_exit, w, vspec, net_name="coil"),
            max_via_array(p_via_p2, w, vspec, net_name="coil"),
        ]
        traces = [coil_m2, exit_m1, p2_m2]

        ports: List[Port] = [
            Port(name="P1", side="S", xy=(x_l_in, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_r_in, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
        ]
        if self.center_tap:
            # Tap at (cx, cy) on M2 bridge -> M1 straight North to CT(cx, ch)
            ct_pt = (cx, cy)
            vias.append(max_via_array(ct_pt, w, vspec, net_name="coil"))
            traces.append(
                TracePath(
                    points=(ct_pt, (cx, ch)),
                    width_um=w,
                    layer=stackup.secondary_layer,
                    net_name="coil",
                    bend_style="manhattan",
                )
            )
            ports.append(
                Port(name="CT", side="N", xy=(cx, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="tap", net_name="coil")
            )

        return PCellSpec(
            name=f"Figure8DiffInductor_{self.bend_style}",
            traces=traces,
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "figure8_differential_inductor", "emi_cancellation": "anti-phase_2lobe"},
        )


class AsymmetricTransformer(PCell):
    """2-port asymmetric 1:N turns-ratio planar transformer for impedance matching."""

    def __init__(
        self,
        sec_turns: int = 2,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "octagonal",
    ) -> None:
        self.sec_turns = sec_turns
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um
        pitch = w + s

        margin = max(2.0, s)
        p_l = 0.5 * w + margin
        p_r = cw - 0.5 * w - margin
        p_b = 0.5 * w + margin
        p_t = ch - 0.5 * w - margin
        px1 = 0.5 * cw - 0.6 * pitch
        px2 = 0.5 * cw + 0.6 * pitch

        pri_trace = TracePath(
            points=((px1, 0.0), (px1, p_b), (p_l, p_b), (p_l, p_t), (p_r, p_t), (p_r, p_b), (px2, p_b), (px2, 0.0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style=self.bend_style,
        )

        # Multi-turn inner secondary winding (clockwise from top-right s_start to inner s_end)
        sec_bend: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style
        sx1 = 0.5 * cw - 0.6 * pitch
        sx2 = 0.5 * cw + 0.6 * pitch
        sec_pts: List[Point2D] = []
        s_start = (sx2, p_t - pitch)
        sec_pts.append(s_start)
        for t in range(self.sec_turns):
            off = (t + 1) * pitch
            l_t = p_l + off
            r_t = p_r - off
            b_t = p_b + off
            t_t = p_t - off
            if l_t + 0.5 * w >= r_t - 0.5 * w or b_t + 0.5 * w >= t_t - 0.5 * w:
                break
            sec_pts.extend([(r_t, t_t), (r_t, b_t), (l_t, b_t)])
            if t < self.sec_turns - 1:
                sec_pts.append((l_t, t_t - pitch))
        s_end = sec_pts[-1]

        sec_coil = TracePath(
            points=tuple(sec_pts),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="sec",
            bend_style=sec_bend,
        )
        sec_exit_1 = TracePath(points=(s_start, (sx2, ch)), width_um=w, layer=stackup.secondary_layer, net_name="sec")
        sec_exit_2 = TracePath(points=(s_end, (sx1, s_end[1]), (sx1, ch)), width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style="manhattan")

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array(s_start, w, vspec, net_name="sec"),
            max_via_array(s_end, w, vspec, net_name="sec"),
        ]
        ports = [
            Port(name="P1_P", side="S", xy=(px1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="S", xy=(px2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="N", xy=(sx1, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="N", xy=(sx2, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="signal", net_name="sec"),
        ]

        return PCellSpec(
            name=f"AsymmetricTransformer_1to{self.sec_turns}_{self.bend_style}",
            traces=[pri_trace, sec_coil, sec_exit_1, sec_exit_2],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": f"2-port_asymmetric_1:{self.sec_turns}_transformer", "turns_ratio": float(self.sec_turns)},
        )


class PlanarMarchandBalun(PCell):
    """2-layer broadside-coupled planar Marchand/Guanella balun (unbalanced-to-balanced + center tap)."""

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

        margin = max(2.0, s)
        left = 0.5 * w + margin
        right = cw - 0.5 * w - margin
        bottom = 0.5 * w + margin
        top = ch - 0.5 * w - margin
        cx = 0.5 * cw

        px1 = cx - 0.6 * pitch
        px2 = cx + 0.6 * pitch
        # Unbalanced primary on M2 (South P_UNBAL, GND)
        pri_pts = ((px1, 0.0), (px1, bottom), (left, bottom), (left, top), (right, top), (right, bottom), (px2, bottom), (px2, 0.0))
        pri_trace = TracePath(
            points=pri_pts,
            width_um=w,
            layer=stackup.primary_layer,
            net_name="unbal",
            bend_style=self.bend_style,
        )

        # Balanced secondary directly below on M1 (North P_BAL_P, P_BAL_N + South CT_GND tap)
        sec_pts = ((px1, ch), (px1, top), (left, top), (left, bottom), (right, bottom), (right, top), (px2, top), (px2, ch))
        sec_trace = TracePath(
            points=sec_pts,
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="bal",
            bend_style=self.bend_style,
        )
        ct_trace = TracePath(
            points=((cx, bottom), (cx, 0.0)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="bal",
            bend_style="manhattan",
        )

        ports = [
            Port(name="P_UNBAL", side="S", xy=(px1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="unbal"),
            Port(name="GND", side="S", xy=(px2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="unbal"),
            Port(name="P_BAL_P", side="N", xy=(px1, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="signal", net_name="bal"),
            Port(name="P_BAL_N", side="N", xy=(px2, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="signal", net_name="bal"),
            Port(name="CT_GND", side="S", xy=(cx, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="tap", net_name="bal"),
        ]

        return PCellSpec(
            name=f"PlanarMarchandBalun_{self.bend_style}",
            traces=[pri_trace, sec_trace, ct_trace],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "planar_marchand_balun", "coupling": "broadside"},
        )


class StackedSpiralInductor(PCell):
    """2-layer series-aiding stacked spiral inductor (constructive mutual flux)."""

    def __init__(
        self,
        turns_per_layer: int = 2,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "octagonal",
    ) -> None:
        self.turns_per_layer = turns_per_layer
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um
        pitch = w + s

        x_p1 = 0.5 * cw - 0.5 * pitch
        x_p2 = 0.5 * cw + 0.5 * pitch
        margin = max(2.0, s)
        left = 0.5 * w + margin
        right = cw - 0.5 * w - margin
        bottom = 0.5 * w + margin
        top = ch - 0.5 * w - margin

        pri_pts: List[Point2D] = [(x_p1, 0.0)]
        sec_pts_rev: List[Point2D] = [(x_p2, 0.0)]
        for t in range(self.turns_per_layer):
            l_t = left + t * pitch
            r_t = right - t * pitch
            b_t = bottom + t * pitch
            t_t = top - t * pitch
            if l_t + 0.5 * w >= r_t - 0.5 * w or b_t + 0.5 * w >= t_t - 0.5 * w:
                break
            if t == 0:
                pri_pts.append((x_p1, b_t))
                sec_pts_rev.append((x_p2, b_t))
            pri_pts.extend([(l_t, b_t), (l_t, t_t), (r_t, t_t)])
            sec_pts_rev.extend([(r_t, b_t), (r_t, t_t), (l_t, t_t)])
            if t < self.turns_per_layer - 1:
                pri_pts.append((r_t, b_t + pitch))
                sec_pts_rev.append((l_t, b_t + pitch))
            else:
                pri_pts.append((r_t, 0.5 * ch))
                sec_pts_rev.append((l_t, 0.5 * ch))

        via_pt = (0.5 * cw, 0.5 * ch)
        pri_pts.append(via_pt)
        sec_pts = list(reversed(sec_pts_rev))
        sec_pts.insert(0, via_pt)

        vspec = stackup.get_via(stackup.default_via)
        traces = [
            TracePath(points=tuple(pri_pts), width_um=w, layer=stackup.primary_layer, net_name="coil", bend_style=self.bend_style),
            TracePath(points=tuple(sec_pts), width_um=w, layer=stackup.secondary_layer, net_name="coil", bend_style=self.bend_style),
        ]
        vias = [max_via_array(via_pt, w, vspec, net_name="coil")]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
        ]
        return PCellSpec(
            name=f"StackedSpiral_{self.turns_per_layer}Lx2_{self.bend_style}",
            traces=traces,
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "stacked_spiral", "turns_per_layer": self.turns_per_layer, "coupling": "series_aiding"},
        )


class StackedAutotransformer(PCell):
    """3-terminal 2-layer tapped autotransformer with series-aiding primary/secondary."""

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

        x_p1 = 0.5 * cw - 0.5 * pitch
        x_p2 = 0.5 * cw + 0.5 * pitch
        margin = max(2.0, s)
        left = 0.5 * w + margin
        right = cw - 0.5 * w - margin
        bottom = 0.5 * w + margin
        top = ch - 0.5 * w - margin

        l_in = left + pitch
        r_in = right - pitch
        b_in = bottom + pitch
        t_in = top - pitch
        tap_pt = (0.5 * cw, t_in)
        pri_pts: List[Point2D] = [
            (x_p1, 0.0), (x_p1, bottom), (left, bottom), (left, top),
            (right, top), (right, b_in), (l_in, b_in), (l_in, t_in), tap_pt,
        ]
        sec_pts: List[Point2D] = [tap_pt, (r_in, t_in), (r_in, b_in), (x_p2, b_in), (x_p2, 0.0)]
        tap_lead: List[Point2D] = [tap_pt, (0.5 * cw, ch)]

        vspec = stackup.get_via(stackup.default_via)
        traces = [
            TracePath(points=tuple(pri_pts), width_um=w, layer=stackup.primary_layer, net_name="auto", bend_style=self.bend_style),
            TracePath(points=tuple(sec_pts), width_um=w, layer=stackup.secondary_layer, net_name="auto", bend_style=self.bend_style),
            TracePath(points=tuple(tap_lead), width_um=w, layer=stackup.secondary_layer, net_name="auto", bend_style="manhattan"),
        ]
        vias = [max_via_array(tap_pt, w, vspec, net_name="auto")]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="auto"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="auto"),
            Port(name="TAP", side="N", xy=(0.5 * cw, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="tap", net_name="auto"),
        ]
        return PCellSpec(
            name=f"StackedAutotransformer_{self.bend_style}",
            traces=traces,
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "stacked_autotransformer", "coupling": "series_aiding"},
        )


class CoupledHairpinResonator(PCell):
    """2-port edge-coupled U-hairpin bandpass resonator pair on primary metal."""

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

        x_left = 0.5 * cw - 0.5 * pitch
        x_right = 0.5 * cw + 0.5 * pitch
        y_top = ch - max(0.5 * w + s, 0.18 * ch)
        y_bot = max(0.5 * w + s, 0.18 * ch)

        pri_pts: List[Point2D] = [(0.0, y_top), (x_left, y_top), (x_left, y_bot), (0.0, y_bot)]
        sec_pts: List[Point2D] = [(cw, y_top), (x_right, y_top), (x_right, y_bot), (cw, y_bot)]

        traces = [
            TracePath(points=tuple(pri_pts), width_um=w, layer=stackup.primary_layer, net_name="res1", bend_style=self.bend_style),
            TracePath(points=tuple(sec_pts), width_um=w, layer=stackup.primary_layer, net_name="res2", bend_style=self.bend_style),
        ]
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, y_top), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="res1"),
            Port(name="P1_N", side="W", xy=(0.0, y_bot), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="res1"),
            Port(name="P2_P", side="E", xy=(cw, y_top), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="res2"),
            Port(name="P2_N", side="E", xy=(cw, y_bot), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="res2"),
        ]
        return PCellSpec(
            name=f"CoupledHairpinResonator_{self.bend_style}",
            traces=traces,
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "coupled_hairpin_resonator", "coupling": "edge_coupled"},
        )


class DualLayerSolenoidInductor(PCell):
    """1-port 2-layer planar-integrated solenoid confining magnetic flux horizontally."""

    def __init__(
        self,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "manhattan",
    ) -> None:
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um

        x_cols = [0.18 * cw, 0.36 * cw, 0.54 * cw, 0.72 * cw]
        x_exit = 0.88 * cw
        y_bot = max(0.5 * w + s, 0.22 * ch)
        y_top = ch - max(0.5 * w + s, 0.22 * ch)

        vspec = stackup.get_via(stackup.default_via)
        traces: List[TracePath] = []
        vias: List[ViaArray] = []

        # Entry on primary layer -> first vertical bridge
        traces.append(
            TracePath(
                points=((x_cols[0], 0.0), (x_cols[0], y_top)),
                width_um=w,
                layer=stackup.primary_layer,
                net_name="coil",
                bend_style=self.bend_style,
            )
        )
        for i in range(len(x_cols) - 1):
            pt_top = (x_cols[i], y_top)
            pt_next_bot = (x_cols[i + 1], y_bot)
            pt_next_top = (x_cols[i + 1], y_top)
            vias.append(max_via_array(pt_top, w, vspec, net_name="coil"))
            traces.append(
                TracePath(
                    points=(pt_top, pt_next_bot),
                    width_um=w,
                    layer=stackup.secondary_layer,
                    net_name="coil",
                    bend_style="manhattan",
                )
            )
            vias.append(max_via_array(pt_next_bot, w, vspec, net_name="coil"))
            traces.append(
                TracePath(
                    points=(pt_next_bot, pt_next_top),
                    width_um=w,
                    layer=stackup.primary_layer,
                    net_name="coil",
                    bend_style=self.bend_style,
                )
            )

        last_top = (x_cols[-1], y_top)
        vias.append(max_via_array(last_top, w, vspec, net_name="coil"))
        traces.append(
            TracePath(
                points=(last_top, (x_exit, y_top), (x_exit, 0.0)),
                width_um=w,
                layer=stackup.secondary_layer,
                net_name="coil",
                bend_style=self.bend_style,
            )
        )

        ports = [
            Port(name="P1", side="S", xy=(x_cols[0], 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_exit, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
        ]
        return PCellSpec(
            name=f"DualLayerSolenoid_{self.bend_style}",
            traces=traces,
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "dual_layer_solenoid", "flux_orientation": "horizontal_toroidal"},
        )


class Broadside2TurnTransformer(PCell):
    """2-port nested 2-loop broadside-coupled transformer (M2 primary over M1 secondary)."""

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
        cw, ch = stackup.default_cell_size_um

        pri_pts: List[Point2D] = [
            (0.0, 0.85 * ch),
            (0.85 * cw, 0.85 * ch),
            (0.85 * cw, 0.15 * ch),
            (0.20 * cw, 0.15 * ch),
            (0.20 * cw, 0.65 * ch),
            (0.65 * cw, 0.65 * ch),
            (0.65 * cw, 0.35 * ch),
            (0.0, 0.35 * ch),
        ]
        sec_pts: List[Point2D] = [(cw - x, y) for x, y in pri_pts]

        traces = [
            TracePath(points=tuple(pri_pts), width_um=w, layer=stackup.primary_layer, net_name="pri", bend_style=self.bend_style),
            TracePath(points=tuple(sec_pts), width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style=self.bend_style),
        ]
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, 0.85 * ch), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="W", xy=(0.0, 0.35 * ch), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="E", xy=(cw, 0.85 * ch), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="E", xy=(cw, 0.35 * ch), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
        ]
        return PCellSpec(
            name=f"Broadside2TurnTransformer_{self.bend_style}",
            traces=traces,
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "broadside_2turn_transformer", "coupling": "broadside"},
        )


class DiffStackedInductor(PCell):
    """3-terminal 2-layer symmetric differential stacked inductor with center tap."""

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

        x_ct = 0.5 * cw
        x_p1 = x_ct - pitch
        x_p2 = x_ct + pitch
        margin = max(2.0, s)
        left = 0.5 * w + margin
        right = cw - 0.5 * w - margin
        bottom = 0.5 * w + margin
        top = ch - 0.5 * w - margin

        l_in = left + pitch
        r_in = right - pitch
        b_in = bottom + pitch
        t_in = top - 2.0 * pitch

        via_l = (x_ct - 1.5 * pitch, top)
        via_r = (x_ct - 1.5 * pitch, t_in)
        vspec = stackup.get_via(stackup.default_via)

        traces = [
            TracePath(
                points=((x_p1, 0.0), (x_p1, bottom), (left, bottom), (left, top), via_l),
                width_um=w, layer=stackup.primary_layer, net_name="coil", bend_style=self.bend_style,
            ),
            TracePath(
                points=((x_p2, 0.0), (x_p2, bottom), (right, bottom), (right, top), (x_ct + 1.5 * pitch, top), via_r),
                width_um=w, layer=stackup.primary_layer, net_name="coil", bend_style="manhattan",
            ),
            TracePath(
                points=(
                    via_l, (x_ct + 1.5 * pitch, t_in), (r_in, t_in), (r_in, b_in),
                    (x_ct, b_in), (l_in, b_in), (l_in, t_in), via_r,
                ),
                width_um=w, layer=stackup.secondary_layer, net_name="coil", bend_style="manhattan",
            ),
            TracePath(
                points=((x_ct, b_in), (x_ct, 0.0)),
                width_um=w, layer=stackup.secondary_layer, net_name="coil", bend_style="manhattan",
            ),
        ]
        vias = [
            max_via_array(via_l, w, vspec, net_name="coil"),
            max_via_array(via_r, w, vspec, net_name="coil"),
        ]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="CT", side="S", xy=(x_ct, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="tap", net_name="coil"),
        ]
        return PCellSpec(
            name=f"DiffStackedInductor_{self.bend_style}",
            traces=traces,
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "diff_stacked_inductor", "symmetry": "differential_ct"},
        )


class InterdigitalCoupler(PCell):
    """2-port interleaved 4-finger edge/broadside coupler on M2 and M1."""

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
        cw, ch = stackup.default_cell_size_um

        pri_pts: List[Point2D] = [
            (0.0, 0.80 * ch),
            (0.62 * cw, 0.80 * ch),
            (0.62 * cw, 0.58 * ch),
            (0.22 * cw, 0.58 * ch),
            (0.22 * cw, 0.36 * ch),
            (0.62 * cw, 0.36 * ch),
            (0.62 * cw, 0.18 * ch),
            (0.0, 0.18 * ch),
        ]
        sec_pts: List[Point2D] = [(cw - x, y) for x, y in pri_pts]

        traces = [
            TracePath(points=tuple(pri_pts), width_um=w, layer=stackup.primary_layer, net_name="pri", bend_style=self.bend_style),
            TracePath(points=tuple(sec_pts), width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style=self.bend_style),
        ]
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, 0.80 * ch), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="W", xy=(0.0, 0.18 * ch), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="E", xy=(cw, 0.80 * ch), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="E", xy=(cw, 0.18 * ch), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
        ]
        return PCellSpec(
            name=f"InterdigitalCoupler_{self.bend_style}",
            traces=traces,
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "interdigital_coupler", "coupling": "interleaved_fingers"},
        )


class BroadsideGuanellaBalun(PCell):
    """2-port twisted broadside Guanella 1:1 transmission-line transformer."""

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

        y_top = ch - max(0.5 * w + s, 0.22 * ch)
        y_bot = max(0.5 * w + s, 0.22 * ch)

        x_pri_end = 0.80 * cw
        x_sec_end = 0.20 * cw
        traces = [
            TracePath(points=((0.0, y_top), (x_pri_end, y_top), (x_pri_end, y_bot), (0.0, y_bot)), width_um=w, layer=stackup.primary_layer, net_name="pri", bend_style=self.bend_style),
            TracePath(points=((cw, y_bot), (x_sec_end, y_bot), (x_sec_end, y_top), (cw, y_top)), width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style=self.bend_style),
        ]
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, y_top), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="W", xy=(0.0, y_bot), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="E", xy=(cw, y_bot), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="E", xy=(cw, y_top), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
        ]
        return PCellSpec(
            name=f"GuanellaBalun_1to1_{self.bend_style}",
            traces=traces,
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "guanella_balun", "coupling": "broadside_inverted"},
        )


class ParallelStackedInductor(PCell):
    """1-port 2-layer parallel-shunted spiral (M2 || M1 via max_via_arrays for low ESR)."""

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

        x_p1 = 0.5 * cw - 0.5 * pitch
        x_p2 = 0.5 * cw + 0.5 * pitch
        margin = max(2.0, s)
        left = 0.5 * w + margin
        right = cw - 0.5 * w - margin
        bottom = 0.5 * w + margin
        top = ch - 0.5 * w - margin

        loop_pts: List[Point2D] = [
            (x_p1, bottom), (left, bottom), (left, top),
            (right, top), (right, bottom), (x_p2, bottom),
        ]
        via_1 = (x_p1, bottom)
        via_2 = (x_p2, bottom)
        vspec = stackup.get_via(stackup.default_via)

        traces = [
            TracePath(points=((x_p1, 0.0), via_1), width_um=w, layer=stackup.primary_layer, net_name="coil", bend_style="manhattan"),
            TracePath(points=((x_p2, 0.0), via_2), width_um=w, layer=stackup.primary_layer, net_name="coil", bend_style="manhattan"),
            TracePath(points=tuple(loop_pts), width_um=w, layer=stackup.primary_layer, net_name="coil", bend_style=self.bend_style),
            TracePath(points=tuple(loop_pts), width_um=w, layer=stackup.secondary_layer, net_name="coil", bend_style=self.bend_style),
        ]
        vias = [
            max_via_array(via_1, w, vspec, net_name="coil"),
            max_via_array(via_2, w, vspec, net_name="coil"),
        ]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
        ]
        return PCellSpec(
            name=f"ParallelStackedInductor_{self.bend_style}",
            traces=traces,
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "parallel_stacked_inductor", "layers": "M2_parallel_M1"},
        )


class StepDownTransformer_2to1(PCell):
    """2-port 2:1 step-down transformer (2-loop M2 primary over 1-loop M1 secondary)."""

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
        cw, ch = stackup.default_cell_size_um

        pri_pts: List[Point2D] = [
            (0.0, 0.85 * ch),
            (0.85 * cw, 0.85 * ch),
            (0.85 * cw, 0.15 * ch),
            (0.20 * cw, 0.15 * ch),
            (0.20 * cw, 0.65 * ch),
            (0.65 * cw, 0.65 * ch),
            (0.65 * cw, 0.35 * ch),
            (0.0, 0.35 * ch),
        ]
        sec_pts: List[Point2D] = [
            (cw, 0.85 * ch),
            (0.20 * cw, 0.85 * ch),
            (0.20 * cw, 0.35 * ch),
            (cw, 0.35 * ch),
        ]

        traces = [
            TracePath(points=tuple(pri_pts), width_um=w, layer=stackup.primary_layer, net_name="pri", bend_style=self.bend_style),
            TracePath(points=tuple(sec_pts), width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style=self.bend_style),
        ]
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, 0.85 * ch), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="W", xy=(0.0, 0.35 * ch), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="E", xy=(cw, 0.85 * ch), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="E", xy=(cw, 0.35 * ch), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
        ]
        return PCellSpec(
            name=f"StepDownTransformer_2to1_{self.bend_style}",
            traces=traces,
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "step_down_transformer", "turns_ratio": "2:1"},
        )


class PatternedGroundShieldSpiral(PCell):
    """1-port spiral over an orthogonal slotted M1 Patterned Ground Shield (PGS)."""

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

        x_p1 = 0.5 * cw - 0.5 * pitch
        x_p2 = 0.5 * cw + 0.5 * pitch
        margin = max(2.0, s)
        left = 0.5 * w + margin
        right = cw - 0.5 * w - margin
        bottom = 0.5 * w + margin
        top = ch - 0.5 * w - margin

        coil_pts: List[Point2D] = [
            (x_p1, 0.0), (x_p1, bottom), (left, bottom), (left, top),
            (right, top), (right, bottom), (x_p2, bottom), (x_p2, 0.0),
        ]
        traces = [
            TracePath(points=tuple(coil_pts), width_um=w, layer=stackup.primary_layer, net_name="coil", bend_style=self.bend_style),
        ]
        y_spine = ch - 0.5 * w - margin
        y_fing_bot = 0.22 * ch
        x_fings = [0.25 * cw, 0.50 * cw, 0.75 * cw]
        traces.append(
            TracePath(points=((0.25 * cw, y_spine), (0.75 * cw, y_spine)), width_um=w, layer=stackup.secondary_layer, net_name="pgs", bend_style="manhattan")
        )
        traces.append(
            TracePath(points=((0.50 * cw, y_spine), (0.50 * cw, ch)), width_um=w, layer=stackup.secondary_layer, net_name="pgs", bend_style="manhattan")
        )
        for xf in x_fings:
            traces.append(
                TracePath(points=((xf, y_spine), (xf, y_fing_bot)), width_um=w, layer=stackup.secondary_layer, net_name="pgs", bend_style="manhattan")
            )

        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="SHIELD", side="N", xy=(0.50 * cw, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="tap", net_name="pgs"),
        ]
        return PCellSpec(
            name=f"PGS_Spiral_{self.bend_style}",
            traces=traces,
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "pgs_spiral", "shield": "orthogonal_slotted_m1"},
        )


class Hybrid90BranchCoupler(PCell):
    """2-port 90-degree branch-line quadrature coupler (M2 series arms + M1 shunt arms)."""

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

        y_top = ch - max(0.5 * w + s, 0.22 * ch)
        y_bot = max(0.5 * w + s, 0.22 * ch)
        x_b1 = 0.28 * cw
        x_b2 = 0.72 * cw

        # Top and bottom M2 series through-arms connecting West (P1_P/P1_N) to East (P2_P/P2_N)
        top_arm = TracePath(
            points=((0.0, y_top), (cw, y_top)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="hybrid90",
            bend_style="manhattan",
        )
        bot_arm = TracePath(
            points=((0.0, y_bot), (cw, y_bot)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="hybrid90",
            bend_style="manhattan",
        )
        # Left and right M1 shunt branch-lines connecting top_arm and bot_arm via max_via_arrays
        shunt_l = TracePath(
            points=((x_b1, y_top), (x_b1, y_bot)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="hybrid90",
            bend_style="manhattan",
        )
        shunt_r = TracePath(
            points=((x_b2, y_top), (x_b2, y_bot)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="hybrid90",
            bend_style="manhattan",
        )
        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array((x_b1, y_top), w, vspec, net_name="hybrid90"),
            max_via_array((x_b1, y_bot), w, vspec, net_name="hybrid90"),
            max_via_array((x_b2, y_top), w, vspec, net_name="hybrid90"),
            max_via_array((x_b2, y_bot), w, vspec, net_name="hybrid90"),
        ]
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, y_top), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="hybrid90"),
            Port(name="P1_N", side="W", xy=(0.0, y_bot), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="hybrid90"),
            Port(name="P2_P", side="E", xy=(cw, y_top), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="hybrid90"),
            Port(name="P2_N", side="E", xy=(cw, y_bot), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="hybrid90"),
        ]
        return PCellSpec(
            name=f"BranchLine90Coupler_{self.bend_style}",
            traces=[top_arm, bot_arm, shunt_l, shunt_r],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "branch_line_90_coupler", "coupling": "2layer_quadrature_ring"},
        )


class QuadrupoleFigure8Inductor(PCell):
    """2x2 checkerboard 4-lobe quadrupole inductor for octupole far-field EMI cancellation.

    Adjacent lobes are counter-wound (BL CW, TR CW, BR CCW, TL CCW) so both
    far-field magnetic dipole and first-order quadrupole moments cancel. Both
    differential ports (P1, P2) terminate on ``primary_layer``.
    """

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

        margin = max(2.0, s)
        left = 0.5 * w + margin
        right = cw - 0.5 * w - margin
        y_pad = 0.5 * w + margin
        bottom = y_pad + 1.05 * pitch
        top = ch - 0.5 * w - margin
        cx = 0.5 * cw
        cy = 0.5 * ch
        x_l_in = cx - 0.7 * pitch
        x_r_in = cx + 0.7 * pitch
        y_b_in = cy - 0.65 * pitch
        y_t_in = cy + 0.65 * pitch

        # True 4-lobe checkerboard on M2:
        # Left column Figure-8: BL (CW +) -> M2 X-bridge -> TL (CCW -)
        p_tl_via = (left, y_t_in)
        left_m2 = TracePath(
            points=(
                (x_l_in, 0.0),
                (x_l_in, bottom),
                (left, bottom),
                (left, y_b_in),
                (x_l_in, y_t_in),
                (x_l_in, top),
                (left, top),
                p_tl_via,
            ),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )
        # M1 underpass: TL exit -> cross under Left X-bridge -> hop across center -> BR entry
        p_br_via = (x_r_in, y_b_in)
        mid_m1 = TracePath(
            points=(
                p_tl_via,
                (x_l_in, y_b_in),
                p_br_via,
            ),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )
        # Right column Figure-8: BR (CCW -) -> M2 X-bridge -> TR (CW +)
        p_tr_via = (right, y_t_in)
        right_m2 = TracePath(
            points=(
                p_br_via,
                (x_r_in, bottom),
                (right, bottom),
                (right, y_b_in),
                (x_r_in, y_t_in),
                (x_r_in, top),
                (right, top),
                p_tr_via,
            ),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )
        # M1 return: TR exit -> down right edge -> via pad -> P2 on M2
        p_via_p2 = (x_r_in, y_pad)
        exit_m1 = TracePath(
            points=(
                p_tr_via,
                (right, y_pad),
                p_via_p2,
            ),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style="manhattan",
        )
        p2_m2 = TracePath(
            points=(p_via_p2, (x_r_in, 0.0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style="manhattan",
        )

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array(p_tl_via, w, vspec, net_name="coil"),
            max_via_array(p_br_via, w, vspec, net_name="coil"),
            max_via_array(p_tr_via, w, vspec, net_name="coil"),
            max_via_array(p_via_p2, w, vspec, net_name="coil"),
        ]
        ports = [
            Port(name="P1", side="S", xy=(x_l_in, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_r_in, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
        ]
        return PCellSpec(
            name=f"QuadrupoleDiffInductor_{self.bend_style}",
            traces=[left_m2, mid_m1, right_m2, exit_m1, p2_m2],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "quadrupole_figure8_inductor", "emi_cancellation": "4-lobe_octupole"},
        )


class StackedStepUpTransformer(PCell):
    """2-port 1:2 broadside + interleaved stacked step-up transformer.

    Primary is a 1-turn outer loop on ``primary_layer`` (South ports). Secondary
    combines a broadside-stacked outer turn on ``secondary_layer`` in series with
    an interleaved inner turn on ``primary_layer`` (North ports on ``secondary_layer``).
    """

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

        margin = max(2.0, s)
        p_l = 0.5 * w + margin
        p_r = cw - 0.5 * w - margin
        p_b = 0.5 * w + margin
        p_t = ch - 0.5 * w - margin
        s_l = p_l + 1.4 * pitch
        s_r = p_r - 1.4 * pitch
        s_b = p_b + 1.4 * pitch
        s_t = p_t - 1.5 * pitch

        cx = 0.5 * cw
        px1 = cx - 0.75 * pitch
        px2 = cx + 0.75 * pitch
        sx1 = cx - 1.5 * pitch
        sx2 = cx
        sx3 = cx + 1.5 * pitch

        pri_m2 = TracePath(
            points=((px1, 0.0), (px1, p_b), (p_l, p_b), (p_l, p_t), (p_r, p_t), (p_r, p_b), (px2, p_b), (px2, 0.0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style=self.bend_style,
        )
        sec_outer_m1 = TracePath(
            points=((sx1, ch), (sx1, p_t), (p_l, p_t), (p_l, p_b), (p_r, p_b), (p_r, p_t), (sx2, p_t), (sx2, s_t)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
            bend_style=self.bend_style,
        )
        sec_inner_m2 = TracePath(
            points=((sx2, s_t), (s_l, s_t), (s_l, s_b), (s_r, s_b), (s_r, s_t), (sx3, s_t)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="sec",
            bend_style=self.bend_style,
        )
        sec_exit_m1 = TracePath(
            points=((sx3, s_t), (sx3, ch)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
            bend_style="manhattan",
        )

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array((sx2, s_t), w, vspec, net_name="sec"),
            max_via_array((sx3, s_t), w, vspec, net_name="sec"),
        ]
        ports = [
            Port(name="P1_P", side="S", xy=(px1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="S", xy=(px2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="N", xy=(sx1, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="N", xy=(sx3, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="signal", net_name="sec"),
        ]
        return PCellSpec(
            name=f"StackedStepUpTransformer_{self.bend_style}",
            traces=[pri_m2, sec_outer_m1, sec_inner_m2, sec_exit_m1],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "2-port_stacked_1to2_transformer", "turns_ratio": "1:2"},
        )


class StackedDiffSymInductor(PCell):
    """2-layer series-aiding symmetric differential inductor with center tap.

    Left and right halves are exact mirror images across x = cx: P1 and P2
    enter on ``primary_layer`` (M2), cross at the top X-bridge onto
    ``secondary_layer`` (M1) stacked directly underneath in the same magnetic
    flux sense (series-aiding, ~3x inductance density), and meet at a
    symmetric South ``M1`` center tap ``CT``.
    """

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

        margin = max(2.0, s)
        x_left = 0.5 * w + margin
        x_right = cw - 0.5 * w - margin
        y_bot = 0.5 * w + margin
        y_top = ch - 0.5 * w - margin
        cx = 0.5 * cw

        x_p1 = cx - 1.4 * pitch
        x_p2 = cx + 1.4 * pitch
        dx_cross = 1.1 * pitch
        y_cross = y_top - 1.5 * pitch
        y_in_b = y_bot + 1.5 * pitch

        # M2: P1 -> left outer -> top -> M2 diagonal bridge -> via to M1 on right
        p_via_r = (cx + dx_cross, y_cross)
        m2_left = TracePath(
            points=(
                (x_p1, 0.0),
                (x_p1, y_bot),
                (x_left, y_bot),
                (x_left, y_top),
                (cx - dx_cross, y_top),
                p_via_r,
            ),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )
        # M2: P2 -> right outer -> top -> via to M1 at (cx + dx_cross, y_top)
        p_via_l = (cx + dx_cross, y_top)
        m2_right = TracePath(
            points=(
                (x_p2, 0.0),
                (x_p2, y_bot),
                (x_right, y_bot),
                (x_right, y_top),
                p_via_l,
            ),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )

        # M1: Right stacked loop (CW) -> (cx, y_in_b)
        m1_right = TracePath(
            points=(
                p_via_r,
                (x_right - 1.4 * pitch, y_cross),
                (x_right - 1.4 * pitch, y_in_b),
                (cx, y_in_b),
            ),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )
        # M1: Left stacked loop (CCW from top -> CW when traversed CT -> P2) -> (cx, y_in_b)
        m1_left = TracePath(
            points=(
                p_via_l,
                (x_left + 1.4 * pitch, y_top),
                (x_left + 1.4 * pitch, y_in_b),
                (cx, y_in_b),
            ),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array(p_via_r, w, vspec, net_name="coil"),
            max_via_array(p_via_l, w, vspec, net_name="coil"),
        ]
        traces = [m2_left, m2_right, m1_right, m1_left]
        ports: List[Port] = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
        ]
        if self.center_tap:
            traces.append(
                TracePath(
                    points=((cx, y_in_b), (cx, 0.0)),
                    width_um=w,
                    layer=stackup.secondary_layer,
                    net_name="coil",
                    bend_style="manhattan",
                )
            )
            ports.append(
                Port(name="CT", side="S", xy=(cx, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="tap", net_name="coil")
            )

        return PCellSpec(
            name=f"StackedDiffSymInductor_{self.bend_style}",
            traces=traces,
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "stacked_differential_symmetric", "coupling": "series_aiding_2layer"},
        )


class BroadsideCenterTappedTransformer(PCell):
    """2-port broadside-coupled differential transformer with symmetric center tap.

    Primary (M2, South ports P1_P/P1_N) is stacked directly over Secondary
    (M1, North ports P2_P/P2_N) with a symmetric M1 center tap (CT) at South
    for common-mode biasing and high broadside magnetic coupling.
    """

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

        margin = max(2.0, s)
        l = 0.5 * w + margin
        r = cw - 0.5 * w - margin
        b = 0.5 * w + margin
        t = ch - 0.5 * w - margin
        cx = 0.5 * cw
        x1 = cx - 1.2 * pitch
        x2 = cx + 1.2 * pitch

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
        ct_tap = TracePath(
            points=((cx, b), (cx, 0.0)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
            bend_style="manhattan",
        )

        ports = [
            Port(name="P1_P", side="S", xy=(x1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="S", xy=(x2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="N", xy=(x1, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="N", xy=(x2, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="signal", net_name="sec"),
            Port(name="CT", side="S", xy=(cx, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="tap", net_name="sec"),
        ]
        return PCellSpec(
            name=f"BroadsideDiffTransformer_CT_{self.bend_style}",
            traces=[pri, sec, ct_tap],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "2-port_broadside_ct_transformer", "symmetry": "differential_ct"},
        )


class PlanarTopMetalTransformer(PCell):
    """2-port interleaved transformer with all 4 signal ports on primary_layer.

    Primary (outer loop) and Secondary (inner loop) both reside on
    ``primary_layer`` (M2 / TopMetal2 / F_Cu), while Secondary uses short
    localized ``secondary_layer`` underpasses via ``max_via_array`` to cross
    Primary's top trace and return to ``primary_layer`` at North ports.
    """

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

        margin = max(2.0, s)
        y_pad_n = ch - 0.5 * w - margin
        p_l = 0.5 * w + margin
        p_r = cw - 0.5 * w - margin
        p_b = 0.5 * w + margin
        p_t = y_pad_n - 1.2 * pitch
        s_l = p_l + pitch
        s_r = p_r - pitch
        s_b = p_b + pitch
        s_t = p_t - 1.2 * pitch

        cx = 0.5 * cw
        px1 = cx - 0.65 * pitch
        px2 = cx + 0.65 * pitch
        sx1 = cx - 0.65 * pitch
        sx2 = cx + 0.65 * pitch

        pri_m2 = TracePath(
            points=((px1, 0.0), (px1, p_b), (p_l, p_b), (p_l, p_t), (p_r, p_t), (p_r, p_b), (px2, p_b), (px2, 0.0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style=self.bend_style,
        )
        sec_m2 = TracePath(
            points=((sx1, s_t), (s_l, s_t), (s_l, s_b), (s_r, s_b), (s_r, s_t), (sx2, s_t)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="sec",
            bend_style=self.bend_style,
        )
        sec_br_1 = TracePath(
            points=((sx1, s_t), (sx1, y_pad_n)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
            bend_style="manhattan",
        )
        sec_br_2 = TracePath(
            points=((sx2, s_t), (sx2, y_pad_n)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
            bend_style="manhattan",
        )
        sec_port_1 = TracePath(
            points=((sx1, y_pad_n), (sx1, ch)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="sec",
            bend_style="manhattan",
        )
        sec_port_2 = TracePath(
            points=((sx2, y_pad_n), (sx2, ch)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="sec",
            bend_style="manhattan",
        )

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array((sx1, s_t), w, vspec, net_name="sec"),
            max_via_array((sx2, s_t), w, vspec, net_name="sec"),
            max_via_array((sx1, y_pad_n), w, vspec, net_name="sec"),
            max_via_array((sx2, y_pad_n), w, vspec, net_name="sec"),
        ]
        ports = [
            Port(name="P1_P", side="S", xy=(px1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="S", xy=(px2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="N", xy=(sx1, ch), layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="N", xy=(sx2, ch), layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="signal", net_name="sec"),
        ]
        return PCellSpec(
            name=f"TopMetalTransformer_{self.bend_style}",
            traces=[pri_m2, sec_m2, sec_br_1, sec_br_2, sec_port_1, sec_port_2],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "2-port_top_metal_interleaved_transformer", "port_layer": "primary_only"},
        )


class ParallelFigure8Inductor(PCell):
    """Parallel-connected 2-lobe counter-wound Figure-8 inductor for ultra-low ESR.

    Current from P1 splits into two parallel counter-wound branches (Left CW,
    Right CCW) on ``primary_layer`` that recombine at the North M2->M1 via and
    return via a localized M1 underpass to P2 on ``primary_layer``, achieving
    far-field magnetic dipole cancellation with ~4x lower DC resistance.
    """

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

        margin = max(2.0, s)
        left = 0.5 * w + margin
        right = cw - 0.5 * w - margin
        y_pad = 0.5 * w + margin
        bottom = y_pad + 1.2 * pitch
        top = ch - 0.5 * w - margin
        cx = 0.5 * cw
        x_p1 = cx - 0.65 * pitch
        x_p2 = cx + 0.65 * pitch

        p_split = (cx, bottom)
        p_join = (cx, top)
        p_via_p2 = (x_p2, y_pad)

        p1_feed = TracePath(
            points=((x_p1, 0.0), (x_p1, y_pad), (cx, y_pad), p_split),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )
        left_branch = TracePath(
            points=(p_split, (left, bottom), (left, top), p_join),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )
        right_branch = TracePath(
            points=(p_split, (right, bottom), (right, top), p_join),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )
        ret_m1 = TracePath(
            points=(p_join, (cx, y_pad), p_via_p2),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )
        p2_m2 = TracePath(
            points=(p_via_p2, (x_p2, 0.0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style="manhattan",
        )

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array(p_join, w, vspec, net_name="coil"),
            max_via_array(p_via_p2, w, vspec, net_name="coil"),
        ]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
        ]
        return PCellSpec(
            name=f"ParallelFigure8_{self.bend_style}",
            traces=[p1_feed, left_branch, right_branch, ret_m1, p2_m2],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "parallel_figure8_inductor", "emi_cancellation": "anti-phase_parallel"},
        )


class BroadsideMeanderTransformer(PCell):
    """2-port broadside-coupled serpentine meander transformer (M2 over M1).

    Primary (M2, South ports P1_P/P1_N) and Secondary (M1, North ports
    P2_P/P2_N) follow identical 4-column S-meander paths stacked directly
    broadside for high distributed coupling and zero-via construction.
    """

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

        margin = max(2.0, s)
        x0 = 0.5 * w + margin
        x3 = cw - 0.5 * w - margin
        x1 = x0 + (x3 - x0) / 3.0
        x2 = x0 + 2.0 * (x3 - x0) / 3.0
        b = 0.5 * w + margin
        t = ch - 0.5 * w - margin

        pri_m2 = TracePath(
            points=((x0, 0.0), (x0, t), (x1, t), (x1, b), (x2, b), (x2, t), (x3, t), (x3, 0.0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style=self.bend_style,
        )
        sec_m1 = TracePath(
            points=((x0, ch), (x0, t), (x1, t), (x1, b), (x2, b), (x2, t), (x3, t), (x3, ch)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
            bend_style=self.bend_style,
        )
        ports = [
            Port(name="P1_P", side="S", xy=(x0, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="S", xy=(x3, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="N", xy=(x0, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="N", xy=(x3, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="signal", net_name="sec"),
        ]
        return PCellSpec(
            name=f"BroadsideMeanderXfmr_{self.bend_style}",
            traces=[pri_m2, sec_m1],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "2-port_broadside_meander_transformer", "coupling": "broadside_serpentine"},
        )


class LangeInterleavedCoupler(PCell):
    """2-port 4-finger interleaved broadside Lange-style directional coupler.

    Primary (M2, West ports P1_P/P1_N) forms an interdigitated U-pair on fingers
    y0 and y2, interleaved with Secondary (M1, East ports P2_P/P2_N) on fingers
    y1 and y3 for tight lateral + diagonal broadside coupling with zero vias.
    """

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

        margin = max(2.0, s)
        x_l = 0.5 * w + margin + 1.2 * pitch
        x_r = cw - 0.5 * w - margin - 1.2 * pitch
        cy = 0.5 * ch
        y0 = cy - 1.8 * pitch
        y1 = cy - 0.6 * pitch
        y2 = cy + 0.6 * pitch
        y3 = cy + 1.8 * pitch

        pri_m2 = TracePath(
            points=((0.0, y0), (x_r, y0), (x_r, y2), (0.0, y2)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style=self.bend_style,
        )
        sec_m1 = TracePath(
            points=((cw, y1), (x_l, y1), (x_l, y3), (cw, y3)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
            bend_style=self.bend_style,
        )
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, y0), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="W", xy=(0.0, y2), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="E", xy=(cw, y1), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="E", xy=(cw, y3), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
        ]
        return PCellSpec(
            name=f"LangeCoupler_4F_{self.bend_style}",
            traces=[pri_m2, sec_m1],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "2-port_lange_interleaved_coupler", "fingers": 4},
        )


class HybridSeriesParallelInductor(PCell):
    """2-layer hybrid spiral: parallel-shunted outer turn (low ESR) + series-aiding inner turn (high L)."""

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

        margin = max(2.0, s)
        x_l0 = margin + 0.5 * w
        x_r0 = cw - margin - 0.5 * w
        y_b0 = margin + 0.5 * w
        y_t0 = ch - margin - 0.5 * w

        x_l1 = x_l0 + pitch
        x_r1 = x_r0 - pitch
        y_b1 = y_b0 + pitch
        y_t1 = y_t0 - pitch

        cx = 0.5 * cw
        x_p1 = cx - 0.8 * pitch
        x_p2 = cx + 0.8 * pitch

        # Place vias on straight segments (away from 45-degree chamfered corners)
        y_shunt_bot = y_b0 + pitch
        y_shunt_mid = 0.5 * (y_b0 + y_t0)
        x_shunt_top = 0.5 * (x_l0 + x_r0)
        y_shunt_east = 0.5 * (y_t0 + y_b1)
        y_shunt_east_end = y_b1 + 1.5 * pitch
        y_inner_via = y_b1 + pitch

        coil_m2 = TracePath(
            points=(
                (x_p1, 0.0), (x_p1, y_b0), (x_l0, y_b0), (x_l0, y_t0), (x_r0, y_t0), (x_r0, y_b1),
                (x_r1, y_b1), (x_r1, y_t1), (x_l1, y_t1), (x_l1, y_inner_via),
            ),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )
        outer_m1_shunt = TracePath(
            points=((x_l0, y_shunt_bot), (x_l0, y_t0), (x_r0, y_t0), (x_r0, y_shunt_east_end)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )
        inner_m1 = TracePath(
            points=((x_l1, y_inner_via), (x_l1, y_t1), (x_r1, y_t1), (x_r1, y_b1), (x_p2, y_b1), (x_p2, 0.0)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array(center=(x_l0, y_shunt_bot), trace_width_um=w, via_spec=vspec, net_name="coil"),
            max_via_array(center=(x_l0, y_shunt_mid), trace_width_um=w, via_spec=vspec, net_name="coil"),
            max_via_array(center=(x_shunt_top, y_t0), trace_width_um=w, via_spec=vspec, net_name="coil"),
            max_via_array(center=(x_r0, y_shunt_east), trace_width_um=w, via_spec=vspec, net_name="coil"),
            max_via_array(center=(x_r0, y_shunt_east_end), trace_width_um=w, via_spec=vspec, net_name="coil"),
            max_via_array(center=(x_l1, y_inner_via), trace_width_um=w, via_spec=vspec, net_name="coil"),
        ]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
        ]
        return PCellSpec(
            name=f"HybridSeriesParallel_2L_{self.bend_style}",
            traces=[coil_m2, outer_m1_shunt, inner_m1],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "hybrid_series_parallel", "design_rationale": "Shunts M2||M1 on outer turn for low ESR and stacks M2+M1 in series on inner turn for higher L"},
        )


class InterleavedDiffTransformer_CT(PCell):
    """2-port coplanar interleaved differential transformer on M2 with symmetric South M1 center tap."""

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

        margin = max(2.0, s)
        x_l0 = margin + 0.5 * w
        x_r0 = cw - margin - 0.5 * w
        y_b0 = margin + 0.5 * w
        y_t0 = ch - margin - 0.5 * w

        x_l1 = x_l0 + pitch
        x_r1 = x_r0 - pitch
        y_b1 = y_b0 + pitch
        y_t1 = y_t0 - pitch

        cx = 0.5 * cw
        cy = 0.5 * ch
        y_p1 = cy + 1.1 * pitch
        y_p2 = cy - 1.1 * pitch

        pri = TracePath(
            points=((0.0, y_p1), (x_l0, y_p1), (x_l0, y_t0), (x_r0, y_t0), (x_r0, y_b0), (x_l0, y_b0), (x_l0, y_p2), (0.0, y_p2)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style=self.bend_style,
        )
        sec_core = TracePath(
            points=((x_r1, y_p1 - 0.5 * w), (x_r1, y_t1), (x_l1, y_t1), (x_l1, y_b1), (x_r1, y_b1), (x_r1, y_p2 + 0.5 * w)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="sec",
            bend_style=self.bend_style,
        )
        sec_exit_p = TracePath(points=((x_r1, y_p1), (cw, y_p1)), width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style="manhattan")
        sec_exit_n = TracePath(points=((x_r1, y_p2), (cw, y_p2)), width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style="manhattan")
        ct_tap = TracePath(points=((x_l1, cy), (cx, cy), (cx, 0.0)), width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style="manhattan")

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array(center=(x_r1, y_p1), trace_width_um=w, via_spec=vspec, net_name="sec"),
            max_via_array(center=(x_r1, y_p2), trace_width_um=w, via_spec=vspec, net_name="sec"),
            max_via_array(center=(x_l1, cy), trace_width_um=w, via_spec=vspec, net_name="sec"),
        ]
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, y_p1), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="W", xy=(0.0, y_p2), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="E", xy=(cw, y_p1), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="E", xy=(cw, y_p2), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="CT", side="S", xy=(cx, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="tap", net_name="sec"),
        ]
        return PCellSpec(
            name=f"InterleavedDiffTransformer_CT_{self.bend_style}",
            traces=[pri, sec_core, sec_exit_p, sec_exit_n, ct_tap],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "interleaved_diff_ct_transformer", "coupling": "planar_edge_coupled", "symmetry": "differential_ct"},
        )


class DualLayerFigure8Inductor(PCell):
    """2-layer series-aiding Figure-8 differential inductor for ~3x L density and EMI cancellation."""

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

        margin = max(2.0, s)
        x_l = margin + 0.5 * w
        x_r = cw - margin - 0.5 * w
        y_b = margin + 0.5 * w
        y_t = ch - margin - 0.5 * w
        cx = 0.5 * cw
        cy = 0.5 * ch

        x_cl = cx - 0.65 * pitch
        x_cr = cx + 0.65 * pitch
        y_hi = cy + 0.65 * pitch
        y_lo = cy - 0.65 * pitch

        # M2: P1 (S) -> Left lobe (CW) -> cross -> Right lobe (CCW) -> via at (x_r - 1.1*pitch, y_t - 1.1*pitch)
        x_via = x_r - 1.1 * pitch
        y_via = y_t - 1.1 * pitch
        y_in_b = y_b + 1.1 * pitch
        m2_path = TracePath(
            points=(
                (x_cl, 0.0), (x_cl, y_b), (x_l, y_b), (x_l, y_t), (x_cl, y_t), (x_cl, y_hi),
                (x_cr, y_lo), (x_cr, y_b), (x_r, y_b), (x_r, y_t), (x_via, y_t), (x_via, y_via),
            ),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style="manhattan",
        )
        # M1: Right lobe (CW inset) -> cross -> Left lobe (CCW) -> P2 (S)
        m1_path = TracePath(
            points=(
                (x_via, y_via), (x_via, y_in_b), (x_cr, y_in_b),
                (x_cr, y_lo), (x_cl, y_hi), (x_cl, y_t), (x_l, y_t), (x_l, y_b), (x_cl, y_b), (x_cr, y_b), (x_cr, 0.0),
            ),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style="manhattan",
        )

        vspec = stackup.get_via(stackup.default_via)
        vias = [max_via_array(center=(x_via, y_via), trace_width_um=w, via_spec=vspec, net_name="coil")]
        ports = [
            Port(name="P1", side="S", xy=(x_cl, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_cr, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
        ]
        return PCellSpec(
            name=f"Figure8_2L_Stacked_{self.bend_style}",
            traces=[m2_path, m1_path],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "2layer_stacked_figure8", "emi_cancellation": "counter_wound_stacked"},
        )


class PlanarEdgeCoupler_90(PCell):
    """2-port coplanar edge-coupled backward-wave directional coupler on M2 with M1 exit straps."""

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

        margin = max(2.0, s)
        x_l = margin + 0.5 * w
        x_r = cw - margin - 0.5 * w
        y_b = margin + 0.5 * w
        y_t = ch - margin - 0.5 * w

        cx = 0.5 * cw
        cy = 0.5 * ch
        x_c1 = cx - 0.5 * pitch
        x_c2 = cx + 0.5 * pitch
        y_p1 = cy + 1.1 * pitch
        y_p2 = cy - 1.1 * pitch

        pri = TracePath(
            points=((0.0, y_p1), (x_l, y_p1), (x_l, y_t), (x_c1, y_t), (x_c1, y_b), (x_l, y_b), (x_l, y_p2), (0.0, y_p2)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style=self.bend_style,
        )
        sec = TracePath(
            points=((cw, y_p1), (x_r, y_p1), (x_r, y_t), (x_c2, y_t), (x_c2, y_b), (x_r, y_b), (x_r, y_p2), (cw, y_p2)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="sec",
            bend_style=self.bend_style,
        )
        # M1 parallel coupling strap under center gap (vias on straight vertical segments, away from chamfered corners)
        y_via_top = y_t - 1.5 * w
        y_via_bot = y_b + 1.5 * w
        strap_top = TracePath(points=((x_c1, y_via_top), (x_c1, y_p1)), width_um=w, layer=stackup.secondary_layer, net_name="pri", bend_style="manhattan")
        strap_bot = TracePath(points=((x_c2, y_via_bot), (x_c2, y_p2)), width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style="manhattan")

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array(center=(x_c1, y_via_top), trace_width_um=w, via_spec=vspec, net_name="pri"),
            max_via_array(center=(x_c2, y_via_bot), trace_width_um=w, via_spec=vspec, net_name="sec"),
        ]
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, y_p1), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="W", xy=(0.0, y_p2), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="E", xy=(cw, y_p1), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="E", xy=(cw, y_p2), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
        ]
        return PCellSpec(
            name=f"PlanarEdgeCoupler_90_{self.bend_style}",
            traces=[pri, sec, strap_top, strap_bot],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "planar_edge_coupler_90", "coupling": "coplanar_edge"},
        )


class OctagonalTaperedSpiral(PCell):
    """2-turn width-tapered spiral (wide outer turn for low Rdc, narrow inner turn for low eddy loss)."""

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
        pri_min_w = stackup.get_layer(stackup.primary_layer).min_width_um
        w_out = round(1.25 * w, 2)
        w_in = max(pri_min_w, round(0.85 * w, 2))
        pitch_oi = 0.5 * w_out + max(s, 0.8 * w_out) + 0.5 * w_in
        pitch_in = w_in + s

        margin = max(2.0, s)
        l_0 = 0.5 * w_out + margin
        r_0 = cw - 0.5 * w_out - margin
        b_0 = 0.5 * w_out + margin
        t_0 = ch - 0.5 * w_out - margin

        l_1 = l_0 + pitch_oi
        r_1 = r_0 - pitch_oi
        b_1 = b_0 + pitch_oi
        t_1 = t_0 - pitch_oi
        b_2 = b_1 + 1.15 * pitch_in

        cx = 0.5 * cw
        x_p1 = cx - 0.65 * (w_out + s)
        x_p2 = cx + 0.65 * (w_out + s)

        # Transition width on the straight horizontal segment past the chamfered corner
        x_step = 0.5 * (r_0 + r_1)
        outer_turn = TracePath(
            points=((x_p1, 0.0), (x_p1, b_0), (l_0, b_0), (l_0, t_0), (r_0, t_0), (r_0, b_1), (x_step, b_1)),
            width_um=w_out,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )
        inner_turn = TracePath(
            points=((x_step, b_1), (r_1, b_1), (r_1, t_1), (l_1, t_1), (l_1, b_2), (x_p2, b_2)),
            width_um=w_in,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )
        inner_pt = (x_p2, b_2)
        exit_m1 = TracePath(
            points=(inner_pt, (x_p2, 0.0)),
            width_um=w_in,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style="manhattan",
        )
        vspec = stackup.get_via(stackup.default_via)
        vias = [max_via_array(inner_pt, w_in, vspec, net_name="coil")]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w_out, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.secondary_layer, width_um=w_in, angle_deg=270.0, role="signal", net_name="coil"),
        ]
        return PCellSpec(
            name=f"OctagonalTaperedSpiral_{self.bend_style}",
            traces=[outer_turn, inner_turn, exit_m1],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "1-port_tapered_spiral", "w_out_um": w_out, "w_in_um": w_in},
        )


class RatRace180Hybrid(PCell):
    """4-port planar 180-degree rat-race ring hybrid with meandered 3-lambda/4 delay arm."""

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

        margin = max(2.0, s)
        left = 0.5 * w + margin
        right = cw - 0.5 * w - margin
        bottom = 0.5 * w + margin
        top = ch - 0.5 * w - margin
        cx, cy = 0.5 * cw, 0.5 * ch
        # Inward meander on SE quadrant adds extra electrical length for the 3-lambda/4 arm
        in_step = w + 1.8 * s
        x_m1 = cx + in_step
        x_m2 = right - in_step
        y_m = bottom + in_step

        ring_pts = (
            (cx, top),
            (left, top),
            (left, bottom),
            (cx, bottom),
            (x_m1, bottom),
            (x_m1, y_m),
            (x_m2, y_m),
            (x_m2, bottom),
            (right, bottom),
            (right, top),
            (cx, top),
        )
        ring = TracePath(
            points=ring_pts,
            width_um=w,
            layer=stackup.primary_layer,
            net_name="ring",
            bend_style="manhattan",
        )
        stubs = [
            TracePath(points=((cx, top), (cx, ch)), width_um=w, layer=stackup.primary_layer, net_name="ring", bend_style="manhattan"),
            TracePath(points=((right, cy), (cw, cy)), width_um=w, layer=stackup.primary_layer, net_name="ring", bend_style="manhattan"),
            TracePath(points=((cx, bottom), (cx, 0.0)), width_um=w, layer=stackup.primary_layer, net_name="ring", bend_style="manhattan"),
            TracePath(points=((left, cy), (0.0, cy)), width_um=w, layer=stackup.primary_layer, net_name="ring", bend_style="manhattan"),
        ]
        ports = [
            Port(name="P_SUM", side="N", xy=(cx, ch), layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="signal", net_name="ring"),
            Port(name="P_OUT1", side="E", xy=(cw, cy), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="ring"),
            Port(name="P_DIFF", side="S", xy=(cx, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="ring"),
            Port(name="P_OUT2", side="W", xy=(0.0, cy), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="ring"),
        ]
        return PCellSpec(
            name=f"RatRace180Hybrid_{self.bend_style}",
            traces=[ring, *stubs],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "4-port_rat_race_180_hybrid"},
        )


class DualBandNestedInductor(PCell):
    """2-turn nested dual-band inductor with mid-turn North tap (TAP_MID) for switched L_low / L_high."""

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

        margin = max(2.0, s)
        l_0 = 0.5 * w + margin
        r_0 = cw - 0.5 * w - margin
        b_0 = 0.5 * w + margin
        t_0 = ch - 0.5 * w - margin
        l_1 = l_0 + pitch
        r_1 = r_0 - pitch
        b_1 = b_0 + pitch
        t_1 = t_0 - pitch
        b_2 = b_1 + 1.2 * pitch

        cx = 0.5 * cw
        x_p1 = cx - pitch
        x_p2 = cx + pitch
        tap_pt = (cx, b_1)
        end_pt = (x_p2, b_2)

        coil = TracePath(
            points=(
                (x_p1, 0.0), (x_p1, b_0), (l_0, b_0), (l_0, t_0), (r_0, t_0), (r_0, b_1),
                tap_pt,
                (l_1, b_1), (l_1, t_1), (r_1, t_1), (r_1, b_2), end_pt,
            ),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style="manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style,
        )
        tap_m1 = TracePath(points=(tap_pt, (cx, ch)), width_um=w, layer=stackup.secondary_layer, net_name="coil", bend_style="manhattan")
        exit_m1 = TracePath(points=(end_pt, (x_p2, 0.0)), width_um=w, layer=stackup.secondary_layer, net_name="coil", bend_style="manhattan")

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array(tap_pt, w, vspec, net_name="coil"),
            max_via_array(end_pt, w, vspec, net_name="coil"),
        ]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="TAP_MID", side="N", xy=(cx, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="tap", net_name="coil"),
        ]
        return PCellSpec(
            name=f"DualBandNestedInductor_{self.bend_style}",
            traces=[coil, tap_m1, exit_m1],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "dual_band_nested_inductor", "tapped": True},
        )


class DiffSym2T_CT(PCell):
    """2-turn symmetric differential inductor with a primary-layer South center tap (CT)."""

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

        margin = max(2.0, s)
        l_0 = 0.5 * w + margin
        r_0 = cw - 0.5 * w - margin
        b_0 = 0.5 * w + margin
        t_0 = ch - 0.5 * w - margin

        l_1 = l_0 + pitch
        r_1 = r_0 - pitch
        b_1 = b_0 + pitch
        t_1 = t_0 - 2.0 * pitch

        cx = 0.5 * cw
        x_p1 = cx - 1.5 * pitch
        x_p2 = cx + 1.5 * pitch
        dx = 0.75 * pitch

        p1_outer = TracePath(
            points=((x_p1, 0.0), (x_p1, b_0), (l_0, b_0), (l_0, t_0), (cx - dx, t_0), (cx + dx, t_1), (r_1, t_1), (r_1, b_1), (cx, b_1)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="diff_coil",
            bend_style="manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style,
        )
        p2_outer = TracePath(
            points=((x_p2, 0.0), (x_p2, b_0), (r_0, b_0), (r_0, t_0), (cx + dx, t_0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="diff_coil",
            bend_style="manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style,
        )
        underpass = TracePath(
            points=((cx + dx, t_0), (cx - dx, t_1)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="diff_coil",
            bend_style="manhattan",
        )
        p2_inner = TracePath(
            points=((cx - dx, t_1), (l_1, t_1), (l_1, b_1), (cx, b_1)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="diff_coil",
            bend_style="manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style,
        )
        ct_feed = TracePath(
            points=((cx, b_1), (cx, 0.0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="diff_coil",
            bend_style="manhattan",
        )

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array((cx + dx, t_0), w, vspec, net_name="diff_coil"),
            max_via_array((cx - dx, t_1), w, vspec, net_name="diff_coil"),
        ]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="diff_coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="diff_coil"),
            Port(name="CT", side="S", xy=(cx, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="tap", net_name="diff_coil"),
        ]
        return PCellSpec(
            name=f"DiffSym2T_CT_{self.bend_style}",
            traces=[p1_outer, p2_outer, underpass, p2_inner, ct_feed],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "diff_sym_2t_ct", "symmetry": "differential_center_tapped", "tapped": True},
        )


class LangeCoupler(PCell):
    """4-finger interdigitated quadrature (90 deg) Lange coupler with 2-layer crossover straps."""

    def __init__(
        self,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "manhattan",
    ) -> None:
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um
        pitch = w + max(s, 0.25 * w)

        cy = 0.5 * ch
        y0 = cy + 1.5 * pitch
        y1 = cy + 0.5 * pitch
        y2 = cy - 0.5 * pitch
        y3 = cy - 1.5 * pitch

        margin = max(2.0, s)
        x_l0 = 0.5 * w + margin
        x_l1 = x_l0 + w + 2.0 * s
        x_r0 = cw - 0.5 * w - margin
        x_r1 = x_r0 - (w + 2.0 * s)

        f0 = TracePath(points=((0.0, y0), (x_r0, y0)), width_um=w, layer=stackup.primary_layer, net_name="net_a", bend_style="manhattan")
        f2 = TracePath(points=((0.0, y2), (x_r0, y2)), width_um=w, layer=stackup.primary_layer, net_name="net_a", bend_style="manhattan")
        strap_a_w = TracePath(points=((x_l0, y0), (x_l0, y2)), width_um=w, layer=stackup.secondary_layer, net_name="net_a", bend_style="manhattan")
        strap_a_e = TracePath(points=((x_r0, y0), (x_r0, y2)), width_um=w, layer=stackup.secondary_layer, net_name="net_a", bend_style="manhattan")

        f1 = TracePath(points=((x_l1, y1), (cw, y1)), width_um=w, layer=stackup.primary_layer, net_name="net_b", bend_style="manhattan")
        f3 = TracePath(points=((x_l1, y3), (cw, y3)), width_um=w, layer=stackup.primary_layer, net_name="net_b", bend_style="manhattan")
        strap_b_w = TracePath(points=((x_l1, y1), (x_l1, y3)), width_um=w, layer=stackup.secondary_layer, net_name="net_b", bend_style="manhattan")
        strap_b_e = TracePath(points=((x_r1, y1), (x_r1, y3)), width_um=w, layer=stackup.secondary_layer, net_name="net_b", bend_style="manhattan")

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array((x_l0, y0), w, vspec, net_name="net_a"),
            max_via_array((x_l0, y2), w, vspec, net_name="net_a"),
            max_via_array((x_r0, y0), w, vspec, net_name="net_a"),
            max_via_array((x_r0, y2), w, vspec, net_name="net_a"),
            max_via_array((x_l1, y1), w, vspec, net_name="net_b"),
            max_via_array((x_l1, y3), w, vspec, net_name="net_b"),
            max_via_array((x_r1, y1), w, vspec, net_name="net_b"),
            max_via_array((x_r1, y3), w, vspec, net_name="net_b"),
        ]
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, y0), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="net_a"),
            Port(name="P1_N", side="W", xy=(0.0, y2), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="net_a"),
            Port(name="P2_P", side="E", xy=(cw, y1), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="net_b"),
            Port(name="P2_N", side="E", xy=(cw, y3), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="net_b"),
        ]
        return PCellSpec(
            name=f"LangeCoupler_{self.bend_style}",
            traces=[f0, f2, strap_a_w, strap_a_e, f1, f3, strap_b_w, strap_b_e],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "lange_coupler", "coupling_mode": "interdigitated_4finger_quadrature"},
        )


class Trifilar3WindingTransformer(PCell):
    """6-port 1:1:1 trifilar transformer combining broadside and nested planar windings."""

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

        margin = max(2.0, s)
        l_0 = 0.5 * w + margin
        r_0 = cw - 0.5 * w - margin
        b_0 = 0.5 * w + margin
        t_0 = ch - 0.5 * w - margin

        r_1 = r_0 - pitch
        b_1 = b_0 + pitch
        t_1 = t_0 - pitch

        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        w1_pts: List[Point2D] = [(0.0, t_0), (r_0, t_0), (r_0, b_0), (0.0, b_0)]
        w2_pts: List[Point2D] = [(cw, t_0), (l_0, t_0), (l_0, b_0), (cw, b_0)]
        w3_pts: List[Point2D] = [(0.0, t_1), (r_1, t_1), (r_1, b_1), (0.0, b_1)]

        traces = [
            TracePath(points=tuple(w1_pts), width_um=w, layer=stackup.primary_layer, net_name="w1", bend_style=bs),
            TracePath(points=tuple(w2_pts), width_um=w, layer=stackup.secondary_layer, net_name="w2", bend_style=bs),
            TracePath(points=tuple(w3_pts), width_um=w, layer=stackup.primary_layer, net_name="w3", bend_style=bs),
        ]
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, t_0), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="w1"),
            Port(name="P1_N", side="W", xy=(0.0, b_0), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="w1"),
            Port(name="P2_P", side="E", xy=(cw, t_0), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="w2"),
            Port(name="P2_N", side="E", xy=(cw, b_0), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="w2"),
            Port(name="P3_P", side="W", xy=(0.0, t_1), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="w3"),
            Port(name="P3_N", side="W", xy=(0.0, b_1), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="w3"),
        ]
        return PCellSpec(
            name=f"Trifilar3WindingTransformer_{self.bend_style}",
            traces=traces,
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "trifilar_3winding_transformer", "coupling_mode": "broadside_and_nested_planar"},
        )


class MultiTurnStackedSolenoid(PCell):
    """3-loop 2-layer helical solenoid confining horizontal flux between M2 and M1."""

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

        margin = max(2.0, s)
        x0 = margin + 0.5 * w
        x1 = 0.35 * cw
        x2 = 0.65 * cw
        x3 = cw - margin - 0.5 * w
        y_b = margin + 0.5 * w
        y_b1 = y_b + pitch
        y_t = ch - margin - 0.5 * w

        cx = 0.5 * cw
        x_p1 = cx - 0.8 * pitch
        x_p2 = cx + 0.8 * pitch

        m2_r0 = TracePath(points=((x_p1, 0.0), (x_p1, y_b), (x0, y_b), (x0, y_t)), width_um=w, layer=stackup.primary_layer, net_name="coil", bend_style="manhattan")
        m1_d0 = TracePath(points=((x0, y_t), (x1, y_b1)), width_um=w, layer=stackup.secondary_layer, net_name="coil", bend_style="manhattan")
        m2_r1 = TracePath(points=((x1, y_b1), (x1, y_t)), width_um=w, layer=stackup.primary_layer, net_name="coil", bend_style="manhattan")
        m1_d1 = TracePath(points=((x1, y_t), (x2, y_b1)), width_um=w, layer=stackup.secondary_layer, net_name="coil", bend_style="manhattan")
        m2_r2 = TracePath(points=((x2, y_b1), (x2, y_t)), width_um=w, layer=stackup.primary_layer, net_name="coil", bend_style="manhattan")
        m1_d2 = TracePath(points=((x2, y_t), (x3, y_b1), (x3, y_b), (x_p2, y_b), (x_p2, 0.0)), width_um=w, layer=stackup.secondary_layer, net_name="coil", bend_style="manhattan")

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array(center=(x0, y_t), trace_width_um=w, via_spec=vspec, net_name="coil"),
            max_via_array(center=(x1, y_b1), trace_width_um=w, via_spec=vspec, net_name="coil"),
            max_via_array(center=(x1, y_t), trace_width_um=w, via_spec=vspec, net_name="coil"),
            max_via_array(center=(x2, y_b1), trace_width_um=w, via_spec=vspec, net_name="coil"),
            max_via_array(center=(x2, y_t), trace_width_um=w, via_spec=vspec, net_name="coil"),
        ]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
        ]
        return PCellSpec(
            name=f"Solenoid_3Turn_2L_{self.bend_style}",
            traces=[m2_r0, m1_d0, m2_r1, m1_d1, m2_r2, m1_d2],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "3turn_helical_solenoid", "flux_orientation": "horizontal_confined"},
        )


class EdgeBroadsideHybridTransformer(PCell):
    """2-port hybrid edge+broadside transformer combining M2/M1 vertical stacking and coplanar interleaving."""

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

        margin = max(2.0, s)
        x_l0 = margin + 0.5 * w
        x_r0 = cw - margin - 0.5 * w
        y_b0 = margin + 0.5 * w
        y_t0 = ch - margin - 0.5 * w

        x_l1 = x_l0 + pitch
        x_r1 = x_r0 - pitch
        y_b1 = y_b0 + pitch
        y_t1 = y_t0 - pitch

        cy = 0.5 * ch
        y_p1 = cy + 1.1 * pitch
        y_p2 = cy - 1.1 * pitch

        # Primary: outer M2 ring + inner M1 ring (joined at top-left)
        pri_m2 = TracePath(
            points=((0.0, y_p1), (x_l0, y_p1), (x_l0, y_t0), (x_r0, y_t0), (x_r0, y_b0), (x_l0, y_b0), (x_l0, y_p2), (0.0, y_p2)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style=self.bend_style,
        )
        # sec combines outer M1 loop (broadside to pri M2) and inner M2 loop (edge-coupled to pri M2)

        sec_m1_outer = TracePath(
            points=((cw, y_p1), (x_r0, y_p1), (x_r0, y_t0), (x_l0, y_t0), (x_l0, y_b0), (x_r0, y_b0), (x_r0, y_p2), (cw, y_p2)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
            bend_style=self.bend_style,
        )
        sec_m2_inner = TracePath(
            points=((x_r1, y_p1 - 0.5 * w), (x_r1, y_t1), (x_l1, y_t1), (x_l1, y_b1), (x_r1, y_b1), (x_r1, y_p2 + 0.5 * w)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="sec",
            bend_style=self.bend_style,
        )
        sec_m1_tap_p = TracePath(points=((x_r0, y_p1), (x_r1, y_p1)), width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style="manhattan")
        sec_m1_tap_n = TracePath(points=((x_r0, y_p2), (x_r1, y_p2)), width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style="manhattan")

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array(center=(x_r1, y_p1), trace_width_um=w, via_spec=vspec, net_name="sec"),
            max_via_array(center=(x_r1, y_p2), trace_width_um=w, via_spec=vspec, net_name="sec"),
        ]
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, y_p1), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="W", xy=(0.0, y_p2), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="E", xy=(cw, y_p1), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="E", xy=(cw, y_p2), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
        ]
        return PCellSpec(
            name=f"EdgeBroadsideHybrid_Xfmr_{self.bend_style}",
            traces=[pri_m2, sec_m1_outer, sec_m2_inner, sec_m1_tap_p, sec_m1_tap_n],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "edge_broadside_hybrid_transformer", "coupling": "broadside_plus_planar_edge"},
        )


class MeanderedSerpentineInductor(PCell):
    """1-port high-SRF boustrophedon serpentine meander inductor on primary_layer."""

    def __init__(
        self,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "manhattan",
    ) -> None:
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um
        pitch = w + max(s, 0.25 * w)

        margin = max(2.0, s)
        b_0 = 0.5 * w + margin
        t_0 = ch - 0.5 * w - margin
        cx = 0.5 * cw

        x0 = cx - 1.5 * pitch
        x1 = cx - 0.5 * pitch
        x2 = cx + 0.5 * pitch
        x3 = cx + 1.5 * pitch

        coil = TracePath(
            points=(
                (x0, 0.0), (x0, t_0), (x1, t_0), (x1, b_0),
                (x2, b_0), (x2, t_0), (x3, t_0), (x3, 0.0),
            ),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="serpentine",
            bend_style="manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style,
        )
        ports = [
            Port(name="P1", side="S", xy=(x0, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="serpentine"),
            Port(name="P2", side="S", xy=(x3, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="serpentine"),
        ]
        return PCellSpec(
            name=f"MeanderedSerpentineInductor_{self.bend_style}",
            traces=[coil],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "meandered_serpentine_inductor", "flux_mode": "alternating_low_parasitic_c"},
        )


class Figure8BroadsideTransformer(PCell):
    """2-port counter-wound Figure-8 broadside transformer for far-field EMI rejection."""

    def __init__(
        self,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "manhattan",
    ) -> None:
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um
        pitch = w + max(s, 0.3 * w)

        margin = max(2.0, s)
        l_0 = 0.5 * w + margin
        r_0 = cw - 0.5 * w - margin
        b_0 = 0.5 * w + margin
        t_0 = ch - 0.5 * w - margin

        cx = 0.5 * cw
        x_cl = cx - 2.0 * pitch
        x_cr = cx + 2.0 * pitch
        x_s_cl = cx - 0.8 * pitch
        x_s_cr = cx + 0.8 * pitch

        y_hi_t = t_0
        y_hi_b = t_0 - 1.8 * pitch
        y_sec_t = y_hi_b - 1.2 * pitch
        y_sec_lo = b_0
        y_sec_mid = b_0 + 1.8 * pitch

        pri_1 = TracePath(
            points=((0.0, y_hi_t), (x_cl, y_hi_t), (x_cr, y_hi_b), (x_cr, b_0), (r_0, b_0), (r_0, y_hi_t), (x_cr, y_hi_t)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style="manhattan",
        )
        pri_bridge_m1 = TracePath(
            points=((x_cr, y_hi_t), (x_cl, y_hi_b)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="pri",
            bend_style="manhattan",
        )
        pri_2 = TracePath(
            points=((x_cl, y_hi_b), (l_0, y_hi_b), (l_0, b_0), (0.0, b_0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style="manhattan",
        )

        sec_1 = TracePath(
            points=((cw, y_sec_lo), (x_s_cr, y_sec_lo), (x_s_cl, y_sec_mid), (x_s_cl, y_sec_t), (l_0, y_sec_t), (l_0, y_sec_lo), (x_s_cl, y_sec_lo)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
            bend_style="manhattan",
        )
        sec_bridge_m2 = TracePath(
            points=((x_s_cl, y_sec_lo), (x_s_cr, y_sec_mid)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="sec",
            bend_style="manhattan",
        )
        sec_2 = TracePath(
            points=((x_s_cr, y_sec_mid), (r_0, y_sec_mid), (r_0, y_sec_t), (cw, y_sec_t)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
            bend_style="manhattan",
        )

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array((x_cr, y_hi_t), w, vspec, net_name="pri"),
            max_via_array((x_cl, y_hi_b), w, vspec, net_name="pri"),
            max_via_array((x_s_cl, y_sec_lo), w, vspec, net_name="sec"),
            max_via_array((x_s_cr, y_sec_mid), w, vspec, net_name="sec"),
        ]
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, y_hi_t), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="W", xy=(0.0, b_0), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="E", xy=(cw, y_sec_t), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="E", xy=(cw, y_sec_lo), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
        ]
        return PCellSpec(
            name=f"Figure8BroadsideTransformer_{self.bend_style}",
            traces=[pri_1, pri_bridge_m1, pri_2, sec_1, sec_bridge_m2, sec_2],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "figure8_broadside_transformer", "coupling_mode": "broadside_counter_wound_emi_reject"},
        )


class Symmetric3PortSplitter(PCell):
    """3-port planar Y-junction meandered power splitter on primary_layer."""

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
        pitch = w + max(s, 0.25 * w)

        margin = max(2.0, s)
        cy = 0.5 * ch
        x_split = 0.28 * cw
        x_m1 = 0.52 * cw
        x_m2 = 0.72 * cw
        y_top = ch - 0.5 * w - margin
        y_bot = 0.5 * w + margin
        y_mid_t = cy + 0.8 * pitch
        y_mid_b = cy - 0.8 * pitch
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        in_stem = TracePath(points=((0.0, cy), (x_split, cy)), width_um=w, layer=stackup.primary_layer, net_name="splitter", bend_style="manhattan")
        arm_top = TracePath(
            points=((x_split, cy), (x_split, y_top), (x_m1, y_top), (x_m1, y_mid_t), (x_m2, y_mid_t), (x_m2, y_top), (cw, y_top)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="splitter",
            bend_style=bs,
        )
        arm_bot = TracePath(
            points=((x_split, cy), (x_split, y_bot), (x_m1, y_bot), (x_m1, y_mid_b), (x_m2, y_mid_b), (x_m2, y_bot), (cw, y_bot)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="splitter",
            bend_style=bs,
        )
        ports = [
            Port(name="P_IN", side="W", xy=(0.0, cy), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="splitter"),
            Port(name="P_OUT1", side="E", xy=(cw, y_top), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="splitter"),
            Port(name="P_OUT2", side="E", xy=(cw, y_bot), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="splitter"),
        ]
        return PCellSpec(
            name=f"Symmetric3PortSplitter_{self.bend_style}",
            traces=[in_stem, arm_top, arm_bot],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "symmetric_3port_splitter", "symmetry": "even_y_junction"},
        )


class CoupledSplitRingResonator(PCell):
    """2-port edge-coupled dual D-shaped split-ring resonator on primary_layer."""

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
        pitch = w + max(s, 0.25 * w)

        margin = max(2.0, s)
        b_0 = 0.5 * w + margin
        t_0 = ch - 0.5 * w - margin
        cx = 0.5 * cw
        x_cl = cx - 0.5 * pitch
        x_cr = cx + 0.5 * pitch
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        pri_ring = TracePath(
            points=((0.0, t_0), (x_cl, t_0), (x_cl, b_0), (0.0, b_0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style=bs,
        )
        sec_ring = TracePath(
            points=((cw, t_0), (x_cr, t_0), (x_cr, b_0), (cw, b_0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="sec",
            bend_style=bs,
        )
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, t_0), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="W", xy=(0.0, b_0), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="E", xy=(cw, t_0), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="E", xy=(cw, b_0), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
        ]
        return PCellSpec(
            name=f"CoupledSplitRingResonator_{self.bend_style}",
            traces=[pri_ring, sec_ring],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "coupled_split_ring_resonator", "coupling_mode": "planar_edge_coupled_d_rings"},
        )


class StackedSeriesAidingTapped(PCell):
    """3-terminal 2-layer series-aiding stacked inductor with North secondary-layer midpoint tap."""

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
        pitch = w + max(s, 0.25 * w)

        margin = max(2.0, s)
        l_0 = 0.5 * w + margin
        r_0 = cw - 0.5 * w - margin
        b_0 = 0.5 * w + margin
        t_0 = ch - 0.5 * w - margin

        cx = 0.5 * cw
        x_p1 = cx - pitch
        x_via = cx + pitch
        x_p2 = cx + 2.0 * pitch
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        pri_turn = TracePath(
            points=((x_p1, 0.0), (x_p1, b_0), (l_0, b_0), (l_0, t_0), (r_0, t_0), (r_0, b_0), (x_via, b_0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=bs,
        )
        sec_turn = TracePath(
            points=((x_via, b_0), (l_0, b_0), (l_0, t_0), (r_0, t_0), (r_0, b_0), (x_p2, b_0), (x_p2, 0.0)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style=bs,
        )
        tap_feed = TracePath(
            points=((cx, t_0), (cx, ch)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style="manhattan",
        )
        vspec = stackup.get_via(stackup.default_via)
        vias = [max_via_array((x_via, b_0), w, vspec, net_name="coil")]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="TAP_MID", side="N", xy=(cx, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="tap", net_name="coil"),
        ]
        return PCellSpec(
            name=f"StackedSeriesAidingTapped_{self.bend_style}",
            traces=[pri_turn, sec_turn, tap_feed],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "stacked_series_aiding_tapped", "tapped": True, "flux_mode": "series_aiding_2L"},
        )


class WilkinsonMeanderDivider(PCell):
    """3-port meandered Wilkinson-style ring power divider on primary_layer."""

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
        pitch = w + max(s, 0.25 * w)

        margin = max(2.0, s)
        cy = 0.5 * ch
        x_split = 0.22 * cw
        x_in = 0.42 * cw
        x_out = 0.78 * cw
        y_top = ch - 0.5 * w - margin
        y_bot = 0.5 * w + margin
        y_out_t = cy + 0.65 * pitch
        y_out_b = cy - 0.65 * pitch
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        in_stem = TracePath(points=((0.0, cy), (x_split, cy)), width_um=w, layer=stackup.primary_layer, net_name="wilkinson", bend_style="manhattan")
        arm_top = TracePath(
            points=((x_split, cy), (x_split, y_top), (x_in, y_top), (x_in, y_out_t + pitch), (x_out, y_out_t + pitch), (x_out, y_out_t), (cw, y_out_t)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="wilkinson",
            bend_style=bs,
        )
        arm_bot = TracePath(
            points=((x_split, cy), (x_split, y_bot), (x_in, y_bot), (x_in, y_out_b - pitch), (x_out, y_out_b - pitch), (x_out, y_out_b), (cw, y_out_b)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="wilkinson",
            bend_style=bs,
        )
        ports = [
            Port(name="P_IN", side="W", xy=(0.0, cy), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="wilkinson"),
            Port(name="P_OUT1", side="E", xy=(cw, y_out_t), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="wilkinson"),
            Port(name="P_OUT2", side="E", xy=(cw, y_out_b), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="wilkinson"),
        ]
        return PCellSpec(
            name=f"WilkinsonMeanderDivider_{self.bend_style}",
            traces=[in_stem, arm_top, arm_bot],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "wilkinson_meander_divider", "symmetry": "quarter_wave_meander_split"},
        )


class CenterTapped3TurnSpiral(PCell):
    """3-turn planar spiral on M2 with M1 underpass exit (P2) and North M1 center tap (CT)."""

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

        margin = max(2.0, s)
        l0 = margin + 0.5 * w
        r0 = cw - margin - 0.5 * w
        b0 = margin + 0.5 * w
        t0 = ch - margin - 0.5 * w

        l1, r1, b1, t1 = l0 + pitch, r0 - pitch, b0 + pitch, t0 - pitch
        l2, r2, b2, t2 = l1 + pitch, r1 - pitch, b1 + pitch, t1 - pitch

        cx = 0.5 * cw
        x_p1 = cx - 0.6 * pitch
        x_p2 = cx + 0.6 * pitch

        coil = TracePath(
            points=(
                (x_p1, 0.0), (x_p1, b0), (l0, b0), (l0, t0), (r0, t0), (r0, b1),
                (l1, b1), (l1, t1), (r1, t1), (r1, b2),
                (l2, b2), (l2, t2), (r2, t2), (r2, b2 + pitch), (x_p2 - 0.5 * w, b2 + pitch),
            ),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style="manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style,
        )
        underpass = TracePath(points=((x_p2, b2 + pitch), (x_p2, 0.0)), width_um=w, layer=stackup.secondary_layer, net_name="coil", bend_style="manhattan")
        ct_tap = TracePath(points=((cx, t1), (cx, ch)), width_um=w, layer=stackup.secondary_layer, net_name="coil", bend_style="manhattan")

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array(center=(x_p2, b2 + pitch), trace_width_um=w, via_spec=vspec, net_name="coil"),
            max_via_array(center=(cx, t1), trace_width_um=w, via_spec=vspec, net_name="coil"),
        ]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="CT", side="N", xy=(cx, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="tap", net_name="coil"),
        ]
        return PCellSpec(
            name=f"Spiral_3T_CT_{self.bend_style}",
            traces=[coil, underpass, ct_tap],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "3turn_center_tapped_spiral", "tap_turn": 2},
        )


class Broadside2to1CenterTapped(PCell):
    """2-port 2:1 step-down broadside transformer with a symmetric West M1 center tap (CT)."""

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
        cw, ch = stackup.default_cell_size_um
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        pri_pts: List[Point2D] = [
            (0.0, 0.85 * ch), (0.85 * cw, 0.85 * ch), (0.85 * cw, 0.15 * ch), (0.20 * cw, 0.15 * ch),
            (0.20 * cw, 0.65 * ch), (0.65 * cw, 0.65 * ch), (0.65 * cw, 0.35 * ch), (0.0, 0.35 * ch),
        ]
        sec_pts: List[Point2D] = [
            (cw, 0.85 * ch), (0.20 * cw, 0.85 * ch), (0.20 * cw, 0.35 * ch), (cw, 0.35 * ch),
        ]
        ct_pts: List[Point2D] = [(0.20 * cw, 0.60 * ch), (0.0, 0.60 * ch)]

        traces = [
            TracePath(points=tuple(pri_pts), width_um=w, layer=stackup.primary_layer, net_name="pri", bend_style=bs),
            TracePath(points=tuple(sec_pts), width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style=bs),
            TracePath(points=tuple(ct_pts), width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style="manhattan"),
        ]
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, 0.85 * ch), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="W", xy=(0.0, 0.35 * ch), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="E", xy=(cw, 0.85 * ch), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="E", xy=(cw, 0.35 * ch), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="CT", side="W", xy=(0.0, 0.60 * ch), layer=stackup.secondary_layer, width_um=w, angle_deg=180.0, role="tap", net_name="sec"),
        ]
        return PCellSpec(
            name=f"Broadside_2to1_CT_{self.bend_style}",
            traces=traces,
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "step_down_2to1_ct", "turns_ratio": "2:1", "symmetry": "secondary_ct"},
        )


class StackedDualBandInductor(PCell):
    """2-layer dual-resonance inductor: 2-turn M2 outer spiral + 1-turn M1 inner loop with East inter-layer tap."""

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

        margin = max(2.0, s)
        l0 = margin + 0.5 * w
        r0 = cw - margin - 0.5 * w
        b0 = margin + 0.5 * w
        t0 = ch - margin - 0.5 * w

        l1, r1, b1, t1 = l0 + pitch, r0 - pitch, b0 + pitch, t0 - pitch
        cx = 0.5 * cw
        x_p1 = cx - 0.6 * pitch
        x_p2 = cx + 0.6 * pitch
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        outer_m2 = TracePath(
            points=((x_p1, 0.0), (x_p1, b0), (l0, b0), (l0, t0), (r0, t0), (r0, b1), (l1, b1), (l1, t1), (r1, t1)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=bs,
        )
        inner_m1 = TracePath(
            points=((r1, t1), (r1, b1 + pitch), (l1 + pitch, b1 + pitch), (l1 + pitch, t1 - pitch), (x_p2, t1 - pitch), (x_p2, 0.0)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style=bs,
        )
        tap_arm = TracePath(points=((r1, t1), (cw, t1)), width_um=w, layer=stackup.secondary_layer, net_name="coil", bend_style="manhattan")

        vspec = stackup.get_via(stackup.default_via)
        vias = [max_via_array(center=(r1, t1), trace_width_um=w, via_spec=vspec, net_name="coil")]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="TAP", side="E", xy=(cw, t1), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="tap", net_name="coil"),
        ]
        return PCellSpec(
            name=f"StackedDualBand_2L_{self.bend_style}",
            traces=[outer_m2, inner_m1, tap_arm],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "stacked_dual_band", "design_rationale": "M2 outer turns + M1 inner loop with inter-layer tap"},
        )


class BroadsideDualSpiralTransformer(PCell):
    """2-port 2:2 symmetric broadside-stacked transformer (1.75-turn M2 primary over 1.75-turn M1 secondary, zero vias)."""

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
        cw, ch = stackup.default_cell_size_um
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        pri_pts: List[Point2D] = [
            (0.0, 0.85 * ch), (0.85 * cw, 0.85 * ch), (0.85 * cw, 0.15 * ch), (0.15 * cw, 0.15 * ch),
            (0.15 * cw, 0.65 * ch), (0.65 * cw, 0.65 * ch), (0.65 * cw, 0.35 * ch), (0.0, 0.35 * ch),
        ]
        sec_pts: List[Point2D] = [
            (cw, 0.15 * ch), (0.15 * cw, 0.15 * ch), (0.15 * cw, 0.85 * ch), (0.85 * cw, 0.85 * ch),
            (0.85 * cw, 0.35 * ch), (0.35 * cw, 0.35 * ch), (0.35 * cw, 0.65 * ch), (cw, 0.65 * ch),
        ]
        traces = [
            TracePath(points=tuple(pri_pts), width_um=w, layer=stackup.primary_layer, net_name="pri", bend_style=bs),
            TracePath(points=tuple(sec_pts), width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style=bs),
        ]
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, 0.85 * ch), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="W", xy=(0.0, 0.35 * ch), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="E", xy=(cw, 0.15 * ch), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="E", xy=(cw, 0.65 * ch), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
        ]
        return PCellSpec(
            name=f"BroadsideDualSpiral_Xfmr_{self.bend_style}",
            traces=traces,
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "broadside_dual_spiral_2to2", "turns_ratio": "2:2"},
        )


class StackedHairpinFilter(PCell):
    """2-port broadside-coupled U-hairpin bandpass filter (M2 over M1).

    Resonator 1 (primary_layer, West ports P1_P/P1_N) and Resonator 2
    (secondary_layer, East ports P2_P/P2_N) form opposite-facing U-hairpins
    overlapping broadside along the top and bottom arms for strong coupling.
    """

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

        margin = max(2.0, s)
        x_l = 0.5 * w + margin
        x_r = cw - 0.5 * w - margin
        y_b = 0.5 * w + margin
        y_t = ch - 0.5 * w - margin

        res1 = TracePath(
            points=((0.0, y_t), (x_r, y_t), (x_r, y_b), (0.0, y_b)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="res1",
            bend_style=self.bend_style,
        )
        res2 = TracePath(
            points=((cw, y_t), (x_l, y_t), (x_l, y_b), (cw, y_b)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="res2",
            bend_style=self.bend_style,
        )
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, y_t), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="res1"),
            Port(name="P1_N", side="W", xy=(0.0, y_b), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="res1"),
            Port(name="P2_P", side="E", xy=(cw, y_t), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="res2"),
            Port(name="P2_N", side="E", xy=(cw, y_b), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="res2"),
        ]
        return PCellSpec(
            name=f"StackedHairpinBPF_{self.bend_style}",
            traces=[res1, res2],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "2-port_stacked_hairpin_bpf", "coupling": "broadside_u_hairpin"},
        )

class InterleavedMarchandBalun(PCell):
    """2-port coplanar interleaved Marchand balun on primary_layer for high f_SRF."""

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

        margin = max(2.0, s)
        l_0 = 0.5 * w + margin
        r_0 = cw - 0.5 * w - margin
        b_0 = 0.5 * w + margin
        t_0 = ch - 0.5 * w - margin
        l_1 = l_0 + pitch
        r_1 = r_0 - pitch

        cx = 0.5 * cw
        cy = 0.5 * ch
        x_cl = cx - 0.5 * pitch
        x_cr = cx + 0.5 * pitch
        y_m_t = cy + 0.6 * pitch
        y_m_b = cy - 0.6 * pitch
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        pri = TracePath(
            points=((0.0, t_0), (x_cl, t_0), (x_cl, y_m_t), (l_1, y_m_t), (l_1, y_m_b), (x_cl, y_m_b), (x_cl, b_0), (0.0, b_0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style=bs,
        )
        sec = TracePath(
            points=((cw, t_0), (x_cr, t_0), (x_cr, y_m_t), (r_1, y_m_t), (r_1, y_m_b), (x_cr, y_m_b), (x_cr, b_0), (cw, b_0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="sec",
            bend_style=bs,
        )
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, t_0), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="W", xy=(0.0, b_0), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="E", xy=(cw, t_0), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="E", xy=(cw, b_0), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
        ]
        return PCellSpec(
            name=f"InterleavedMarchandBalun_{self.bend_style}",
            traces=[pri, sec],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "interleaved_marchand_balun", "coupling_mode": "coplanar_reentrant_edge"},
        )


class CommonModeChoke_2L(PCell):
    """2-conductor broadside-coupled symmetric meander common-mode choke (W->E through-line)."""

    def __init__(
        self,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "manhattan",
    ) -> None:
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um

        margin = max(2.0, s)
        b_0 = 0.5 * w + margin
        t_0 = ch - 0.5 * w - margin
        x1 = 0.34 * cw
        x2 = 0.66 * cw
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        line_a = TracePath(
            points=((0.0, t_0), (x1, t_0), (x1, b_0), (x2, b_0), (x2, t_0), (cw, t_0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="line_a",
            bend_style=bs,
        )
        line_b = TracePath(
            points=((0.0, b_0), (x1, b_0), (x1, t_0), (x2, t_0), (x2, b_0), (cw, b_0)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="line_b",
            bend_style=bs,
        )
        ports = [
            Port(name="W1", side="W", xy=(0.0, t_0), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="line_a"),
            Port(name="W2", side="W", xy=(0.0, b_0), layer=stackup.secondary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="line_b"),
            Port(name="E1", side="E", xy=(cw, t_0), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="line_a"),
            Port(name="E2", side="E", xy=(cw, b_0), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="line_b"),
        ]
        return PCellSpec(
            name=f"CommonModeChoke_2L_{self.bend_style}",
            traces=[line_a, line_b],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "common_mode_choke_2l", "coupling_mode": "broadside_differential_meander"},
        )


class StackedSpiral_1Lx2(PCell):
    """1-port 2-turn offset-stacked series-aiding spiral (outer M2 + inner-shifted M1 for low C_ox)."""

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

        margin = max(2.0, s)
        l_0 = 0.5 * w + margin
        r_0 = cw - 0.5 * w - margin
        b_0 = 0.5 * w + margin
        t_0 = ch - 0.5 * w - margin

        l_1 = l_0 + pitch
        r_1 = r_0 - pitch
        b_1 = b_0 + pitch
        t_1 = t_0 - pitch

        cx = 0.5 * cw
        x_p1 = cx - pitch
        x_via = cx + pitch
        x_p2 = cx + 2.0 * pitch
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        turn_m2 = TracePath(
            points=((x_p1, 0.0), (x_p1, b_0), (l_0, b_0), (l_0, t_0), (r_0, t_0), (r_0, b_0), (x_via, b_0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=bs,
        )
        turn_m1 = TracePath(
            points=((x_via, b_0), (x_via, b_1), (l_1, b_1), (l_1, t_1), (r_1, t_1), (r_1, b_1), (x_p2, b_1), (x_p2, 0.0)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style=bs,
        )
        vspec = stackup.get_via(stackup.default_via)
        vias = [max_via_array((x_via, b_0), w, vspec, net_name="coil")]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
        ]
        return PCellSpec(
            name=f"StackedSpiral_1Lx2_{self.bend_style}",
            traces=[turn_m2, turn_m1],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "stacked_spiral_1lx2", "turns": 2, "flux_mode": "offset_series_aiding_2L"},
        )


class StepUpTransformer_1to3(PCell):
    """2-port 1:3 step-up hybrid transformer (1-turn M1 primary + 3-turn M2 secondary)."""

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

        margin = max(2.0, s)
        l_0 = 0.5 * w + margin
        r_0 = cw - 0.5 * w - margin
        b_0 = 0.5 * w + margin
        t_0 = ch - 0.5 * w - margin

        l_1 = l_0 + pitch
        r_1 = r_0 - pitch
        b_1 = b_0 + pitch
        t_1 = t_0 - pitch

        l_2 = l_1 + pitch
        b_2 = b_1 + pitch
        t_2 = t_1 - pitch

        cx = 0.5 * cw
        cy = 0.5 * ch
        x_pri_r = cx - pitch
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        pri_m1 = TracePath(
            points=((0.0, t_0), (x_pri_r, t_0), (x_pri_r, b_0), (0.0, b_0)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="pri",
            bend_style=bs,
        )
        sec_m2 = TracePath(
            points=(
                (cw, t_0), (l_0, t_0), (l_0, b_0), (r_0, b_0),
                (r_0, t_1), (l_1, t_1), (l_1, b_1), (r_1, b_1),
                (r_1, t_2), (l_2, t_2), (l_2, b_2), (cx, b_2), (cx, cy),
            ),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="sec",
            bend_style=bs,
        )
        sec_exit_m1 = TracePath(
            points=((cx, cy), (cw, cy)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
            bend_style="manhattan",
        )
        vspec = stackup.get_via(stackup.default_via)
        vias = [max_via_array((cx, cy), w, vspec, net_name="sec")]
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, t_0), layer=stackup.secondary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="W", xy=(0.0, b_0), layer=stackup.secondary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="E", xy=(cw, t_0), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="E", xy=(cw, cy), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
        ]
        return PCellSpec(
            name=f"StepUpTransformer_1to3_{self.bend_style}",
            traces=[pri_m1, sec_m2, sec_exit_m1],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "step_up_transformer_1to3", "turns_ratio": "1:3", "coupling_mode": "broadside_and_nested_planar"},
        )


class Differential3TurnOctagonal(PCell):
    """1-port 3-turn symmetric differential octagonal inductor with alternating crossovers."""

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

        margin = max(2.0, s)
        l_0 = 0.5 * w + margin
        r_0 = cw - 0.5 * w - margin
        b_0 = 0.5 * w + margin
        t_0 = ch - 0.5 * w - margin

        l_1 = l_0 + pitch
        r_1 = r_0 - pitch
        b_1 = b_0 + 1.5 * pitch
        t_1 = t_0 - 1.5 * pitch

        l_2 = l_1 + pitch
        r_2 = r_1 - pitch
        b_2 = b_1 + 1.5 * pitch
        t_2 = t_1 - 1.5 * pitch

        cx = 0.5 * cw
        x_p1 = cx - pitch
        x_p2 = cx + pitch
        dx = 1.1 * pitch
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        p1_path = TracePath(
            points=(
                (x_p1, 0.0), (x_p1, b_0), (l_0, b_0), (l_0, t_0), (cx - dx, t_0),
                (cx, t_0), (cx, t_1), (cx + dx, t_1), (r_1, t_1), (r_1, b_1), (cx + dx, b_1),
                (cx, b_1), (cx, b_2), (cx - dx, b_2), (l_2, b_2), (l_2, t_2), (cx, t_2),
            ),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="diff_3t",
            bend_style=bs,
        )
        p2_outer = TracePath(
            points=((x_p2, 0.0), (x_p2, b_0), (r_0, b_0), (r_0, t_0), (cx + dx, t_0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="diff_3t",
            bend_style=bs,
        )
        cross_n_m1 = TracePath(
            points=((cx + dx, t_0), (cx - dx, t_1)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="diff_3t",
            bend_style="manhattan",
        )
        p2_mid = TracePath(
            points=((cx - dx, t_1), (l_1, t_1), (l_1, b_1), (cx - dx, b_1)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="diff_3t",
            bend_style=bs,
        )
        cross_s_m1 = TracePath(
            points=((cx - dx, b_1), (cx + dx, b_2)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="diff_3t",
            bend_style="manhattan",
        )
        p2_inner = TracePath(
            points=((cx + dx, b_2), (r_2, b_2), (r_2, t_2), (cx, t_2)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="diff_3t",
            bend_style=bs,
        )

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array((cx + dx, t_0), w, vspec, net_name="diff_3t"),
            max_via_array((cx - dx, t_1), w, vspec, net_name="diff_3t"),
            max_via_array((cx - dx, b_1), w, vspec, net_name="diff_3t"),
            max_via_array((cx + dx, b_2), w, vspec, net_name="diff_3t"),
        ]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="diff_3t"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="diff_3t"),
        ]
        return PCellSpec(
            name=f"Differential3TurnOctagonal_{self.bend_style}",
            traces=[p1_path, p2_outer, cross_n_m1, p2_mid, cross_s_m1, p2_inner],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "differential_3turn_octagonal", "turns": 3, "symmetry": "differential_alternating_crossovers"},
        )


class Quadrature4PortCoupler90(PCell):
    """4-port planar 90-degree branch-line quadrature hybrid coupler on primary_layer."""

    def __init__(
        self,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "manhattan",
    ) -> None:
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um
        pitch = w + max(s, 0.25 * w)

        margin = max(2.0, s)
        l_0 = 0.5 * w + margin + 0.5 * pitch
        r_0 = cw - 0.5 * w - margin - 0.5 * pitch
        b_0 = 0.5 * w + margin
        t_0 = ch - 0.5 * w - margin
        cy = 0.5 * ch
        cx = 0.5 * cw

        ring = TracePath(
            points=(
                (l_0, t_0), (cx - 0.5 * pitch, t_0), (cx - 0.5 * pitch, t_0 - pitch),
                (cx + 0.5 * pitch, t_0 - pitch), (cx + 0.5 * pitch, t_0), (r_0, t_0),
                (r_0, b_0), (cx + 0.5 * pitch, b_0), (cx + 0.5 * pitch, b_0 + pitch),
                (cx - 0.5 * pitch, b_0 + pitch), (cx - 0.5 * pitch, b_0), (l_0, b_0),
                (l_0, t_0),
            ),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="quad_hybrid",
            bend_style=self.bend_style,
        )
        p_in = TracePath(points=((0.0, t_0), (l_0, t_0)), width_um=w, layer=stackup.primary_layer, net_name="quad_hybrid", bend_style="manhattan")
        p_iso = TracePath(points=((0.0, b_0), (l_0, b_0)), width_um=w, layer=stackup.primary_layer, net_name="quad_hybrid", bend_style="manhattan")
        p_thru = TracePath(points=((r_0, t_0), (cw, t_0)), width_um=w, layer=stackup.primary_layer, net_name="quad_hybrid", bend_style="manhattan")
        p_cpl = TracePath(points=((r_0, b_0), (cw, b_0)), width_um=w, layer=stackup.primary_layer, net_name="quad_hybrid", bend_style="manhattan")
        _ = cy

        ports = [
            Port(name="P_IN", side="W", xy=(0.0, t_0), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="quad_hybrid"),
            Port(name="P_ISO", side="W", xy=(0.0, b_0), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="quad_hybrid"),
            Port(name="P_THRU", side="E", xy=(cw, t_0), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="quad_hybrid"),
            Port(name="P_COUPLED", side="E", xy=(cw, b_0), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="quad_hybrid"),
        ]
        return PCellSpec(
            name=f"Quadrature4PortCoupler90_{self.bend_style}",
            traces=[ring, p_in, p_iso, p_thru, p_cpl],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "quadrature_4port_coupler_90", "phase_deg": 90},
        )


class StackedTaperedSpiral(PCell):
    """2-layer series-aiding tapered-width spiral with both ports on primary_layer.

    Outer turn uses a 1.35x wider trace on ``primary_layer`` (M2) to minimize
    skin-effect ESR along the longest perimeter, transitions via ``max_via_array``
    to a narrower 1.0x inner turn on ``secondary_layer`` (M1) in the same
    winding sense, and returns to ``primary_layer`` at P2.
    """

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
        w_out = round(1.35 * w, 2)
        w_in = w
        gap = max(s, 0.5 * w_out)
        pitch_oi = 0.5 * w_out + gap + 0.5 * w_in

        margin = max(2.0, s)
        y_pad = 0.5 * w_in + margin
        b0 = y_pad + 0.5 * w_in + gap + 0.5 * w_out
        l0 = 0.5 * w_out + margin
        r0 = cw - 0.5 * w_out - margin
        t0 = ch - 0.5 * w_out - margin

        l1 = l0 + pitch_oi
        r1 = r0 - pitch_oi
        b1 = b0 + pitch_oi
        t1 = t0 - pitch_oi

        cx = 0.5 * cw
        x_p1 = cx - 0.8 * (w_out + s)
        x_p2 = cx + 0.8 * (w_out + s)

        p_via_mid = (r1, b1)
        p_via_p2 = (x_p2, y_pad)

        outer_m2 = TracePath(
            points=((x_p1, 0.0), (x_p1, b0), (l0, b0), (l0, t0), (r0, t0), (r0, b1), p_via_mid),
            width_um=w_out,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )
        inner_m1 = TracePath(
            points=(p_via_mid, (l1, b1), (l1, t1), (x_p2, t1), p_via_p2),
            width_um=w_in,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )
        p2_m2 = TracePath(
            points=(p_via_p2, (x_p2, 0.0)),
            width_um=w_in,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style="manhattan",
        )

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array(p_via_mid, w_in, vspec, net_name="coil"),
            max_via_array(p_via_p2, w_in, vspec, net_name="coil"),
        ]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w_out, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.primary_layer, width_um=w_in, angle_deg=270.0, role="signal", net_name="coil"),
        ]
        return PCellSpec(
            name=f"StackedTapered_2L_{self.bend_style}",
            traces=[outer_m2, inner_m1, p2_m2],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "2layer_stacked_tapered_spiral", "w_out_um": w_out, "w_in_um": w_in},
        )


class TaperedBroadsideTransformer(PCell):
    """2-port width-tapered broadside 1:1 transformer (1.25x wider M2 primary over M1 secondary)."""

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
        w_pri = 1.25 * w

        margin = max(2.0, s)
        l_0 = 0.5 * w_pri + margin
        r_0 = cw - 0.5 * w_pri - margin
        b_0 = 0.5 * w_pri + margin
        t_0 = ch - 0.5 * w_pri - margin
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        pri = TracePath(
            points=((0.0, t_0), (r_0, t_0), (r_0, b_0), (0.0, b_0)),
            width_um=w_pri,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style=bs,
        )
        sec = TracePath(
            points=((cw, t_0), (l_0, t_0), (l_0, b_0), (cw, b_0)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
            bend_style=bs,
        )
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, t_0), layer=stackup.primary_layer, width_um=w_pri, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="W", xy=(0.0, b_0), layer=stackup.primary_layer, width_um=w_pri, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="E", xy=(cw, t_0), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="E", xy=(cw, b_0), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
        ]
        return PCellSpec(
            name=f"TaperedBroadsideTransformer_{self.bend_style}",
            traces=[pri, sec],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "tapered_broadside_transformer", "coupling_mode": "asymmetric_width_broadside"},
        )


class ParallelDoubleLoopInductor(PCell):
    """1-port planar parallel-shunted double-loop inductor on primary_layer for low R_dc."""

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

        margin = max(2.0, s)
        l_0 = 0.5 * w + margin
        r_0 = cw - 0.5 * w - margin
        b_0 = 0.5 * w + margin
        t_0 = ch - 0.5 * w - margin

        l_1 = l_0 + pitch
        r_1 = r_0 - pitch
        b_1 = b_0 + pitch
        t_1 = t_0 - pitch

        cx = 0.5 * cw
        x_p1 = cx - pitch
        x_p2 = cx + pitch
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        outer_loop = TracePath(
            points=((x_p1, 0.0), (x_p1, b_0), (l_0, b_0), (l_0, t_0), (r_0, t_0), (r_0, b_0), (x_p2, b_0), (x_p2, 0.0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=bs,
        )
        inner_loop = TracePath(
            points=((x_p1, b_0), (x_p1, b_1), (l_1, b_1), (l_1, t_1), (r_1, t_1), (r_1, b_1), (x_p2, b_1), (x_p2, b_0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=bs,
        )
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
        ]
        return PCellSpec(
            name=f"ParallelDoubleLoopInductor_{self.bend_style}",
            traces=[outer_loop, inner_loop],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "parallel_double_loop_inductor", "flux_mode": "coplanar_shunted_low_rdc"},
        )


class InterleavedTransformer_2T(PCell):
    """2-port planar 1.5-turn interleaved transformer with M1 exit bridges."""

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

        margin = max(2.0, s)
        l_0 = 0.5 * w + margin
        r_0 = cw - 0.5 * w - margin
        b_0 = 0.5 * w + margin
        t_0 = ch - 0.5 * w - margin

        l_1 = l_0 + pitch
        r_1 = r_0 - pitch
        b_1 = b_0 + pitch
        t_1 = t_0 - pitch

        cy = 0.5 * ch
        y_p1n = cy + 0.5 * pitch
        y_p2n = cy - 0.5 * pitch
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        pri_m2 = TracePath(
            points=((0.0, t_0), (r_0, t_0), (r_0, b_1), (l_1, b_1), (l_1, y_p1n)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style=bs,
        )
        pri_m1 = TracePath(
            points=((l_1, y_p1n), (0.0, y_p1n)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="pri",
            bend_style="manhattan",
        )
        sec_m2 = TracePath(
            points=((cw, b_0), (l_0, b_0), (l_0, t_1), (r_1, t_1), (r_1, y_p2n)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="sec",
            bend_style=bs,
        )
        sec_m1 = TracePath(
            points=((r_1, y_p2n), (cw, y_p2n)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
            bend_style="manhattan",
        )

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array((l_1, y_p1n), w, vspec, net_name="pri"),
            max_via_array((r_1, y_p2n), w, vspec, net_name="sec"),
        ]
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, t_0), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="W", xy=(0.0, y_p1n), layer=stackup.secondary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="E", xy=(cw, b_0), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="E", xy=(cw, y_p2n), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
        ]
        return PCellSpec(
            name=f"InterleavedTransformer_2T_{self.bend_style}",
            traces=[pri_m2, pri_m1, sec_m2, sec_m1],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "interleaved_transformer_2t", "coupling_mode": "coplanar_interleaved_1p5t"},
        )


class BalancedTwinSpiral(PCell):
    """Counter-wound twin 1.5-turn spirals on M2 joined by a symmetric M1 bridge for EMI cancellation."""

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

        x_l = 0.14 * cw + 0.5 * w
        x_r = 0.86 * cw - 0.5 * w
        y_b = 0.14 * ch + 0.5 * w
        y_t = 0.86 * ch - 0.5 * w
        cx = 0.5 * cw

        x_cl = cx - 0.8 * pitch
        x_cr = cx + 0.8 * pitch
        x_l_in = x_l + pitch
        x_r_in = x_r - pitch
        y_b_in = y_b + pitch
        y_t_in = y_t - pitch
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        left_m2 = TracePath(
            points=((x_cl, 0.0), (x_cl, y_b), (x_l, y_b), (x_l, y_t), (x_cl, y_t), (x_cl, y_b_in), (x_l_in, y_b_in), (x_l_in, y_t_in)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=bs,
        )
        bridge_m1 = TracePath(
            points=((x_l_in, y_t_in), (x_r_in, y_t_in)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style="manhattan",
        )
        right_m2 = TracePath(
            points=((x_r_in, y_t_in), (x_r_in, y_b_in), (x_cr, y_b_in), (x_cr, y_t), (x_r, y_t), (x_r, y_b), (x_cr, y_b), (x_cr, 0.0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=bs,
        )

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array((x_l_in, y_t_in), w, vspec, net_name="coil"),
            max_via_array((x_r_in, y_t_in), w, vspec, net_name="coil"),
        ]
        ports = [
            Port(name="P1", side="S", xy=(x_cl, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_cr, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
        ]
        return PCellSpec(
            name=f"BalancedTwinSpiral_1P_{self.bend_style}",
            traces=[left_m2, bridge_m1, right_m2],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "balanced_twin_spiral", "emi_cancellation": "counter_wound_twin_cores"},
        )


class AsymmetricTransformer_2to3(PCell):
    """2-port 2:3 step-up hybrid transformer (2-turn M1 primary + 3-turn M2 secondary)."""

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

        margin = max(2.0, s)
        l_0 = 0.5 * w + margin
        r_0 = cw - 0.5 * w - margin
        b_0 = 0.5 * w + margin
        t_0 = ch - 0.5 * w - margin

        l_1, r_1, b_1, t_1 = l_0 + pitch, r_0 - pitch, b_0 + pitch, t_0 - pitch
        l_2, b_2, t_2 = l_1 + pitch, b_1 + pitch, t_1 - pitch

        cx = 0.5 * cw
        cy = 0.5 * ch
        x_pri_r = cx - pitch
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        pri_m1 = TracePath(
            points=(
                (0.0, t_0), (x_pri_r, t_0), (x_pri_r, b_0), (l_0, b_0),
                (l_0, t_1), (x_pri_r - pitch, t_1), (x_pri_r - pitch, b_1), (0.0, b_1),
            ),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="pri",
            bend_style=bs,
        )
        sec_m2 = TracePath(
            points=(
                (cw, t_0), (l_0, t_0), (l_0, b_0), (r_0, b_0),
                (r_0, t_1), (l_1, t_1), (l_1, b_1), (r_1, b_1),
                (r_1, t_2), (l_2, t_2), (l_2, b_2), (cx, b_2), (cx, cy),
            ),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="sec",
            bend_style=bs,
        )
        sec_exit_m1 = TracePath(
            points=((cx, cy), (cw, cy)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
            bend_style="manhattan",
        )
        vspec = stackup.get_via(stackup.default_via)
        vias = [max_via_array((cx, cy), w, vspec, net_name="sec")]
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, t_0), layer=stackup.secondary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="W", xy=(0.0, b_1), layer=stackup.secondary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="E", xy=(cw, t_0), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="E", xy=(cw, cy), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
        ]
        return PCellSpec(
            name=f"AsymmetricTransformer_2to3_{self.bend_style}",
            traces=[pri_m1, sec_m2, sec_exit_m1],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "step_up_transformer_2to3", "turns_ratio": "2:3", "coupling_mode": "broadside_and_nested_planar"},
        )


@dataclass
class DifferentialTaperedInductor(PCell):
    """2-turn symmetric differential inductor with tapered conductor widths.

    The outer turn on ``primary_layer`` uses a 1.35x wider trace to reduce
    skin-effect and DC resistance around the largest perimeter, while the
    inner turn uses the nominal width to preserve core flux area and limit
    inner-turn eddy-current crowding. Includes a symmetric ``secondary_layer``
    North crossover and an optional South ``secondary_layer`` center tap.
    """

    size_um: Optional[float] = None
    trace_w_um: Optional[float] = None
    spacing_um: Optional[float] = None
    taper_ratio: float = 1.35
    center_tap: bool = True
    bend_style: Literal["manhattan", "octagonal"] = "octagonal"

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        m1 = stackup.get_layer(stackup.secondary_layer)
        m2 = stackup.get_layer(stackup.primary_layer)
        vspec = stackup.get_via(stackup.default_via)
        base_w = self.trace_w_um if self.trace_w_um is not None else stackup.default_width_um
        base_s = self.spacing_um if self.spacing_um is not None else stackup.default_space_um
        w_in = max(
            base_w,
            m1.min_width_um,
            m2.min_width_um,
            vspec.width_um + 2.0 * vspec.enclosure_um,
        )
        w_out = round(self.taper_ratio * w_in, 3)
        s = max(base_s, m1.min_space_um, m2.min_space_um)
        pitch_oi = 0.5 * w_out + 0.5 * w_in + 1.5 * s

        min_span = 2.0 * (w_out + 2.5 * s) + 2.0 * pitch_oi + 8.0 * w_out + 6.0 * s
        def_cw, def_ch = stackup.default_cell_size_um
        target_sz = self.size_um if self.size_um is not None else max(def_cw, def_ch)
        cw = ch = max(target_sz, min_span)
        cx, cy = 0.5 * cw, 0.5 * ch

        margin = max(2.0 * s, 1.5 * w_out)
        l_out, r_out = margin, cw - margin
        b_out, t_out = margin, ch - margin
        l_in, r_in = l_out + pitch_oi, r_out - pitch_oi
        b_in, t_in = b_out + pitch_oi, t_out - pitch_oi

        gap = max(w_out + 2.5 * s, 2.0 * pitch_oi)
        p_off = max(0.5 * w_out + 0.5 * w_in + s, w_out + s)
        bs = self.bend_style

        left_outer = TracePath(
            points=(
                (cx - p_off, 0.0),
                (cx - p_off, b_out),
                (l_out, b_out),
                (l_out, t_out),
                (cx - gap, t_out),
            ),
            width_um=w_out,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=bs,
        )
        cross_m2 = TracePath(
            points=((cx - gap, t_out), (cx + gap, t_in)),
            width_um=w_in,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style="manhattan",
        )
        right_inner = TracePath(
            points=(
                (cx + gap, t_in),
                (r_in, t_in),
                (r_in, b_in),
                (cx, b_in),
            ),
            width_um=w_in,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=bs,
        )
        left_inner = TracePath(
            points=(
                (cx, b_in),
                (l_in, b_in),
                (l_in, t_in),
                (cx - gap, t_in),
            ),
            width_um=w_in,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=bs,
        )
        cross_m1 = TracePath(
            points=((cx - gap, t_in), (cx + gap, t_out)),
            width_um=w_in,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style="manhattan",
        )
        right_outer = TracePath(
            points=(
                (cx + gap, t_out),
                (r_out, t_out),
                (r_out, b_out),
                (cx + p_off, b_out),
                (cx + p_off, 0.0),
            ),
            width_um=w_out,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=bs,
        )

        traces = [left_outer, cross_m2, right_inner, left_inner, cross_m1, right_outer]
        vias = [
            max_via_array((cx - gap, t_in), w_in, vspec, net_name="coil"),
            max_via_array((cx + gap, t_out), w_in, vspec, net_name="coil"),
        ]
        ports = [
            Port(name="P1", side="S", xy=(cx - p_off, 0.0), layer=stackup.primary_layer, width_um=w_out, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(cx + p_off, 0.0), layer=stackup.primary_layer, width_um=w_out, angle_deg=270.0, role="signal", net_name="coil"),
        ]
        if self.center_tap:
            ct_m1 = TracePath(
                points=((cx, b_in), (cx, 0.0)),
                width_um=w_in,
                layer=stackup.secondary_layer,
                net_name="coil",
                bend_style="manhattan",
            )
            traces.append(ct_m1)
            vias.append(max_via_array((cx, b_in), w_in, vspec, net_name="coil"))
            ports.append(Port(name="CT", side="S", xy=(cx, 0.0), layer=stackup.secondary_layer, width_um=w_in, angle_deg=270.0, role="tap", net_name="coil"))

        return PCellSpec(
            name=f"DiffTapered_2T_{self.bend_style}",
            traces=traces,
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={
                "topology": "differential_tapered_inductor",
                "turns": 2,
                "taper_ratio": self.taper_ratio,
                "center_tap": self.center_tap,
            },
        )


class DifferentialTaperedSpiral_2T(PCell):
    """1-port 2-turn width-tapered differential symmetric inductor on primary_layer."""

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
        w_out = 1.25 * w
        w_in = max(stackup.get_layer(stackup.primary_layer).min_width_um, 0.85 * w)
        pitch = 0.5 * (w_out + w_in) + s

        margin = max(2.0, s)
        l_0 = 0.5 * w_out + margin
        r_0 = cw - 0.5 * w_out - margin
        b_0 = 0.5 * w_out + margin
        t_0 = ch - 0.5 * w_out - margin

        l_1 = l_0 + pitch
        r_1 = r_0 - pitch
        b_1 = b_0 + pitch
        t_1 = t_0 - 1.8 * pitch

        cx = 0.5 * cw
        x_p1 = cx - 1.2 * pitch
        x_p2 = cx + 1.2 * pitch
        dx = 0.75 * pitch
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        p1_out = TracePath(
            points=((x_p1, 0.0), (x_p1, b_0), (l_0, b_0), (l_0, t_0), (cx - dx, t_0)),
            width_um=w_out,
            layer=stackup.primary_layer,
            net_name="diff_tap",
            bend_style=bs,
        )
        p1_cross = TracePath(
            points=((cx - dx, t_0), (cx + dx, t_1)),
            width_um=w_in,
            layer=stackup.primary_layer,
            net_name="diff_tap",
            bend_style="manhattan",
        )
        p1_in = TracePath(
            points=((cx + dx, t_1), (r_1, t_1), (r_1, b_1), (cx, b_1)),
            width_um=w_in,
            layer=stackup.primary_layer,
            net_name="diff_tap",
            bend_style=bs,
        )
        p2_out = TracePath(
            points=((x_p2, 0.0), (x_p2, b_0), (r_0, b_0), (r_0, t_0), (cx + dx, t_0)),
            width_um=w_out,
            layer=stackup.primary_layer,
            net_name="diff_tap",
            bend_style=bs,
        )
        underpass = TracePath(
            points=((cx + dx, t_0), (cx - dx, t_1)),
            width_um=w_in,
            layer=stackup.secondary_layer,
            net_name="diff_tap",
            bend_style="manhattan",
        )
        p2_in = TracePath(
            points=((cx - dx, t_1), (l_1, t_1), (l_1, b_1), (cx, b_1)),
            width_um=w_in,
            layer=stackup.primary_layer,
            net_name="diff_tap",
            bend_style=bs,
        )

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array((cx + dx, t_0), w_in, vspec, net_name="diff_tap"),
            max_via_array((cx - dx, t_1), w_in, vspec, net_name="diff_tap"),
        ]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w_out, angle_deg=270.0, role="signal", net_name="diff_tap"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.primary_layer, width_um=w_out, angle_deg=270.0, role="signal", net_name="diff_tap"),
        ]
        return PCellSpec(
            name=f"DifferentialTaperedSpiral_2T_{self.bend_style}",
            traces=[p1_out, p1_cross, p1_in, p2_out, underpass, p2_in],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "differential_tapered_inductor", "symmetry": "width_tapered_differential"},
        )


class DualCTBroadsideBalun(PCell):
    """2-port broadside 1:1 balun with symmetric primary (N) and secondary (S) center taps."""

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

        margin = max(2.0, s)
        l_0 = 0.5 * w + margin
        r_0 = cw - 0.5 * w - margin
        b_0 = 0.5 * w + margin
        t_0 = ch - 0.5 * w - margin
        cx = 0.5 * cw
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        pri = TracePath(
            points=((0.0, t_0), (r_0, t_0), (r_0, b_0), (0.0, b_0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style=bs,
        )
        ct1 = TracePath(
            points=((cx, t_0), (cx, ch)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style="manhattan",
        )
        sec = TracePath(
            points=((cw, t_0), (l_0, t_0), (l_0, b_0), (cw, b_0)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
            bend_style=bs,
        )
        ct2 = TracePath(
            points=((cx, b_0), (cx, 0.0)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
            bend_style="manhattan",
        )
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, t_0), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="W", xy=(0.0, b_0), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="CT1", side="N", xy=(cx, ch), layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="tap", net_name="pri"),
            Port(name="P2_P", side="E", xy=(cw, t_0), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="E", xy=(cw, b_0), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="CT2", side="S", xy=(cx, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="tap", net_name="sec"),
        ]
        return PCellSpec(
            name=f"DualCTBroadsideBalun_{self.bend_style}",
            traces=[pri, ct1, sec, ct2],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "dual_ct_broadside_balun", "coupling_mode": "broadside_dual_center_tapped"},
        )


class DiffMeanderChoke_CT(PCell):
    """1-port symmetric differential meander choke with North primary-layer center tap."""

    def __init__(
        self,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "manhattan",
    ) -> None:
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um
        pitch = w + max(s, 0.25 * w)

        margin = max(2.0, s)
        b_0 = 0.5 * w + margin
        t_0 = ch - 0.5 * w - margin
        cx = 0.5 * cw

        xl2 = cx - 2.5 * pitch
        xl1 = cx - 1.5 * pitch
        xl0 = cx - 0.5 * pitch
        xr0 = cx + 0.5 * pitch
        xr1 = cx + 1.5 * pitch
        xr2 = cx + 2.5 * pitch
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        left_arm = TracePath(
            points=((xl2, 0.0), (xl2, t_0), (xl1, t_0), (xl1, b_0), (xl0, b_0), (xl0, t_0), (cx, t_0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="meander_diff",
            bend_style=bs,
        )
        right_arm = TracePath(
            points=((xr2, 0.0), (xr2, t_0), (xr1, t_0), (xr1, b_0), (xr0, b_0), (xr0, t_0), (cx, t_0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="meander_diff",
            bend_style=bs,
        )
        ct_feed = TracePath(
            points=((cx, t_0), (cx, ch)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="meander_diff",
            bend_style="manhattan",
        )
        ports = [
            Port(name="P1", side="S", xy=(xl2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="meander_diff"),
            Port(name="P2", side="S", xy=(xr2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="meander_diff"),
            Port(name="CT", side="N", xy=(cx, ch), layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="tap", net_name="meander_diff"),
        ]
        return PCellSpec(
            name=f"DiffMeanderChoke_CT_{self.bend_style}",
            traces=[left_arm, right_arm, ct_feed],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "diff_meander_choke_ct", "tapped": True, "symmetry": "even_boustrophedon"},
        )


class FoldedDipoleSpiral(PCell):
    """Compact pinched-waist bow-tie 1-port inductor (M2 || M1) for high f_SRF."""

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

        x_l = 0.28 * cw
        x_r = 0.72 * cw
        y_b = 0.25 * ch
        y_t = 0.75 * ch
        cx = 0.5 * cw
        cy = 0.5 * ch
        x_p1 = cx - 0.8 * pitch
        x_p2 = cx + 0.8 * pitch
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        loop_pts = (
            (x_p1, 0.0), (x_p1, y_b), (x_l, y_b),
            (x_l, 0.42 * ch), (x_l + 1.5 * pitch, cy), (x_l, 0.58 * ch),
            (x_l, y_t), (x_r, y_t),
            (x_r, 0.58 * ch), (x_r - 1.5 * pitch, cy), (x_r, 0.42 * ch),
            (x_r, y_b), (x_p2, y_b), (x_p2, 0.0),
        )
        shunt_pts = (
            (x_l, y_t), (x_r, y_t),
            (x_r, 0.58 * ch), (x_r - 1.5 * pitch, cy), (x_r, 0.42 * ch), (x_r, y_b),
        )
        m2_loop = TracePath(points=loop_pts, width_um=w, layer=stackup.primary_layer, net_name="coil", bend_style=bs)
        m1_shunt = TracePath(points=shunt_pts, width_um=w, layer=stackup.secondary_layer, net_name="coil", bend_style=bs)

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array((x_l, y_t), w, vspec, net_name="coil"),
            max_via_array((x_r, y_t), w, vspec, net_name="coil"),
            max_via_array((x_r, y_b), w, vspec, net_name="coil"),
        ]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
        ]
        return PCellSpec(
            name=f"FoldedDipole_1P_{self.bend_style}",
            traces=[m2_loop, m1_shunt],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "folded_dipole_spiral", "design_rationale": "Compact 50% footprint bow-tie loop with M2||M1 shunt"},
        )


class CompactCoplanarBalun(PCell):
    """2-port compact 50%-cell coplanar edge-coupled 1:1 transformer/balun for high f_SRF."""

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

        x_l0, x_r0 = 0.25 * cw, 0.75 * cw
        y_b0, y_t0 = 0.25 * ch, 0.75 * ch
        x_l1, x_r1 = x_l0 + pitch, x_r0 - pitch
        y_b1, y_t1 = y_b0 + pitch, y_t0 - pitch

        cy = 0.5 * ch
        y_p1 = cy + 1.1 * pitch
        y_p2 = cy - 1.1 * pitch
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        pri = TracePath(
            points=((0.0, y_p1), (x_l0, y_p1), (x_l0, y_t0), (x_r0, y_t0), (x_r0, y_b0), (x_l0, y_b0), (x_l0, y_p2), (0.0, y_p2)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style=bs,
        )
        sec_core = TracePath(
            points=((x_r1, y_p1 - 0.5 * w), (x_r1, y_t1), (x_l1, y_t1), (x_l1, y_b1), (x_r1, y_b1), (x_r1, y_p2 + 0.5 * w)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="sec",
            bend_style=bs,
        )
        sec_exit_p = TracePath(points=((x_r1, y_p1), (cw, y_p1)), width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style="manhattan")
        sec_exit_n = TracePath(points=((x_r1, y_p2), (cw, y_p2)), width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style="manhattan")

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array((x_r1, y_p1), w, vspec, net_name="sec"),
            max_via_array((x_r1, y_p2), w, vspec, net_name="sec"),
        ]
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, y_p1), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="W", xy=(0.0, y_p2), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="E", xy=(cw, y_p1), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="E", xy=(cw, y_p2), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
        ]
        return PCellSpec(
            name=f"CompactCoplanarBalun_{self.bend_style}",
            traces=[pri, sec_core, sec_exit_p, sec_exit_n],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "compact_coplanar_balun", "coupling_mode": "coplanar_edge_50pct"},
        )


class Symmetric3Turn_CT(PCell):
    """3-turn symmetric differential octagonal inductor with alternating crossovers and North CT.

    Left and right half-windings mirror each other on ``primary_layer`` (M2)
    with localized ``max_via_array`` transitions onto ``secondary_layer`` (M1)
    at the North and South crossover bridges (placed on straight horizontal
    segments well clear of 45-degree chamfered corners). All three ports
    (``P1``, ``P2``, ``CT``) terminate on ``primary_layer``.
    """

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

        margin = max(2.0, s)
        l0 = 0.5 * w + margin
        r0 = cw - 0.5 * w - margin
        b0 = 0.5 * w + margin
        t0 = ch - 0.5 * w - margin

        l1, r1, b1, t1 = l0 + pitch, r0 - pitch, b0 + pitch, t0 - pitch
        l2, r2, b2, t2 = l1 + pitch, r1 - pitch, b1 + pitch, t1 - pitch

        cx = 0.5 * cw
        x_p1 = cx - 0.6 * pitch
        x_p2 = cx + 0.6 * pitch
        x_xo_l = cx - 2.5 * w
        x_xo_r = cx + 2.5 * w
        x_mid_l = cx - 0.5 * w
        x_mid_r = cx + 0.5 * w
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        # Turn 1 (outer): P1/P2 -> North crossover 1
        l_t1 = TracePath(
            points=((x_p1, 0.0), (x_p1, b0), (l0, b0), (l0, t0), (x_mid_l, t0), (x_mid_r, t1), (x_xo_r, t1)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=bs,
        )
        r_t1 = TracePath(
            points=((x_p2, 0.0), (x_p2, b0), (r0, b0), (r0, t0), (x_xo_r, t0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=bs,
        )
        xo_n1_m1 = TracePath(
            points=((x_xo_r, t0), (x_xo_l, t1)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style="manhattan",
        )

        # Turn 2 (middle): North crossover 1 -> South crossover 2
        l_t2 = TracePath(
            points=((x_xo_l, t1), (l1, t1), (l1, b1), (x_xo_l, b1)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=bs,
        )
        r_t2 = TracePath(
            points=((x_xo_r, t1), (r1, t1), (r1, b1), (x_mid_r, b1), (x_mid_l, b2), (x_xo_l, b2)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=bs,
        )
        xo_s2_m1 = TracePath(
            points=((x_xo_l, b1), (x_xo_r, b2)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style="manhattan",
        )

        # Turn 3 (inner): South crossover 2 -> North CT
        l_t3 = TracePath(
            points=((x_xo_l, b2), (l2, b2), (l2, t2), (cx, t2)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=bs,
        )
        r_t3 = TracePath(
            points=((x_xo_r, b2), (r2, b2), (r2, t2), (cx, t2)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=bs,
        )
        # CT exits straight North on M1 under t1/t0 then rises to M2 at North edge?
        # Wait: t2 < t1 < t0, so exiting North from (cx, t2) on M2 would cross t1/t0!
        # Route CT on M1 from (cx, t2) to (cx, ch - 0.5*w) or (cx, t0 + 0.5*w) -> no, M1 has xo_n1_m1 at (cx, 0.5*(t0+t1))!
        # Instead, exit CT straight South? No, South has P1/P2 and xo_s2_m1.
        # Offset CT via to (cx, t2 - 0.5*w)? No, xo_n1_m1 is diagonal between (x_xo_r, t0) and (x_xo_l, t1),
        # so at x=cx it passes at y=0.5*(t0+t1). Thus M1 at x=cx is OCCUPIED between t1 and t0!
        # Solution: route CT on M1 to East or West, OR keep CT at (cx, t2) -> (l2 + pitch, t2) -> North?
        # Even cleaner: place CT at North by shifting xo_n1_m1 slightly? No, xo_n1_m1 MUST cross (x_xo_l, t0)->(x_xo_r, t1).
        # Instead, terminate CT on M2 at (cx, t2) -> drop to M1 at (cx - 2*pitch, t2) -> exit North to (cx - 2*pitch, ch) -> M2!
        # Let's check: at x_ct = cx - 2.2 * pitch (well left of x_xo_l = cx - 1.5*w):
        # M1 is COMPLETELY FREE from t2 to ch!
        x_ct = l2 + 1.5 * w
        ct_via = (x_ct, t2)
        ct_m1 = TracePath(
            points=(ct_via, (x_ct, ch - 0.5 * w)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style="manhattan",
        )
        ct_m2 = TracePath(
            points=((x_ct, ch - 0.5 * w), (x_ct, ch)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style="manhattan",
        )

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array((x_xo_r, t0), w, vspec, net_name="coil"),
            max_via_array((x_xo_l, t1), w, vspec, net_name="coil"),
            max_via_array((x_xo_l, b1), w, vspec, net_name="coil"),
            max_via_array((x_xo_r, b2), w, vspec, net_name="coil"),
            max_via_array(ct_via, w, vspec, net_name="coil"),
            max_via_array((x_ct, ch - 0.5 * w), w, vspec, net_name="coil"),
        ]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="CT", side="N", xy=(x_ct, ch), layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="tap", net_name="coil"),
        ]
        return PCellSpec(
            name=f"Symmetric3Turn_CT_{self.bend_style}",
            traces=[l_t1, r_t1, xo_n1_m1, l_t2, r_t2, xo_s2_m1, l_t3, r_t3, ct_m1, ct_m2],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "symmetric_3turn_ct", "turns": 3, "symmetry": "differential_ct"},
        )


class Ruthroff1to4Balun(PCell):
    """2-port 1:4 impedance (1:2 turns) broadside-coupled Ruthroff-style transformer.

    A 1-turn ``primary_layer`` (M2) outer winding couples broadside to a
    2-turn crossing-free ``secondary_layer`` (M1) winding (zero vias),
    achieving 1:4 impedance transformation with compact footprint.
    """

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

        margin = max(2.0, s)
        l0 = 0.5 * w + margin
        r0 = cw - 0.5 * w - margin
        b0 = 0.5 * w + margin
        t0 = ch - 0.5 * w - margin
        l1, r1, b1, t1 = l0 + pitch, r0 - pitch, b0 + pitch, t0 - pitch
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        pri = TracePath(
            points=((0.0, t0), (r0, t0), (r0, b0), (0.0, b0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style=bs,
        )
        sec = TracePath(
            points=((cw, t0), (l0, t0), (l0, b1), (r1, b1), (r1, t1), (l1, t1), (l1, b0), (cw, b0)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
            bend_style=bs,
        )
        ports = [
            Port(name="P1_P", side="W", xy=(0.0, t0), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P1_N", side="W", xy=(0.0, b0), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="pri"),
            Port(name="P2_P", side="E", xy=(cw, t0), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
            Port(name="P2_N", side="E", xy=(cw, b0), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="signal", net_name="sec"),
        ]
        return PCellSpec(
            name=f"Ruthroff1to4Balun_{self.bend_style}",
            traces=[pri, sec],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "ruthroff_1to4_balun", "turns_ratio": "1:2", "coupling_mode": "broadside_2turn"},
        )


class DualModeReconfigurableCoil(PCell):
    """2-layer series-aiding tapped inductor with North mode-switch tap (TAP_MODE).

    Outer turn on ``primary_layer`` (M2) connects to ``TAP_MODE`` at North via
    a localized ``max_via_array`` on the straight top segment, then continues on
    an inner ``secondary_layer`` (M1) turn returning to ``P2`` on ``primary_layer``.
    """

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

        margin = max(2.0, s)
        l0 = 0.5 * w + margin
        r0 = cw - 0.5 * w - margin
        b0 = 0.5 * w + margin
        t0 = ch - 0.5 * w - margin
        l1, r1, b1, t1 = l0 + pitch, r0 - pitch, b0 + pitch, t0 - pitch

        cx = 0.5 * cw
        x_p1 = cx - 0.7 * pitch
        x_p2 = cx + 0.7 * pitch
        bs: BendStyle = "manhattan" if stackup.substrate.kind.startswith("pcb") else self.bend_style

        p_tap = (cx, t0)
        p_exit = (x_p2, b1)

        outer_m2 = TracePath(
            points=((x_p1, 0.0), (x_p1, b0), (l0, b0), (l0, t0), (r0, t0), (r0, b0), (x_p2 + 1.2 * pitch, b0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=bs,
        )
        # Tap branch goes North from p_tap on M2
        tap_m2 = TracePath(
            points=(p_tap, (cx, ch)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style="manhattan",
        )
        # Inner M1 turn starts at p_tap (via from outer_m2) and winds CW inside
        inner_m1 = TracePath(
            points=(p_tap, (cx, t1), (r1, t1), (r1, b1), p_exit),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="coil",
            bend_style=bs,
        )
        p2_m2 = TracePath(
            points=(p_exit, (x_p2, 0.0)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style="manhattan",
        )

        vspec = stackup.get_via(stackup.default_via)
        vias = [
            max_via_array(p_tap, w, vspec, net_name="coil"),
            max_via_array(p_exit, w, vspec, net_name="coil"),
        ]
        ports = [
            Port(name="P1", side="S", xy=(x_p1, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil"),
            Port(name="TAP_MODE", side="N", xy=(cx, ch), layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="tap", net_name="coil"),
        ]
        return PCellSpec(
            name=f"DualModeReconfigurableCoil_{self.bend_style}",
            traces=[outer_m2, tap_m2, inner_m1, p2_m2],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"topology": "dual_mode_reconfigurable_coil", "layers": "M2_outer_M1_inner"},
        )
