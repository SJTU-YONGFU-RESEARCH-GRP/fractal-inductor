"""Base PCell class with GDSII export (gdstk) and matplotlib preview."""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Optional
import gdstk

from .drc import VerificationReport, verify_pcell
from .geometry import PCellSpec
from .stackup import GENERIC_2L_10U_1U, Stackup


class PCell(ABC):
    """Abstract base class for parametric vector inductor/transformer PCells."""

    @abstractmethod
    def build(self, stackup: Stackup = GENERIC_2L_10U_1U) -> PCellSpec:
        """Build the vector geometry, vias, and ports for the given stackup."""

    def verify(self, stackup: Stackup = GENERIC_2L_10U_1U) -> VerificationReport:
        return verify_pcell(self.build(stackup), stackup)

    def to_gdstk(self, stackup: Stackup = GENERIC_2L_10U_1U, cell_name: Optional[str] = None) -> gdstk.Cell:
        spec = self.build(stackup)
        return spec_to_gdstk(spec, stackup, cell_name=cell_name)

    def write_gds(self, path: str | Path, stackup: Stackup = GENERIC_2L_10U_1U) -> Path:
        spec = self.build(stackup)
        return write_spec_gds(spec, stackup, path)

    def write_gerber(self, out_dir: str | Path, stackup: Stackup = GENERIC_2L_10U_1U):
        from .gerber import write_spec_gerber

        spec = self.build(stackup)
        return write_spec_gerber(spec, stackup, out_dir)

    def plot(self, stackup: Stackup = GENERIC_2L_10U_1U, ax=None, title: Optional[str] = None):
        spec = self.build(stackup)
        return plot_spec(spec, stackup, ax=ax, title=title)


def spec_to_gdstk(
    spec: PCellSpec,
    stackup: Stackup = GENERIC_2L_10U_1U,
    cell_name: Optional[str] = None,
) -> gdstk.Cell:
    """Convert a PCellSpec into a gdstk.Cell with boundary and port labels."""
    cell = gdstk.Cell(cell_name or spec.name)

    for trace in spec.traces:
        lspec = stackup.get_layer(trace.layer)
        for poly in trace.to_polygons(lspec.gds_layer, lspec.gds_datatype):
            cell.add(poly)

    for via in spec.vias:
        vspec = stackup.get_via(via.via_name)
        bot_l = stackup.get_layer(vspec.bottom_layer)
        top_l = stackup.get_layer(vspec.top_layer)
        via_polys, bot_pads, top_pads = via.to_polygons(
            vspec.gds_pair,
            bot_l.gds_pair,
            top_l.gds_pair,
            vspec.width_um,
            vspec.space_um,
            vspec.enclosure_um,
        )
        for p in via_polys + bot_pads + top_pads:
            cell.add(p)

    # Boundary outline on layer 255/0 for visual reference
    w, h = spec.cell_size_um
    border_w = max(0.2, 0.002 * min(w, h))
    cell.add(
        gdstk.FlexPath([(0, 0), (w, 0), (w, h), (0, h), (0, 0)], border_w, layer=255, datatype=0)
    )

    for port in spec.ports:
        lspec = stackup.get_layer(port.layer)
        cell.add(gdstk.Label(port.name, port.xy, layer=lspec.gds_layer, texttype=10))

    return cell


def write_spec_gds(
    spec: PCellSpec,
    stackup: Stackup,
    path: str | Path,
) -> Path:
    """Write a PCellSpec to a GDSII file."""
    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    lib = gdstk.Library()
    lib.add(spec_to_gdstk(spec, stackup))
    lib.write_gds(str(out_path))
    return out_path


def plot_spec(
    spec: PCellSpec,
    stackup: Stackup = GENERIC_2L_10U_1U,
    ax=None,
    title: Optional[str] = None,
):
    """Render a multi-layer matplotlib preview of a PCellSpec."""
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon as MplPolygon

    if ax is None:
        _, ax = plt.subplots(figsize=(5, 5))

    layer_colors = {
        stackup.secondary_layer: ("#1f77b4", 0.55),
        stackup.primary_layer: ("#d62728", 0.65),
    }

    for trace in spec.traces:
        lspec = stackup.get_layer(trace.layer)
        color, alpha = layer_colors.get(lspec.name, ("#2ca02c", 0.6))
        for poly in trace.to_polygons(lspec.gds_layer, lspec.gds_datatype):
            ax.add_patch(
                MplPolygon(poly.points, closed=True, facecolor=color, edgecolor="black", linewidth=0.6, alpha=alpha)
            )

    for via in spec.vias:
        vspec = stackup.get_via(via.via_name)
        bot_l = stackup.get_layer(vspec.bottom_layer)
        top_l = stackup.get_layer(vspec.top_layer)
        via_polys, bot_pads, top_pads = via.to_polygons(
            vspec.gds_pair,
            bot_l.gds_pair,
            top_l.gds_pair,
            vspec.width_um,
            vspec.space_um,
            vspec.enclosure_um,
        )
        for p in bot_pads:
            ax.add_patch(MplPolygon(p.points, closed=True, facecolor="#1f77b4", edgecolor="black", linewidth=0.5, alpha=0.5))
        for p in top_pads:
            ax.add_patch(MplPolygon(p.points, closed=True, facecolor="#d62728", edgecolor="black", linewidth=0.5, alpha=0.5))
        for p in via_polys:
            ax.add_patch(MplPolygon(p.points, closed=True, facecolor="#ffbf00", edgecolor="black", linewidth=0.4, alpha=0.9))

    for port in spec.ports:
        marker = "o" if port.role in ("signal", "tap") else "s"
        pcolor = "#2ca02c" if port.role in ("signal", "tap") else "#9467bd"
        ax.plot(port.xy[0], port.xy[1], marker=marker, color=pcolor, markersize=6)
        ax.annotate(port.name, port.xy, textcoords="offset points", xytext=(4, 4), fontsize=7)

    w, h = spec.cell_size_um
    ax.set_xlim(-5, w + 5)
    ax.set_ylim(-5, h + 5)
    ax.set_aspect("equal")
    ax.grid(True, linestyle=":", alpha=0.4)
    ax.set_xlabel("x (um)")
    ax.set_ylabel("y (um)")
    ax.set_title(title or spec.name)
    return ax
