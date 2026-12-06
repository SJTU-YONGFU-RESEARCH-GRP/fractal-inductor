"""Vector geometry primitives for non-pixelated inductor/transformer PCells."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Literal, Optional, Tuple
import math
import gdstk

Point2D = Tuple[float, float]
BendStyle = Literal["manhattan", "octagonal"]
PortSide = Literal["N", "S", "E", "W", "INTERNAL"]
PortRole = Literal["signal", "tap", "abut", "stub"]


def discrete_edge_slots(
    cell_span_um: float = 1000.0,
    width_um: float = 10.0,
    space_um: float = 1.0,
    margin_um: Optional[float] = None,
) -> List[float]:
    """Return canonical discrete edge-port offsets (um) for plug-and-play tile abutment."""
    margin = max(2.0, space_um) if margin_um is None else margin_um
    pitch = width_um + space_um
    center = 0.5 * cell_span_um
    max_offset = 0.5 * cell_span_um - 0.5 * width_um - margin
    slots = [center]
    k = 1
    while k * pitch <= max_offset + 1e-6:
        slots.append(round(center - k * pitch, 6))
        slots.append(round(center + k * pitch, 6))
        k += 1
    return sorted(slots)


def chamfer_polyline(points: Tuple[Point2D, ...], chamfer_um: float) -> Tuple[Point2D, ...]:
    """Convert sharp corners of a polyline into 45-degree chamfered corners."""
    if len(points) < 3 or chamfer_um <= 0:
        return points

    out: List[Point2D] = [points[0]]
    for i in range(1, len(points) - 1):
        p_prev = points[i - 1]
        p_curr = points[i]
        p_next = points[i + 1]

        v1x, v1y = p_curr[0] - p_prev[0], p_curr[1] - p_prev[1]
        v2x, v2y = p_next[0] - p_curr[0], p_next[1] - p_curr[1]
        l1 = math.hypot(v1x, v1y)
        l2 = math.hypot(v2x, v2y)
        if l1 < 1e-6 or l2 < 1e-6:
            out.append(p_curr)
            continue

        # Check if segments are collinear
        cross = (v1x * v2y - v1y * v2x) / (l1 * l2)
        if abs(cross) < 1e-4:
            out.append(p_curr)
            continue

        d = min(chamfer_um, 0.4 * l1, 0.4 * l2)
        p_in = (p_curr[0] - d * (v1x / l1), p_curr[1] - d * (v1y / l1))
        p_out = (p_curr[0] + d * (v2x / l2), p_curr[1] + d * (v2y / l2))
        out.append(p_in)
        out.append(p_out)

    out.append(points[-1])
    return tuple(out)


@dataclass(frozen=True)
class TracePath:
    """Continuous centerline trace on a single metal layer."""

    points: Tuple[Point2D, ...]
    width_um: float
    layer: str
    net_name: str = "net0"
    bend_style: BendStyle = "manhattan"
    chamfer_um: Optional[float] = None

    def resolved_points(self) -> Tuple[Point2D, ...]:
        if self.bend_style == "octagonal":
            c = self.chamfer_um if self.chamfer_um is not None else 0.75 * self.width_um
            return chamfer_polyline(self.points, c)
        return self.points

    def to_polygons(self, gds_layer: int, gds_datatype: int) -> List[gdstk.Polygon]:
        pts = self.resolved_points()
        if len(pts) < 2:
            return []
        fp = gdstk.FlexPath(
            pts,
            self.width_um,
            joins="bevel" if self.bend_style == "octagonal" else "miter",
            ends="flush",
            layer=gds_layer,
            datatype=gds_datatype,
        )
        return fp.to_polygons()

    def segment_polygons(self, gds_layer: int, gds_datatype: int) -> List[gdstk.Polygon]:
        """Return individual straight segment polygons for fine-grained DRC."""
        pts = self.resolved_points()
        polys: List[gdstk.Polygon] = []
        for i in range(len(pts) - 1):
            p0, p1 = pts[i], pts[i + 1]
            if math.hypot(p1[0] - p0[0], p1[1] - p0[1]) < 1e-6:
                continue
            fp = gdstk.FlexPath(
                [p0, p1],
                self.width_um,
                ends="flush",
                layer=gds_layer,
                datatype=gds_datatype,
            )
            polys.extend(fp.to_polygons())
        return polys


@dataclass(frozen=True)
class ViaArray:
    """Array of vias connecting bottom and top metal layers with landing pads."""

    center: Point2D
    via_name: Optional[str] = None
    rows: int = 2
    cols: int = 2
    net_name: str = "net0"
    min_pad_size_um: Optional[Tuple[float, float]] = None
    edge_aligned: bool = True

    def _effective_pitches(
        self, via_width: float, via_space: float, enclosure: float
    ) -> Tuple[float, float]:
        base_pitch = via_width + via_space
        if not self.edge_aligned or self.min_pad_size_um is None:
            return base_pitch, base_pitch
        pw, ph = self.min_pad_size_um
        px = (
            max(base_pitch, (pw - 2.0 * enclosure - via_width) / (self.cols - 1))
            if self.cols > 1
            else base_pitch
        )
        py = (
            max(base_pitch, (ph - 2.0 * enclosure - via_width) / (self.rows - 1))
            if self.rows > 1
            else base_pitch
        )
        return px, py

    def pad_size_um(self, via_width: float, via_space: float, enclosure: float) -> Tuple[float, float]:
        px, py = self._effective_pitches(via_width, via_space, enclosure)
        w = self.cols * via_width + max(0, self.cols - 1) * (px - via_width) + 2.0 * enclosure
        h = self.rows * via_width + max(0, self.rows - 1) * (py - via_width) + 2.0 * enclosure
        if self.min_pad_size_um is not None:
            w = max(w, self.min_pad_size_um[0])
            h = max(h, self.min_pad_size_um[1])
        return (w, h)

    def to_polygons(
        self,
        via_layer: Tuple[int, int],
        bot_layer: Tuple[int, int],
        top_layer: Tuple[int, int],
        via_width: float,
        via_space: float,
        enclosure: float,
    ) -> Tuple[List[gdstk.Polygon], List[gdstk.Polygon], List[gdstk.Polygon]]:
        cx, cy = self.center
        px, py = self._effective_pitches(via_width, via_space, enclosure)
        x0 = cx - 0.5 * (self.cols - 1) * px
        y0 = cy - 0.5 * (self.rows - 1) * py

        via_polys: List[gdstk.Polygon] = []
        for r in range(self.rows):
            for c in range(self.cols):
                vx = x0 + c * px
                vy = y0 + r * py
                via_polys.append(
                    gdstk.rectangle(
                        (vx - 0.5 * via_width, vy - 0.5 * via_width),
                        (vx + 0.5 * via_width, vy + 0.5 * via_width),
                        layer=via_layer[0],
                        datatype=via_layer[1],
                    )
                )

        pw, ph = self.pad_size_um(via_width, via_space, enclosure)
        bot_pad = [
            gdstk.rectangle(
                (cx - 0.5 * pw, cy - 0.5 * ph),
                (cx + 0.5 * pw, cy + 0.5 * ph),
                layer=bot_layer[0],
                datatype=bot_layer[1],
            )
        ]
        top_pad = [
            gdstk.rectangle(
                (cx - 0.5 * pw, cy - 0.5 * ph),
                (cx + 0.5 * pw, cy + 0.5 * ph),
                layer=top_layer[0],
                datatype=top_layer[1],
            )
        ]
        return via_polys, bot_pad, top_pad


def max_via_array(
    center: Point2D,
    trace_width_um: float,
    via_spec: "ViaSpec",
    net_name: str = "net0",
    length_um: Optional[float] = None,
) -> ViaArray:
    """Return the densest edge-aligned ViaArray filling the trace width (minimizing skin-effect & via ESR)."""
    target_len = length_um if length_um is not None else trace_width_um
    avail_y = trace_width_um - 2.0 * via_spec.enclosure_um
    avail_x = target_len - 2.0 * via_spec.enclosure_um
    pitch = via_spec.width_um + via_spec.space_um
    rows = max(1, int((avail_y + via_spec.space_um + 1e-6) // pitch))
    cols = max(1, int((avail_x + via_spec.space_um + 1e-6) // pitch))
    return ViaArray(
        center=center,
        via_name=via_spec.name,
        rows=rows,
        cols=cols,
        net_name=net_name,
        min_pad_size_um=(target_len, trace_width_um),
        edge_aligned=True,
    )


@dataclass(frozen=True)
class Port:
    """Typed electrical/abutment port on a PCell."""

    name: str
    side: PortSide
    xy: Point2D
    layer: str
    width_um: float
    angle_deg: float = 0.0
    role: PortRole = "signal"
    net_name: str = "net0"


@dataclass
class PCellSpec:
    """Complete vector + port specification returned by a PCell."""

    name: str
    traces: List[TracePath] = field(default_factory=list)
    vias: List[ViaArray] = field(default_factory=list)
    ports: List[Port] = field(default_factory=list)
    cell_size_um: Tuple[float, float] = (1000.0, 1000.0)
    metadata: Dict[str, Any] = field(default_factory=dict)
