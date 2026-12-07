"""Abuttable 100um x 100um motif PCells (incomplete alone, valid upon abutment)."""

from __future__ import annotations

from typing import List, Optional
from ..geometry import BendStyle, PCellSpec, Port, TracePath, max_via_array
from ..pcell import PCell
from ..stackup import GENERIC_2L_10U_1U, Stackup


class QuarterSpiralTile(PCell):
    """90-degree quarter-turn motif (South <-> East). Four rotated tiles form a closed spiral."""

    def __init__(
        self,
        turns: int = 2,
        open_end: bool = False,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "octagonal",
    ) -> None:
        self.turns = turns
        self.open_end = open_end
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um
        pitch = w + s

        # Track offsets measured from outer corner (0, ch) or inner corner (cw, 0)
        # In local tile placed at (row=0, col=0) [bottom-left quadrant]:
        # South edge is outer/bottom, East edge connects to bottom-right quadrant, North edge connects to top-left quadrant.
        # Here we connect West-top? Better: connect N <-> E so:
        # (row=1, col=0) rot=0: N<->E? Wait: for bottom-left (row=0, col=0), inner corner is (cw, ch).
        # Tracks enter from North (top-left tile) and exit to East (bottom-right tile)!
        # Let's verify 2x2 rotations around (cw, ch) center:
        # - (row=0, col=0) rot=0:   N (x, ch) -> E (cw, y)
        # - (row=0, col=1) rot=90:  N -> W, E -> N  => connects W (from col=0 E) to N (to row=1,col=1 S)
        # - (row=1, col=1) rot=180: N -> S, E -> W  => connects S (from row=0,col=1 N) to W (to row=1,col=0 E)
        # - (row=1, col=0) rot=270: N -> E, E -> S  => connects E (from row=1,col=1 W) to S (to row=0,col=0 N)
        # That forms a 100% symmetric closed 2x2 ring/spiral!
        traces: List[TracePath] = []
        ports: List[Port] = []

        for t in range(self.turns):
            # N port at (cw - r, ch), E port at (cw, ch - r) so rot=90 maps N->W cleanly
            # Matches E port of (0,0) which is at (cw, ch - r) = (cw, cw - r) when cw==ch!
            # Let's check E port (cw, ch - r) under rot=90: -> (r, cw) [on N edge at x = r].
            # Wait: on (1,1) rot=180: (x, y) -> (cw - x, ch - y):
            # N port (cw - r, ch) -> (r, 0) [on S edge at x = r]! Matches (0,1) E->N port at (r, cw)!
            # That means N(cw - r, ch) <-> E(cw, ch - r) matches ALL 4 quadrants seamlessly!
            edge_margin = max(2.0, s)
            r = cw - (0.5 * w + edge_margin + t * pitch)
            if r <= 0.5 * w:
                break

            p_n = (cw - r, ch)
            p_e = (cw, ch - r)

            if self.open_end and t == 0:
                # Break out to South external ports P1 and P2 instead of connecting N<->E directly
                # Wait: to step between turns in a spiral, one tile steps r_t -> r_{t+1}
                # For open_end, N port exits to S edge as P1, and E port exits to S edge as P2!
                p_s1 = (cw - r, 0.0)
                p_s2 = (cw - r + pitch, 0.0) if cw - r + pitch <= cw - 0.5 * w else (cw - 0.5 * w - 1.0, 0.0)
                traces.append(
                    TracePath(points=(p_n, p_s1), width_um=w, layer=stackup.primary_layer, net_name=f"turn{t}_a", bend_style=self.bend_style)
                )
                traces.append(
                    TracePath(points=(p_e, (cw - r + pitch, ch - r) if self.turns == 1 else (p_s2[0], ch - r), p_s2), width_um=w, layer=stackup.primary_layer, net_name=f"turn{t}_b", bend_style=self.bend_style)
                )
                ports.append(Port(name=f"N{t}", side="N", xy=p_n, layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="abut", net_name=f"turn{t}_a"))
                ports.append(Port(name=f"E{t}", side="E", xy=p_e, layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name=f"turn{t}_b"))
                ports.append(Port(name="P1", side="S", xy=p_s1, layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name=f"turn{t}_a"))
                ports.append(Port(name="P2", side="S", xy=p_s2, layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name=f"turn{t}_b"))
            else:
                corner = (cw - r, ch - r)
                traces.append(
                    TracePath(
                        points=(p_n, corner, p_e),
                        width_um=w,
                        layer=stackup.primary_layer,
                        net_name=f"turn{t}",
                        bend_style=self.bend_style,
                    )
                )
                ports.append(Port(name=f"N{t}", side="N", xy=p_n, layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="abut", net_name=f"turn{t}"))
                ports.append(Port(name=f"E{t}", side="E", xy=p_e, layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name=f"turn{t}"))

        return PCellSpec(
            name=f"QuarterSpiralTile_{self.turns}T_{'open' if self.open_end else 'closed'}",
            traces=traces,
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "quarter_spiral", "open_end": self.open_end},
        )


class SymmetricHalfTurnTile(PCell):
    """Left-half differential loop motif; mirroring 2x1 forms a complete 1-port inductor."""

    def __init__(
        self,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "octagonal",
        port_w: bool = False,
    ) -> None:
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style
        self.port_w = port_w

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um

        edge_margin = max(2.0, s)
        x_in = cw - 0.5 * w - edge_margin
        x_out = 0.5 * w + edge_margin
        y_b = 0.5 * w + edge_margin
        y_t = ch - 0.5 * w - edge_margin

        trace = TracePath(
            points=((x_in, 0.0), (x_in, y_b), (x_out, y_b), (x_out, y_t), (cw, y_t)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="half",
            bend_style=self.bend_style,
        )
        ports = [
            Port(name="P", side="S", xy=(x_in, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="half"),
            Port(name="ABUT_E", side="E", xy=(cw, y_t), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="half"),
        ]
        return PCellSpec(
            name=f"SymmetricHalfTurnTile_{self.bend_style}",
            traces=[trace],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "symmetric_half_turn"},
        )


class CoupledSegmentTile(PCell):
    """2-layer broadside-coupled straight segment with W/E abutment ports."""

    def __init__(self, width_um: Optional[float] = None) -> None:
        self.width_um = width_um

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        cw, ch = stackup.default_cell_size_um
        ym = 0.5 * ch

        traces = [
            TracePath(points=((0.0, ym), (cw, ym)), width_um=w, layer=stackup.primary_layer, net_name="pri"),
            TracePath(points=((0.0, ym), (cw, ym)), width_um=w, layer=stackup.secondary_layer, net_name="sec"),
        ]
        ports = [
            Port(name="PRI_W", side="W", xy=(0.0, ym), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="abut", net_name="pri"),
            Port(name="PRI_E", side="E", xy=(cw, ym), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="pri"),
            Port(name="SEC_W", side="W", xy=(0.0, ym), layer=stackup.secondary_layer, width_um=w, angle_deg=180.0, role="abut", net_name="sec"),
            Port(name="SEC_E", side="E", xy=(cw, ym), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="sec"),
        ]
        return PCellSpec(
            name="CoupledSegmentTile",
            traces=traces,
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "coupled_segment"},
        )


class CrossoverBridgeTile(PCell):
    """2-layer M2<->M1 swap tile for multi-tile differential/transformer routing."""

    def __init__(self, width_um: Optional[float] = None, space_um: Optional[float] = None) -> None:
        self.width_um = width_um
        self.space_um = space_um

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um
        pitch = w + s

        y_top = 0.5 * ch + pitch
        y_bot = 0.5 * ch - pitch

        # Top-W -> Bot-E on M2; Bot-W -> Top-E on M1
        t_m2 = TracePath(
            points=((0.0, y_top), (0.3 * cw, y_top), (0.7 * cw, y_bot), (cw, y_bot)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="net_a",
            bend_style="octagonal",
        )
        t_m1 = TracePath(
            points=((0.0, y_bot), (0.3 * cw, y_bot), (0.7 * cw, y_top), (cw, y_top)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="net_b",
            bend_style="octagonal",
        )
        ports = [
            Port(name="AW", side="W", xy=(0.0, y_top), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="abut", net_name="net_a"),
            Port(name="AE", side="E", xy=(cw, y_bot), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="net_a"),
            Port(name="BW", side="W", xy=(0.0, y_bot), layer=stackup.secondary_layer, width_um=w, angle_deg=180.0, role="abut", net_name="net_b"),
            Port(name="BE", side="E", xy=(cw, y_top), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="net_b"),
        ]
        return PCellSpec(
            name="CrossoverBridgeTile",
            traces=[t_m2, t_m1],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "crossover_bridge"},
        )


class TapJunctionTile(PCell):
    """T-junction tile with W/E abutment ports and a South center-tap port."""

    def __init__(self, width_um: Optional[float] = None) -> None:
        self.width_um = width_um

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        cw, ch = stackup.default_cell_size_um
        xm, ym = 0.5 * cw, 0.5 * ch

        traces = [
            TracePath(points=((0.0, ym), (cw, ym)), width_um=w, layer=stackup.primary_layer, net_name="main"),
            TracePath(points=((xm, ym), (xm, 0.0)), width_um=w, layer=stackup.secondary_layer, net_name="main"),
        ]
        vspec = stackup.get_via(stackup.default_via)
        vias = [max_via_array((xm, ym), w, vspec, net_name="main")]
        ports = [
            Port(name="W", side="W", xy=(0.0, ym), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="abut", net_name="main"),
            Port(name="E", side="E", xy=(cw, ym), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="main"),
            Port(name="TAP", side="S", xy=(xm, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="tap", net_name="main"),
        ]
        return PCellSpec(
            name="TapJunctionTile",
            traces=traces,
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "tap_junction"},
        )


class QuarterBroadsideTile(PCell):
    """2-layer broadside-coupled 90-degree quarter-turn motif; 2x2 abutment forms a 2-port transformer."""

    def __init__(
        self,
        open_end: bool = False,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "octagonal",
    ) -> None:
        self.open_end = open_end
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um
        pitch = w + s

        edge_margin = max(2.0, s)
        r = cw - (0.5 * w + edge_margin)
        px = cw - r
        py = ch - r

        p_n = (px, ch)
        p_e = (cw, py)
        traces: List[TracePath] = []
        ports: List[Port] = []

        if not self.open_end:
            traces.append(
                TracePath(points=(p_n, (px, py), p_e), width_um=w, layer=stackup.primary_layer, net_name="pri", bend_style=self.bend_style)
            )
            traces.append(
                TracePath(points=(p_n, (px, py), p_e), width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style=self.bend_style)
            )
            ports.extend([
                Port(name="PRI_N", side="N", xy=p_n, layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="pri"),
                Port(name="PRI_E", side="E", xy=p_e, layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="pri"),
                Port(name="SEC_N", side="N", xy=p_n, layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="sec"),
                Port(name="SEC_E", side="E", xy=p_e, layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="sec"),
            ])
        else:
            # Primary (M2) breaks out to South ports; Secondary (M1) breaks out to West ports
            s1 = (px, 0.0)
            s2 = (px + pitch, 0.0)
            w1 = (0.0, py)
            w2 = (0.0, py + pitch)

            traces.extend([
                TracePath(points=(p_n, s1), width_um=w, layer=stackup.primary_layer, net_name="pri_a", bend_style=self.bend_style),
                TracePath(points=(p_e, (s2[0], py), s2), width_um=w, layer=stackup.primary_layer, net_name="pri_b", bend_style=self.bend_style),
                TracePath(points=(p_n, (px, w2[1]), w2), width_um=w, layer=stackup.secondary_layer, net_name="sec_a", bend_style=self.bend_style),
                TracePath(points=(p_e, w1), width_um=w, layer=stackup.secondary_layer, net_name="sec_b", bend_style=self.bend_style),
            ])
            ports.extend([
                Port(name="PRI_N", side="N", xy=p_n, layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="pri_a"),
                Port(name="PRI_E", side="E", xy=p_e, layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="pri_b"),
                Port(name="P1_P", side="S", xy=s1, layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="pri_a"),
                Port(name="P1_N", side="S", xy=s2, layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="pri_b"),
                Port(name="SEC_N", side="N", xy=p_n, layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="sec_a"),
                Port(name="SEC_E", side="E", xy=p_e, layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="sec_b"),
                Port(name="P2_P", side="W", xy=w2, layer=stackup.secondary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="sec_a"),
                Port(name="P2_N", side="W", xy=w1, layer=stackup.secondary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="sec_b"),
            ])

        return PCellSpec(
            name=f"QuarterBroadsideTile_{'open' if self.open_end else 'closed'}",
            traces=traces,
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "quarter_broadside", "open_end": self.open_end},
        )


class FractalMeanderTile(PCell):
    """Self-similar Hilbert/Peano U-meander motif with W/E abutment ports."""

    def __init__(
        self,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "octagonal",
        port_w: bool = False,
    ) -> None:
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style
        self.port_w = port_w

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um

        margin = max(2.0, s)
        x_l = 0.5 * w + margin + 0.5 * cw * 0.12
        x_r = cw - (0.5 * w + margin + 0.5 * cw * 0.12)
        y_top = ch - (0.5 * w + margin)
        y_mid = 0.5 * ch
        x_m1 = 0.5 * cw - 0.7 * (w + s)
        x_m2 = 0.5 * cw + 0.7 * (w + s)
        y_bot = 0.5 * w + margin

        pts = (
            (0.0, y_mid),
            (x_l, y_mid),
            (x_l, y_top),
            (x_m1, y_top),
            (x_m1, y_bot),
            (x_m2, y_bot),
            (x_m2, y_top),
            (x_r, y_top),
            (x_r, y_mid),
            (cw, y_mid),
        )
        trace = TracePath(
            points=pts,
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )
        ports = [
            Port(name="W", side="W", xy=(0.0, y_mid), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="signal" if self.port_w else "abut", net_name="coil"),
            Port(name="E", side="E", xy=(cw, y_mid), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="coil"),
        ]
        return PCellSpec(
            name=f"FractalMeanderTile_{self.bend_style}",
            traces=[trace],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "fractal_meander"},
        )


class FractalTurnTile(PCell):
    """Self-similar 90-degree corner meander motif (W -> S) for NxN fractal coil tilings."""

    def __init__(
        self,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "octagonal",
        port_w: bool = False,
    ) -> None:
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style
        self.port_w = port_w

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um

        margin = max(2.0, s)
        x_l = 0.5 * w + margin + 0.5 * cw * 0.1
        x_r = cw - (0.5 * w + margin)
        y_top = ch - (0.5 * w + margin)
        y_mid = 0.5 * ch
        x_mid = 0.5 * cw

        pts = (
            (0.0, y_mid),
            (x_l, y_mid),
            (x_l, y_top),
            (x_r, y_top),
            (x_r, y_mid),
            (x_mid, y_mid),
            (x_mid, 0.0),
        )
        trace = TracePath(
            points=pts,
            width_um=w,
            layer=stackup.primary_layer,
            net_name="coil",
            bend_style=self.bend_style,
        )
        ports = [
            Port(name="W", side="W", xy=(0.0, y_mid), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="abut", net_name="coil"),
            Port(name="S", side="S", xy=(x_mid, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="abut", net_name="coil"),
        ]
        return PCellSpec(
            name=f"FractalTurnTile_{self.bend_style}",
            traces=[trace],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "fractal_turn"},
        )


class SerpentineMeanderTile(PCell):
    """90-degree serpentine meander motif (North <-> East) for 2x2 RF choke abutment."""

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
        edge_margin = max(2.0, s)
        r = cw - (0.5 * w + edge_margin)
        x_in = cw - r
        y_in = ch - r

        p_n = (x_in, ch)
        p_e = (cw, y_in)
        pts = (
            p_n,
            (x_in, 0.68 * ch),
            (0.68 * cw, 0.68 * ch),
            (0.68 * cw, 0.34 * ch),
            (0.34 * cw, 0.34 * ch),
            (0.34 * cw, y_in),
            p_e,
        )
        trace = TracePath(
            points=pts,
            width_um=w,
            layer=stackup.primary_layer,
            net_name="turn0",
            bend_style=self.bend_style,
        )
        ports = [
            Port(name="N0", side="N", xy=p_n, layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="turn0"),
            Port(name="E0", side="E", xy=p_e, layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="turn0"),
        ]
        return PCellSpec(
            name=f"SerpentineMeanderTile_{self.bend_style}",
            traces=[trace],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "serpentine_meander"},
        )


class TwinLoopTile(PCell):
    """Twisted figure-8 half-loop motif; pairing invert=False & invert=True forms a 2x1 figure-8 choke."""

    def __init__(
        self,
        invert: bool = False,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "manhattan",
    ) -> None:
        self.invert = invert
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um

        edge_margin = max(2.0, s)
        x_in = cw - 0.5 * w - edge_margin
        x_out = 0.5 * w + edge_margin
        y_b = 0.5 * w + edge_margin
        y_t = ch - 0.5 * w - edge_margin
        vspec = stackup.get_via(stackup.default_via)

        if not self.invert:
            via_pt = (x_out, y_t)
            traces = [
                TracePath(points=((x_in, 0.0), (x_in, y_b), (x_out, y_b), via_pt), width_um=w, layer=stackup.primary_layer, net_name="loop", bend_style=self.bend_style),
                TracePath(points=(via_pt, (0.85 * cw, y_b), (cw, y_b)), width_um=w, layer=stackup.secondary_layer, net_name="loop", bend_style="manhattan"),
            ]
            vias = [max_via_array(via_pt, w, vspec, net_name="loop")]
            ports = [
                Port(name="P", side="S", xy=(x_in, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="loop"),
                Port(name="ABUT_E", side="E", xy=(cw, y_b), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="loop"),
            ]
        else:
            via_pt = (x_out, y_b)
            traces = [
                TracePath(points=((cw, y_b), via_pt), width_um=w, layer=stackup.secondary_layer, net_name="loop", bend_style="manhattan"),
                TracePath(points=(via_pt, (x_out, y_t), (x_in, y_t), (x_in, 0.0)), width_um=w, layer=stackup.primary_layer, net_name="loop", bend_style=self.bend_style),
            ]
            vias = [max_via_array(via_pt, w, vspec, net_name="loop")]
            ports = [
                Port(name="P", side="S", xy=(x_in, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="loop"),
                Port(name="ABUT_E", side="E", xy=(cw, y_b), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="loop"),
            ]

        return PCellSpec(
            name=f"TwinLoopTile_{'inv' if self.invert else 'fwd'}",
            traces=traces,
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "twin_loop_figure8", "invert": self.invert},
        )


class CrossCoupledQuadTile(PCell):
    """90-degree M2->M1 layer-alternating corner motif (N <-> E) for 2x2 quad choke abutment."""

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
        edge_margin = max(2.0, s)
        r = cw - (0.5 * w + edge_margin)
        x_in = cw - r
        y_in = ch - r

        p_n = (x_in, ch)
        p_e = (cw, y_in)
        via_1 = (0.35 * cw, 0.5 * ch)
        via_2 = (0.65 * cw, y_in)
        vspec = stackup.get_via(stackup.default_via)

        traces = [
            TracePath(points=(p_n, (x_in, 0.5 * ch), via_1), width_um=w, layer=stackup.primary_layer, net_name="turn0", bend_style=self.bend_style),
            TracePath(points=(via_1, (0.65 * cw, 0.5 * ch), via_2), width_um=w, layer=stackup.secondary_layer, net_name="turn0", bend_style=self.bend_style),
            TracePath(points=(via_2, p_e), width_um=w, layer=stackup.primary_layer, net_name="turn0", bend_style="manhattan"),
        ]
        vias = [max_via_array(via_1, w, vspec, net_name="turn0"), max_via_array(via_2, w, vspec, net_name="turn0")]
        ports = [
            Port(name="N0", side="N", xy=p_n, layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="turn0"),
            Port(name="E0", side="E", xy=p_e, layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="turn0"),
        ]
        return PCellSpec(
            name=f"CrossCoupledQuadTile_{self.bend_style}",
            traces=traces,
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "cross_coupled_quad"},
        )


class SlowWaveStubTile(PCell):
    """90-degree corner motif with orthogonal M1 slow-wave capacitive loading stub."""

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
        edge_margin = max(2.0, s)
        r = cw - (0.5 * w + edge_margin)
        x_in = cw - r
        y_in = ch - r

        p_n = (x_in, ch)
        p_e = (cw, y_in)
        corner = (x_in, y_in)
        via_pt = (0.5 * cw, y_in)
        stub_end = (0.5 * cw, 0.72 * ch)
        vspec = stackup.get_via(stackup.default_via)

        traces = [
            TracePath(points=(p_n, corner, p_e), width_um=w, layer=stackup.primary_layer, net_name="turn0", bend_style=self.bend_style),
            TracePath(points=(via_pt, stub_end), width_um=w, layer=stackup.secondary_layer, net_name="turn0", bend_style="manhattan"),
        ]
        vias = [max_via_array(via_pt, w, vspec, net_name="turn0")]
        ports = [
            Port(name="N0", side="N", xy=p_n, layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="turn0"),
            Port(name="E0", side="E", xy=p_e, layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="turn0"),
        ]
        return PCellSpec(
            name=f"SlowWaveStubTile_{self.bend_style}",
            traces=traces,
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "slow_wave_stub"},
        )


class MeanderedDiffTile(PCell):
    """Differential meander half-cell motif (S <-> E); mirroring 2x1 forms a diff meander choke."""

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
        edge_margin = max(2.0, s)
        x_in = cw - 0.5 * w - edge_margin
        x_out = 0.5 * w + edge_margin
        y_b = 0.5 * w + edge_margin
        y_t = ch - 0.5 * w - edge_margin
        y_m1 = 0.38 * ch
        y_m2 = 0.68 * ch

        trace = TracePath(
            points=(
                (x_in, 0.0), (x_in, y_b), (x_out, y_b), (x_out, y_m1),
                (0.55 * cw, y_m1), (0.55 * cw, y_m2), (x_out, y_m2),
                (x_out, y_t), (cw, y_t),
            ),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="half",
            bend_style=self.bend_style,
        )
        ports = [
            Port(name="P", side="S", xy=(x_in, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="half"),
            Port(name="ABUT_E", side="E", xy=(cw, y_t), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="half"),
        ]
        return PCellSpec(
            name=f"MeanderedDiffTile_{self.bend_style}",
            traces=[trace],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "meandered_diff"},
        )


class InterleavedQuarterTile(PCell):
    """Planar edge-coupled interleaved 90-degree quarter-turn motif; 2x2 abutment forms a 2-port interleaved transformer."""

    def __init__(
        self,
        open_end: bool = False,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "octagonal",
    ) -> None:
        self.open_end = open_end
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um
        pitch = w + s

        edge_margin = max(2.0, s)
        r_out = cw - (0.5 * w + edge_margin)
        px_out = cw - r_out
        py_out = ch - r_out
        px_in = px_out + pitch
        py_in = py_out + pitch

        traces: List[TracePath] = []
        vias = []
        ports: List[Port] = []

        if not self.open_end:
            traces.extend([
                TracePath(points=((px_out, ch), (px_out, py_out), (cw, py_out)), width_um=w, layer=stackup.primary_layer, net_name="pri", bend_style=self.bend_style),
                TracePath(points=((px_in, ch), (px_in, py_in), (cw, py_in)), width_um=w, layer=stackup.primary_layer, net_name="sec", bend_style=self.bend_style),
            ])
            ports.extend([
                Port(name="PRI_N", side="N", xy=(px_out, ch), layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="pri"),
                Port(name="PRI_E", side="E", xy=(cw, py_out), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="pri"),
                Port(name="SEC_N", side="N", xy=(px_in, ch), layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="sec"),
                Port(name="SEC_E", side="E", xy=(cw, py_in), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="sec"),
            ])
        else:
            # Primary breaks out to South on M2; Secondary breaks out to West via M1 underpasses
            y_sec_a = py_in + pitch
            x_sec_b_drop = px_in + pitch
            traces.extend([
                TracePath(points=((px_out, ch), (px_out, 0.0)), width_um=w, layer=stackup.primary_layer, net_name="pri_a", bend_style=self.bend_style),
                TracePath(points=((cw, py_out), (px_in, py_out), (px_in, 0.0)), width_um=w, layer=stackup.primary_layer, net_name="pri_b", bend_style=self.bend_style),
                TracePath(points=((px_in, ch), (px_in, y_sec_a)), width_um=w, layer=stackup.primary_layer, net_name="sec_a", bend_style=self.bend_style),
                TracePath(points=((px_in, y_sec_a), (0.0, y_sec_a)), width_um=w, layer=stackup.secondary_layer, net_name="sec_a", bend_style="manhattan"),
                TracePath(points=((cw, py_in), (x_sec_b_drop, py_in)), width_um=w, layer=stackup.primary_layer, net_name="sec_b", bend_style=self.bend_style),
                TracePath(points=((x_sec_b_drop, py_in), (0.0, py_in)), width_um=w, layer=stackup.secondary_layer, net_name="sec_b", bend_style="manhattan"),
            ])
            vspec = stackup.get_via(stackup.default_via)
            vias.extend([
                max_via_array(center=(px_in, y_sec_a), trace_width_um=w, via_spec=vspec, net_name="sec_a"),
                max_via_array(center=(x_sec_b_drop, py_in), trace_width_um=w, via_spec=vspec, net_name="sec_b"),
            ])
            ports.extend([
                Port(name="PRI_N", side="N", xy=(px_out, ch), layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="pri_a"),
                Port(name="PRI_E", side="E", xy=(cw, py_out), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="pri_b"),
                Port(name="P1_P", side="S", xy=(px_out, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="pri_a"),
                Port(name="P1_N", side="S", xy=(px_in, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="pri_b"),
                Port(name="SEC_N", side="N", xy=(px_in, ch), layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="sec_a"),
                Port(name="SEC_E", side="E", xy=(cw, py_in), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="sec_b"),
                Port(name="P2_P", side="W", xy=(0.0, y_sec_a), layer=stackup.secondary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="sec_a"),
                Port(name="P2_N", side="W", xy=(0.0, py_in), layer=stackup.secondary_layer, width_um=w, angle_deg=180.0, role="signal", net_name="sec_b"),
            ])

        return PCellSpec(
            name=f"InterleavedQuarterTile_{'open' if self.open_end else 'closed'}",
            traces=traces,
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "quarter_interleaved", "open_end": self.open_end},
        )


class StackedQuarterTile(PCell):
    """2-layer series-aiding stacked 90-degree quarter-turn motif; 2x2 abutment forms a 2-layer stacked spiral."""

    def __init__(
        self,
        open_end: bool = False,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "octagonal",
    ) -> None:
        self.open_end = open_end
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um
        pitch = w + s

        edge_margin = max(2.0, s)
        r = cw - (0.5 * w + edge_margin)
        px = cw - r
        py = ch - r

        p_n = (px, ch)
        p_e = (cw, py)
        traces: List[TracePath] = []
        vias = []
        ports: List[Port] = []

        if not self.open_end:
            traces.extend([
                TracePath(points=(p_n, (px, py), p_e), width_um=w, layer=stackup.primary_layer, net_name="coil_top", bend_style=self.bend_style),
                TracePath(points=(p_n, (px, py), p_e), width_um=w, layer=stackup.secondary_layer, net_name="coil_bot", bend_style=self.bend_style),
            ])
            ports.extend([
                Port(name="TOP_N", side="N", xy=p_n, layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="coil_top"),
                Port(name="TOP_E", side="E", xy=p_e, layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="coil_top"),
                Port(name="BOT_N", side="N", xy=p_n, layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="coil_bot"),
                Port(name="BOT_E", side="E", xy=p_e, layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="coil_bot"),
            ])
        else:
            x_via = px + pitch
            y_via = py + pitch
            traces.extend([
                TracePath(points=(p_n, (px, 0.0)), width_um=w, layer=stackup.primary_layer, net_name="coil_a", bend_style=self.bend_style),
                TracePath(points=(p_e, (x_via, py), (x_via, y_via)), width_um=w, layer=stackup.primary_layer, net_name="coil_b", bend_style=self.bend_style),
                TracePath(points=((x_via, y_via), (px, y_via), p_n), width_um=w, layer=stackup.secondary_layer, net_name="coil_b", bend_style=self.bend_style),
                TracePath(points=(p_e, (x_via, py), (x_via, 0.0)), width_um=w, layer=stackup.secondary_layer, net_name="coil_exit", bend_style=self.bend_style),
            ])
            vspec = stackup.get_via(stackup.default_via)
            vias.append(max_via_array(center=(x_via, y_via), trace_width_um=w, via_spec=vspec, net_name="coil_b"))
            ports.extend([
                Port(name="TOP_N", side="N", xy=p_n, layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="coil_a"),
                Port(name="TOP_E", side="E", xy=p_e, layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="coil_b"),
                Port(name="BOT_N", side="N", xy=p_n, layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="coil_b"),
                Port(name="BOT_E", side="E", xy=p_e, layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="coil_exit"),
                Port(name="P1", side="S", xy=(px, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil_a"),
                Port(name="P2", side="S", xy=(x_via, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil_exit"),
            ])

        return PCellSpec(
            name=f"StackedQuarterTile_{'open' if self.open_end else 'closed'}",
            traces=traces,
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "quarter_stacked", "open_end": self.open_end},
        )


class MeanderBroadsideTile(PCell):
    """2-layer broadside-coupled serpentine meander unit cell with W/E abutment ports."""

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
        y_mid = 0.5 * ch
        y_hi = ch - margin - 0.5 * w
        y_lo = margin + 0.5 * w
        pts: Tuple[Point2D, ...] = (
            (0.0, y_mid),
            (0.25 * cw, y_mid),
            (0.25 * cw, y_hi),
            (0.50 * cw, y_hi),
            (0.50 * cw, y_lo),
            (0.75 * cw, y_lo),
            (0.75 * cw, y_mid),
            (cw, y_mid),
        )
        traces = [
            TracePath(points=pts, width_um=w, layer=stackup.primary_layer, net_name="pri", bend_style=self.bend_style),
            TracePath(points=pts, width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style=self.bend_style),
        ]
        ports = [
            Port(name="PRI_W", side="W", xy=(0.0, y_mid), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="abut", net_name="pri"),
            Port(name="PRI_E", side="E", xy=(cw, y_mid), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="pri"),
            Port(name="SEC_W", side="W", xy=(0.0, y_mid), layer=stackup.secondary_layer, width_um=w, angle_deg=180.0, role="abut", net_name="sec"),
            Port(name="SEC_E", side="E", xy=(cw, y_mid), layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="sec"),
        ]
        return PCellSpec(
            name=f"MeanderBroadsideTile_{self.bend_style}",
            traces=traces,
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "meander_broadside_coupler"},
        )


class TappedQuarterTile(PCell):
    """90-degree quarter-turn motif with an M1 center-tap breakout to South for 2x2 tapped spirals."""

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

        edge_margin = max(2.0, s)
        r = cw - (0.5 * w + edge_margin)
        px = cw - r
        py = ch - r

        p_n = (px, ch)
        p_e = (cw, py)
        corner = (px, py)

        v_pt = (px, min(ch - 0.5 * w, py + 2.0 * w))
        arc = TracePath(points=(p_n, corner, p_e), width_um=w, layer=stackup.primary_layer, net_name="coil", bend_style=self.bend_style)
        tap_arm = TracePath(points=(v_pt, (px, 0.0)), width_um=w, layer=stackup.secondary_layer, net_name="coil", bend_style="manhattan")

        vspec = stackup.get_via(stackup.default_via)
        vias = [max_via_array(center=v_pt, trace_width_um=w, via_spec=vspec, net_name="coil")]
        ports = [
            Port(name="N_ABUT", side="N", xy=p_n, layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="coil"),
            Port(name="E_ABUT", side="E", xy=p_e, layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="coil"),
            Port(name="CT", side="S", xy=(px, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="tap", net_name="coil"),
        ]
        return PCellSpec(
            name=f"TappedQuarterTile_{self.bend_style}",
            traces=[arc, tap_arm],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "quarter_tapped"},
        )


class ParallelQuarterTile(PCell):
    """2-layer parallel-shunted (M2 || M1) 90-degree quarter-turn motif; 2x2 abutment forms an ultra-low-ESR spiral."""

    def __init__(
        self,
        open_end: bool = False,
        width_um: Optional[float] = None,
        space_um: Optional[float] = None,
        bend_style: BendStyle = "octagonal",
    ) -> None:
        self.open_end = open_end
        self.width_um = width_um
        self.space_um = space_um
        self.bend_style = bend_style

    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        w = self.width_um or stackup.default_width_um
        s = self.space_um or stackup.default_space_um
        cw, ch = stackup.default_cell_size_um
        pitch = w + s

        edge_margin = max(2.0, s)
        r = cw - (0.5 * w + edge_margin)
        px = cw - r
        py = ch - r

        p_n = (px, ch)
        p_e = (cw, py)
        vspec = stackup.get_via(stackup.default_via)
        traces: List[TracePath] = []
        vias = []
        ports: List[Port] = []

        if not self.open_end:
            traces.extend([
                TracePath(points=(p_n, (px, py), p_e), width_um=w, layer=stackup.primary_layer, net_name="coil", bend_style=self.bend_style),
                TracePath(points=(p_n, (px, py), p_e), width_um=w, layer=stackup.secondary_layer, net_name="coil", bend_style=self.bend_style),
            ])
            v_pt = (px, 0.5 * (py + ch))
            vias.append(max_via_array(center=v_pt, trace_width_um=w, via_spec=vspec, net_name="coil"))
            ports.extend([
                Port(name="TOP_N", side="N", xy=p_n, layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="coil"),
                Port(name="TOP_E", side="E", xy=p_e, layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="coil"),
                Port(name="BOT_N", side="N", xy=p_n, layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="coil"),
                Port(name="BOT_E", side="E", xy=p_e, layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="coil"),
            ])
        else:
            x_p2 = px + pitch
            traces.extend([
                TracePath(points=(p_n, (px, 0.0)), width_um=w, layer=stackup.primary_layer, net_name="coil_a", bend_style=self.bend_style),
                TracePath(points=(p_n, (px, 0.0)), width_um=w, layer=stackup.secondary_layer, net_name="coil_a", bend_style=self.bend_style),
                TracePath(points=(p_e, (x_p2, py), (x_p2, 0.0)), width_um=w, layer=stackup.primary_layer, net_name="coil_b", bend_style=self.bend_style),
                TracePath(points=(p_e, (x_p2, py), (x_p2, 0.0)), width_um=w, layer=stackup.secondary_layer, net_name="coil_b", bend_style=self.bend_style),
            ])
            vias.extend([
                max_via_array(center=(px, py + pitch), trace_width_um=w, via_spec=vspec, net_name="coil_a"),
                max_via_array(center=(x_p2, py), trace_width_um=w, via_spec=vspec, net_name="coil_b"),
            ])
            ports.extend([
                Port(name="TOP_N", side="N", xy=p_n, layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="coil_a"),
                Port(name="TOP_E", side="E", xy=p_e, layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="coil_b"),
                Port(name="BOT_N", side="N", xy=p_n, layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="coil_a"),
                Port(name="BOT_E", side="E", xy=p_e, layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="coil_b"),
                Port(name="P1", side="S", xy=(px, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil_a"),
                Port(name="P2", side="S", xy=(x_p2, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="coil_b"),
            ])

        return PCellSpec(
            name=f"ParallelQuarterTile_{'open' if self.open_end else 'closed'}",
            traces=traces,
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "quarter_parallel", "open_end": self.open_end},
        )


class DifferentialTapTile(PCell):
    """Left-half differential loop motif with an M1 North center-tap breakout for 2x1 tapped chokes."""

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

        edge_margin = max(2.0, s)
        x_in = cw - 0.5 * w - edge_margin
        x_out = 0.5 * w + edge_margin
        y_b = 0.5 * w + edge_margin
        y_t = ch - 0.5 * w - edge_margin

        trace = TracePath(
            points=((x_in, 0.0), (x_in, y_b), (x_out, y_b), (x_out, y_t), (cw, y_t)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="half",
            bend_style=self.bend_style,
        )
        ct_tap = TracePath(
            points=((x_in, y_t), (x_in, ch)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="half",
            bend_style="manhattan",
        )
        vspec = stackup.get_via(stackup.default_via)
        vias = [max_via_array(center=(x_in, y_t), trace_width_um=w, via_spec=vspec, net_name="half")]
        ports = [
            Port(name="P", side="S", xy=(x_in, 0.0), layer=stackup.primary_layer, width_um=w, angle_deg=270.0, role="signal", net_name="half"),
            Port(name="ABUT_E", side="E", xy=(cw, y_t), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="half"),
            Port(name="CT", side="N", xy=(x_in, ch), layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="tap", net_name="half"),
        ]
        return PCellSpec(
            name=f"DifferentialTapTile_{self.bend_style}",
            traces=[trace, ct_tap],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "differential_tap_half"},
        )


class BroadsideTapQuarterTile(PCell):
    """2-layer broadside quarter-turn motif with an M1 South center tap for 2x2 tapped transformers."""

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

        edge_margin = max(2.0, s)
        r = cw - (0.5 * w + edge_margin)
        px = cw - r
        py = ch - r

        p_n = (px, ch)
        p_e = (cw, py)
        corner = (px, py)

        pri_arc = TracePath(points=(p_n, corner, p_e), width_um=w, layer=stackup.primary_layer, net_name="pri", bend_style=self.bend_style)
        sec_arc = TracePath(points=(p_n, corner, p_e), width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style=self.bend_style)
        sec_ct = TracePath(points=(corner, (px, 0.0)), width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style="manhattan")

        ports = [
            Port(name="PRI_N", side="N", xy=p_n, layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="pri"),
            Port(name="PRI_E", side="E", xy=p_e, layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="pri"),
            Port(name="SEC_N", side="N", xy=p_n, layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="sec"),
            Port(name="SEC_E", side="E", xy=p_e, layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="sec"),
            Port(name="CT", side="S", xy=(px, 0.0), layer=stackup.secondary_layer, width_um=w, angle_deg=270.0, role="tap", net_name="sec"),
        ]
        return PCellSpec(
            name=f"BroadsideTapQuarterTile_{self.bend_style}",
            traces=[pri_arc, sec_arc, sec_ct],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "quarter_broadside_tapped"},
        )


class CoupledMeanderQuarterTile(PCell):
    """2-layer broadside-coupled meandered 90-degree quarter-turn motif for 2x2 high-L transformers."""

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

        edge_margin = max(2.0, s)
        r = cw - (0.5 * w + edge_margin)
        px = cw - r
        py = ch - r

        p_n = (px, ch)
        p_e = (cw, py)
        pts = (
            p_n,
            (px, 0.55 * ch),
            (0.55 * cw, 0.55 * ch),
            (0.55 * cw, py),
            p_e,
        )
        pri = TracePath(points=pts, width_um=w, layer=stackup.primary_layer, net_name="pri", bend_style=self.bend_style)
        sec = TracePath(points=pts, width_um=w, layer=stackup.secondary_layer, net_name="sec", bend_style=self.bend_style)
        ports = [
            Port(name="PRI_N", side="N", xy=p_n, layer=stackup.primary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="pri"),
            Port(name="PRI_E", side="E", xy=p_e, layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="pri"),
            Port(name="SEC_N", side="N", xy=p_n, layer=stackup.secondary_layer, width_um=w, angle_deg=90.0, role="abut", net_name="sec"),
            Port(name="SEC_E", side="E", xy=p_e, layer=stackup.secondary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="sec"),
        ]
        return PCellSpec(
            name=f"CoupledMeanderQuarterTile_{self.bend_style}",
            traces=[pri, sec],
            vias=[],
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "quarter_broadside_meander"},
        )


class DualLayerModeTile(PCell):
    """Broadside (W) to coplanar edge-coupled (E) mode-converter tile; 2x1 mirror forms a balanced line."""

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

        cy = 0.5 * ch
        y_top = cy + 0.8 * pitch
        y_bot = cy - 0.8 * pitch
        x_mid = 0.5 * cw

        pri = TracePath(
            points=((0.0, cy), (0.35 * cw, cy), (0.55 * cw, y_top), (cw, y_top)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="pri",
            bend_style=self.bend_style,
        )
        sec_m1 = TracePath(
            points=((0.0, cy), (x_mid, cy), (x_mid, y_bot)),
            width_um=w,
            layer=stackup.secondary_layer,
            net_name="sec",
            bend_style="manhattan",
        )
        sec_m2 = TracePath(
            points=((x_mid, y_bot), (cw, y_bot)),
            width_um=w,
            layer=stackup.primary_layer,
            net_name="sec",
            bend_style="manhattan",
        )
        vspec = stackup.get_via(stackup.default_via)
        vias = [max_via_array((x_mid, y_bot), w, vspec, net_name="sec")]
        ports = [
            Port(name="PRI_W", side="W", xy=(0.0, cy), layer=stackup.primary_layer, width_um=w, angle_deg=180.0, role="abut", net_name="pri"),
            Port(name="SEC_W", side="W", xy=(0.0, cy), layer=stackup.secondary_layer, width_um=w, angle_deg=180.0, role="abut", net_name="sec"),
            Port(name="PRI_E", side="E", xy=(cw, y_top), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="pri"),
            Port(name="SEC_E", side="E", xy=(cw, y_bot), layer=stackup.primary_layer, width_um=w, angle_deg=0.0, role="abut", net_name="sec"),
        ]
        return PCellSpec(
            name=f"DualLayerModeTile_{self.bend_style}",
            traces=[pri, sec_m1, sec_m2],
            vias=vias,
            ports=ports,
            cell_size_um=(cw, ch),
            metadata={"motif": "broadside_to_edge_mode_tile"},
        )
