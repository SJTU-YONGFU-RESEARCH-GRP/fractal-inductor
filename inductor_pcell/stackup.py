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
class SubstrateSpec:
    """Dielectric and substrate parameters for analytical pi-model and 3D EM simulation."""

    kind: str = "silicon"
    substrate_thickness_um: float = 40.0
    substrate_eps_r: float = 11.9
    substrate_sigma_s_per_m: float = 10.0
    substrate_loss_tangent: float = 0.0
    dielectric_eps_r: float = 4.0
    dielectric_loss_tangent: float = 0.0
    has_bottom_ground: bool = True
    via_resistance_ohm: float = 0.08


@dataclass(frozen=True)
class Stackup:
    """Two-layer thick-metal or 2-layer PCB stackup configuration."""

    name: str
    layers: Dict[str, LayerSpec]
    vias: Dict[str, ViaSpec]
    default_width_um: float
    default_space_um: float
    default_cell_size_um: Tuple[float, float] = (1000.0, 1000.0)
    primary_layer: str = "M2"
    secondary_layer: str = "M1"
    default_via: str = "VIA12"
    substrate: SubstrateSpec = SubstrateSpec()

    @property
    def default_edge_margin_um(self) -> float:
        """Recommended clearance between outer trace edges and cell boundary."""
        return max(2.0, self.default_space_um)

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
    default_width_um=25.0,
    default_space_um=5.0,
    default_cell_size_um=(1000.0, 1000.0),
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
    default_width_um=25.0,
    default_space_um=5.0,
    default_cell_size_um=(1000.0, 1000.0),
    primary_layer="TopMetal2",
    secondary_layer="TopMetal1",
    default_via="TopVia2",
    substrate=SubstrateSpec(
        kind="silicon",
        substrate_thickness_um=40.0,
        substrate_eps_r=11.9,
        substrate_sigma_s_per_m=2.0,
        dielectric_eps_r=4.1,
        dielectric_loss_tangent=0.0,
        has_bottom_ground=True,
        via_resistance_ohm=0.08,
    ),
)


PCB_FR4_2L = Stackup(
    name="PCB_FR4_2L",
    layers={
        "B_Cu": LayerSpec(
            name="B_Cu",
            gds_layer=10,
            gds_datatype=0,
            thickness_um=35.0,
            z_bottom_um=0.0,
            min_width_um=150.0,
            min_space_um=150.0,
            sheet_ohm_per_sq=0.0005,
        ),
        "F_Cu": LayerSpec(
            name="F_Cu",
            gds_layer=20,
            gds_datatype=0,
            thickness_um=35.0,
            z_bottom_um=835.0,  # 35 um B_Cu + 800 um FR4 core
            min_width_um=150.0,
            min_space_um=150.0,
            sheet_ohm_per_sq=0.0005,
        ),
    },
    vias={
        "PTH": ViaSpec(
            name="PTH",
            gds_layer=15,
            gds_datatype=0,
            bottom_layer="B_Cu",
            top_layer="F_Cu",
            width_um=300.0,
            space_um=300.0,
            enclosure_um=150.0,
        )
    },
    default_width_um=2000.0,
    default_space_um=1000.0,
    default_cell_size_um=(100000.0, 100000.0),
    primary_layer="F_Cu",
    secondary_layer="B_Cu",
    default_via="PTH",
    substrate=SubstrateSpec(
        kind="pcb_fr4",
        substrate_thickness_um=800.0,
        substrate_eps_r=4.4,
        substrate_sigma_s_per_m=0.0,
        substrate_loss_tangent=0.02,
        dielectric_eps_r=4.4,
        dielectric_loss_tangent=0.02,
        has_bottom_ground=False,
        via_resistance_ohm=0.002,
    ),
)


PCB_ROGERS_RO4350B = Stackup(
    name="PCB_ROGERS_RO4350B",
    layers={
        "B_Cu": LayerSpec(
            name="B_Cu",
            gds_layer=10,
            gds_datatype=0,
            thickness_um=35.0,
            z_bottom_um=0.0,
            min_width_um=100.0,
            min_space_um=100.0,
            sheet_ohm_per_sq=0.0005,
        ),
        "F_Cu": LayerSpec(
            name="F_Cu",
            gds_layer=20,
            gds_datatype=0,
            thickness_um=35.0,
            z_bottom_um=543.0,  # 35 um B_Cu + 508 um (20 mil) RO4350B core
            min_width_um=100.0,
            min_space_um=100.0,
            sheet_ohm_per_sq=0.0005,
        ),
    },
    vias={
        "PTH": ViaSpec(
            name="PTH",
            gds_layer=15,
            gds_datatype=0,
            bottom_layer="B_Cu",
            top_layer="F_Cu",
            width_um=200.0,
            space_um=200.0,
            enclosure_um=100.0,
        )
    },
    default_width_um=2000.0,
    default_space_um=1000.0,
    default_cell_size_um=(100000.0, 100000.0),
    primary_layer="F_Cu",
    secondary_layer="B_Cu",
    default_via="PTH",
    substrate=SubstrateSpec(
        kind="pcb_rogers",
        substrate_thickness_um=508.0,
        substrate_eps_r=3.48,
        substrate_sigma_s_per_m=0.0,
        substrate_loss_tangent=0.0037,
        dielectric_eps_r=3.48,
        dielectric_loss_tangent=0.0037,
        has_bottom_ground=False,
        via_resistance_ohm=0.002,
    ),
)
