"""Parametric vector PCell and abuttable topology library for 1-2 layer inductors & transformers."""

from .compose import AbutmentComposer, TilePlacement
from .drc import VerificationReport, verify_pcell
from .geometry import PCellSpec, Port, TracePath, ViaArray, max_via_array
from .gerber import GerberBundle, write_spec_gerber
from .lvs import LVSReport, verify_lvs
from .pcell import PCell, plot_spec, spec_to_gdstk, write_spec_gds
from .physics import (
    PiModelParams,
    TransformerModelParams,
    extract_pi_model,
    extract_transformer_model,
    sweep_sparameters,
    sweep_transformer_sparameters,
)
from .rules import generate_klayout_drc_deck, write_klayout_drc_deck
from .spice import classify_topology_kind, generate_spice_subckt, write_spice_subckt
from .stackup import (
    GENERIC_2L_10U_1U,
    IHP_SG13G2_THICK,
    PCB_FR4_2L,
    PCB_ROGERS_RO4350B,
    LayerSpec,
    Stackup,
    SubstrateSpec,
    ViaSpec,
)

__all__ = [
    "AbutmentComposer",
    "GENERIC_2L_10U_1U",
    "GerberBundle",
    "IHP_SG13G2_THICK",
    "LVSReport",
    "LayerSpec",
    "PCB_FR4_2L",
    "PCB_ROGERS_RO4350B",
    "PCell",
    "PCellSpec",
    "PiModelParams",
    "Port",
    "Stackup",
    "SubstrateSpec",
    "TilePlacement",
    "TracePath",
    "TransformerModelParams",
    "VerificationReport",
    "ViaArray",
    "ViaSpec",
    "classify_topology_kind",
    "extract_pi_model",
    "extract_transformer_model",
    "generate_klayout_drc_deck",
    "generate_spice_subckt",
    "max_via_array",
    "plot_spec",
    "spec_to_gdstk",
    "sweep_sparameters",
    "sweep_transformer_sparameters",
    "verify_lvs",
    "verify_pcell",
    "write_klayout_drc_deck",
    "write_spec_gds",
    "write_spec_gerber",
    "write_spice_subckt",
]
