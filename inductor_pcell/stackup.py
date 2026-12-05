"""Stackup and design-rule presets for 1-2 layer inductor/transformer PCells."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Tuple


@dataclass(frozen=True)
class LayerSpec:
    """Physical and DRC specification for a single metal routing layer."""

    name: str
    gds_layer: int
    gds_datatype: int
    thickness_um: float
    z_bottom_um: float
    min_width_um: float
    min_space_um: float
    sheet_ohm_per_sq: float

    @property
    def gds_pair(self) -> Tuple[int, int]:
        return (self.gds_layer, self.gds_datatype)


@dataclass(frozen=True)
class ViaSpec:
    """Physical and DRC specification for a via layer connecting two metals."""

    name: str
    gds_layer: int
    gds_datatype: int
    bottom_layer: str
    top_layer: str
    width_um: float
    space_um: float
    enclosure_um: float

    @property
    def gds_pair(self) -> Tuple[int, int]:
        return (self.gds_layer, self.gds_datatype)


@dataclass(frozen=True)
class Stackup:
    """Two-layer thick-metal stackup configuration."""

    name: str
    layers: Dict[str, LayerSpec]
    vias: Dict[str, ViaSpec]
    default_width_um: float
    default_space_um: float
    default_cell_size_um: Tuple[float, float] = (100.0, 100.0)
    primary_layer: str = "M2"
    secondary_layer: str = "M1"
    default_via: str = "VIA12"

    def get_layer(self, name: str) -> LayerSpec:
        """Resolve logical ('M1'/'M2') or native PDK layer name."""
        if name in self.layers:
            return self.layers[name]
        if name == "M2" and self.primary_layer in self.layers:
            return self.layers[self.primary_layer]
        if name == "M1" and self.secondary_layer in self.layers:
            return self.layers[self.secondary_layer]
        raise KeyError(f"Unknown layer '{name}' in stackup '{self.name}'")

    def get_via(self, name: str | None = None) -> ViaSpec:
        key = self.default_via if name is None else name
        if key not in self.vias:
            raise KeyError(f"Unknown via '{key}' in stackup '{self.name}'")
        return self.vias[key]


GENERIC_2L_10U_1U = Stackup(
    name="GENERIC_2L_10U_1U",
    layers={
        "M1": LayerSpec(
            name="M1",
            gds_layer=10,
            gds_datatype=0,
            thickness_um=2.0,
            z_bottom_um=8.0,
            min_width_um=10.0,
            min_space_um=1.0,
            sheet_ohm_per_sq=0.015,
        ),
        "M2": LayerSpec(
            name="M2",
            gds_layer=20,
            gds_datatype=0,
            thickness_um=3.0,
            z_bottom_um=12.0,
            min_width_um=10.0,
            min_space_um=1.0,
            sheet_ohm_per_sq=0.010,
        ),
    },
    vias={
        "VIA12": ViaSpec(
            name="VIA12",
            gds_layer=15,
            gds_datatype=0,
            bottom_layer="M1",
            top_layer="M2",
            width_um=2.0,
            space_um=2.0,
            enclosure_um=1.0,
        )
    },
    default_width_um=10.0,
    default_space_um=1.0,
    default_cell_size_um=(100.0, 100.0),
    primary_layer="M2",
    secondary_layer="M1",
    default_via="VIA12",
)


IHP_SG13G2_THICK = Stackup(
    name="IHP_SG13G2_THICK",
    layers={
        "TopMetal1": LayerSpec(
            name="TopMetal1",
            gds_layer=126,
            gds_datatype=0,
            thickness_um=2.0,
            z_bottom_um=7.43,
            min_width_um=1.64,
            min_space_um=1.64,
            sheet_ohm_per_sq=0.018,
        ),
        "TopMetal2": LayerSpec(
            name="TopMetal2",
            gds_layer=134,
            gds_datatype=0,
            thickness_um=3.0,
            z_bottom_um=12.23,
            min_width_um=2.0,
            min_space_um=2.0,
            sheet_ohm_per_sq=0.011,
        ),
    },
    vias={
        "TopVia2": ViaSpec(
            name="TopVia2",
            gds_layer=133,
            gds_datatype=0,
            bottom_layer="TopMetal1",
            top_layer="TopMetal2",
            width_um=0.9,
            space_um=1.06,
            enclosure_um=0.5,
        )
    },
    default_width_um=10.0,
    default_space_um=2.0,
    default_cell_size_um=(100.0, 100.0),
    primary_layer="TopMetal2",
    secondary_layer="TopMetal1",
    default_via="TopVia2",
)
