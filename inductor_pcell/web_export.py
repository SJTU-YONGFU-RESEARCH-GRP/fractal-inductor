"""Export the PCell catalog (vector polygons, DRC/LVS status, GDS files) to websites/data/."""

from __future__ import annotations

import argparse
from dataclasses import asdict
import json
from pathlib import Path
import tempfile
from typing import Any, Dict, List, Tuple
import zipfile

from .catalog import (
    AsymmetricTransformer,
    AsymmetricTransformer_2to3,
    BalancedTwinSpiral,
    Broadside2TurnTransformer,
    Broadside2to1CenterTapped,
    BroadsideCenterTappedTransformer,
    BroadsideDualSpiralTransformer,
    BroadsideGuanellaBalun,
    BroadsideMeanderTransformer,
    BroadsideStackedTransformer,
    BroadsideTapQuarterTile,
    CenterTapped3TurnSpiral,
    CommonModeChoke_2L,
    CompactCoplanarBalun,
    CoupledHairpinResonator,
    CoupledMeanderQuarterTile,
    CoupledSegmentTile,
    CoupledSplitRingResonator,
    CrossCoupledQuadTile,
    CrossoverBridgeTile,
    DifferentialTapTile,
    DiffStackedInductor,
    DiffSym2T_CT,
    DiffMeanderChoke_CT,
    Differential3TurnOctagonal,
    DifferentialSymmetricInductor,
    DifferentialTaperedInductor,
    DifferentialTaperedSpiral_2T,
    DualBandNestedInductor,
    DualModeReconfigurableCoil,
    DualCTBroadsideBalun,
    DualLayerFigure8Inductor,
    DualLayerModeTile,
    DualLayerSolenoidInductor,
    EdgeBroadsideHybridTransformer,
    Figure8BroadsideTransformer,
    Figure8DifferentialInductor,
    FoldedDipoleSpiral,
    FractalMeanderTile,
    FractalTurnTile,
    Hybrid90BranchCoupler,
    HybridSeriesParallelInductor,
    InterdigitalCoupler,
    InterleavedDiffTransformer_CT,
    InterleavedMarchandBalun,
    InterleavedQuarterTile,
    InterleavedTransformer,
    InterleavedTransformer_2T,
    LangeCoupler,
    LangeInterleavedCoupler,
    MeanderBroadsideTile,
    MeanderedDiffTile,
    MeanderedSerpentineInductor,
    MultiPortCoupledArray,
    MultiTurnStackedSolenoid,
    OctagonalTaperedSpiral,
    ParallelDoubleLoopInductor,
    ParallelFigure8Inductor,
    ParallelQuarterTile,
    ParallelStackedInductor,
    PlanarEdgeCoupler_90,
    PlanarMarchandBalun,
    PlanarTopMetalTransformer,
    Quadrature4PortCoupler90,
    QuadrupoleFigure8Inductor,
    RatRace180Hybrid,
    Ruthroff1to4Balun,
    QuarterBroadsideTile,
    QuarterSpiralTile,
    SerpentineMeanderTile,
    SingleLayerSpiral,
    SlowWaveStubTile,
    StackedAutotransformer,
    StackedDiffSymInductor,
    StackedDualBandInductor,
    StackedHairpinFilter,
    StackedQuarterTile,
    StackedSeriesAidingTapped,
    StackedSpiral_1Lx2,
    StackedSpiralInductor,
    StackedStepUpTransformer,
    StackedTaperedSpiral,
    StepDownTransformer_2to1,
    StepUpTransformer_1to3,
    Symmetric3PortSplitter,
    Symmetric3Turn_CT,
    SymmetricHalfTurnTile,
    TapJunctionTile,
    TaperedBroadsideTransformer,
    TappedQuarterTile,
    Trifilar3WindingTransformer,
    TwinLoopTile,
    WilkinsonMeanderDivider,
)
from .compose import AbutmentComposer, TilePlacement
from .em_openems import OpenEMSResult, fit_pi_model_to_openems, fit_transformer_model_to_openems
from .gerber import write_spec_gerber
from .pcell import PCell
from .physics import (
    extract_pi_model,
    extract_transformer_model,
    sweep_sparameters,
    sweep_transformer_sparameters,
)
from .rules import write_klayout_drc_deck
from .spice import classify_topology_kind, generate_spice_subckt, write_spice_subckt
from .stackup import (
    GENERIC_2L_10U_1U,
    IHP_SG13G2_THICK,
    PCB_FR4_2L,
    PCB_ROGERS_RO4350B,
    Stackup,
)


def _catalog_entries() -> List[Tuple[str, str, str, str, PCell]]:
    half_tile = SymmetricHalfTurnTile()
    sym_2x1 = AbutmentComposer(
        "Abutted_2x1_SymInductor",
        [
            TilePlacement(half_tile, row=0, col=0, rot_deg=0),
            TilePlacement(half_tile, row=0, col=1, mirror_x=True),
        ],
    )

    tap_half_tile = DifferentialTapTile()
    sym_tapped_2x1 = AbutmentComposer(
        "Abutted_2x1_DiffTappedChoke",
        [
            TilePlacement(tap_half_tile, row=0, col=0, rot_deg=0),
            TilePlacement(half_tile, row=0, col=1, mirror_x=True),
        ],
    )

    q_closed = QuarterSpiralTile(turns=1, open_end=False)
    q_open = QuarterSpiralTile(turns=1, open_end=True)
    spiral_2x2 = AbutmentComposer(
        "Abutted_2x2_Spiral",
        [
            TilePlacement(q_open, row=0, col=0, rot_deg=0),
            TilePlacement(q_closed, row=0, col=1, rot_deg=90),
            TilePlacement(q_closed, row=1, col=1, rot_deg=180),
            TilePlacement(q_closed, row=1, col=0, rot_deg=270),
        ],
    )

    coupled_3x1 = AbutmentComposer(
        "Abutted_3x1_CoupledLine",
        [
            TilePlacement(CoupledSegmentTile(), row=0, col=0),
            TilePlacement(CoupledSegmentTile(), row=0, col=1),
            TilePlacement(CoupledSegmentTile(), row=0, col=2),
        ],
    )

    meander_coupler_2x1 = AbutmentComposer(
        "Abutted_2x1_MeanderCoupler",
        [
            TilePlacement(MeanderBroadsideTile(), row=0, col=0),
            TilePlacement(MeanderBroadsideTile(), row=0, col=1),
        ],
    )

    qb_closed = QuarterBroadsideTile(open_end=False)
    qb_open = QuarterBroadsideTile(open_end=True)
    xfmr_2x2 = AbutmentComposer(
        "Abutted_2x2_BroadsideTransformer",
        [
            TilePlacement(qb_open, row=0, col=0, rot_deg=0),
            TilePlacement(qb_closed, row=0, col=1, rot_deg=90),
            TilePlacement(qb_closed, row=1, col=1, rot_deg=180),
            TilePlacement(qb_closed, row=1, col=0, rot_deg=270),
        ],
    )

    qb_tap = BroadsideTapQuarterTile()
    xfmr_tapped_2x2 = AbutmentComposer(
        "Abutted_2x2_BroadsideTappedXfmr",
        [
            TilePlacement(qb_open, row=0, col=0, rot_deg=0),
            TilePlacement(qb_closed, row=0, col=1, rot_deg=90),
            TilePlacement(qb_tap, row=1, col=1, rot_deg=180),
            TilePlacement(qb_closed, row=1, col=0, rot_deg=270),
        ],
    )

    qi_closed = InterleavedQuarterTile(open_end=False)
    qi_open = InterleavedQuarterTile(open_end=True)
    interleaved_2x2 = AbutmentComposer(
        "Abutted_2x2_InterleavedTransformer",
        [
            TilePlacement(qi_open, row=0, col=0, rot_deg=0),
            TilePlacement(qi_closed, row=0, col=1, rot_deg=90),
            TilePlacement(qi_closed, row=1, col=1, rot_deg=180),
            TilePlacement(qi_closed, row=1, col=0, rot_deg=270),
        ],
    )

    qs_closed = StackedQuarterTile(open_end=False)
    qs_open = StackedQuarterTile(open_end=True)
    stacked_2x2 = AbutmentComposer(
        "Abutted_2x2_StackedSpiral",
        [
            TilePlacement(qs_open, row=0, col=0, rot_deg=0),
            TilePlacement(qs_closed, row=0, col=1, rot_deg=90),
            TilePlacement(qs_closed, row=1, col=1, rot_deg=180),
            TilePlacement(qs_closed, row=1, col=0, rot_deg=270),
        ],
    )

    qt_tap = TappedQuarterTile()
    tapped_spiral_2x2 = AbutmentComposer(
        "Abutted_2x2_TappedSpiral",
        [
            TilePlacement(q_open, row=0, col=0, rot_deg=0),
            TilePlacement(q_closed, row=0, col=1, rot_deg=90),
            TilePlacement(qt_tap, row=1, col=1, rot_deg=180),
            TilePlacement(q_closed, row=1, col=0, rot_deg=270),
        ],
    )

    qp_closed = ParallelQuarterTile(open_end=False)
    qp_open = ParallelQuarterTile(open_end=True)
    parallel_2x2 = AbutmentComposer(
        "Abutted_2x2_ParallelSpiral",
        [
            TilePlacement(qp_open, row=0, col=0, rot_deg=0),
            TilePlacement(qp_closed, row=0, col=1, rot_deg=90),
            TilePlacement(qp_closed, row=1, col=1, rot_deg=180),
            TilePlacement(qp_closed, row=1, col=0, rot_deg=270),
        ],
    )

    twisted_2x1 = AbutmentComposer(
        "Abutted_2x1_TwistedCoupler",
        [
            TilePlacement(CrossoverBridgeTile(), row=0, col=0),
            TilePlacement(CrossoverBridgeTile(), row=0, col=1, mirror_y=True),
        ],
    )

    tapped_2x1 = AbutmentComposer(
        "Abutted_2x1_TappedLine",
        [
            TilePlacement(TapJunctionTile(), row=0, col=0),
            TilePlacement(TapJunctionTile(), row=0, col=1),
        ],
    )

    serp = SerpentineMeanderTile()
    serpentine_2x2 = AbutmentComposer(
        "Abutted_2x2_SerpentineChoke",
        [
            TilePlacement(q_open, row=0, col=0, rot_deg=0),
            TilePlacement(serp, row=0, col=1, rot_deg=90),
            TilePlacement(serp, row=1, col=1, rot_deg=180),
            TilePlacement(serp, row=1, col=0, rot_deg=270),
        ],
    )

    twin_fwd = TwinLoopTile(invert=False)
    twin_inv = TwinLoopTile(invert=True)
    figure8_2x1 = AbutmentComposer(
        "Abutted_2x1_Figure8Choke",
        [
            TilePlacement(twin_fwd, row=0, col=0, rot_deg=0),
            TilePlacement(twin_inv, row=0, col=1, mirror_x=True),
        ],
    )

    quad_tile = CrossCoupledQuadTile()
    quad_2x2 = AbutmentComposer(
        "Abutted_2x2_QuadChoke",
        [
            TilePlacement(q_open, row=0, col=0, rot_deg=0),
            TilePlacement(quad_tile, row=0, col=1, rot_deg=90),
            TilePlacement(quad_tile, row=1, col=1, rot_deg=180),
            TilePlacement(quad_tile, row=1, col=0, rot_deg=270),
        ],
    )

    slow_tile = SlowWaveStubTile()
    slowwave_2x2 = AbutmentComposer(
        "Abutted_2x2_SlowWaveCoil",
        [
            TilePlacement(q_open, row=0, col=0, rot_deg=0),
            TilePlacement(slow_tile, row=0, col=1, rot_deg=90),
            TilePlacement(slow_tile, row=1, col=1, rot_deg=180),
            TilePlacement(slow_tile, row=1, col=0, rot_deg=270),
        ],
    )

    meander_diff = MeanderedDiffTile()
    diff_meander_2x1 = AbutmentComposer(
        "Abutted_2x1_DiffMeander",
        [
            TilePlacement(meander_diff, row=0, col=0, rot_deg=0),
            TilePlacement(meander_diff, row=0, col=1, mirror_x=True),
        ],
    )

    qm_tile = CoupledMeanderQuarterTile()
    meander_xfmr_2x2 = AbutmentComposer(
        "Abutted_2x2_MeanderTransformer",
        [
            TilePlacement(qb_open, row=0, col=0, rot_deg=0),
            TilePlacement(qm_tile, row=0, col=1, rot_deg=90),
            TilePlacement(qm_tile, row=1, col=1, rot_deg=180),
            TilePlacement(qm_tile, row=1, col=0, rot_deg=270),
        ],
    )

    mode_tile = DualLayerModeTile()
    edge_broadside_2x1 = AbutmentComposer(
        "Abutted_2x1_EdgeBroadsideLine",
        [
            TilePlacement(mode_tile, row=0, col=0, rot_deg=0),
            TilePlacement(mode_tile, row=0, col=1, mirror_x=True),
        ],
    )

    fm = FractalMeanderTile()
    fm_port = FractalMeanderTile(port_w=True)
    ft = FractalTurnTile()
    fractal_4x4 = AbutmentComposer(
        "Abutted_4x4_FractalCoil",
        [
            TilePlacement(fm_port, 3, 0), TilePlacement(fm, 3, 1), TilePlacement(fm, 3, 2), TilePlacement(ft, 3, 3, rot_deg=0),
            TilePlacement(ft, 2, 0, mirror_x=True), TilePlacement(fm, 2, 1), TilePlacement(fm, 2, 2), TilePlacement(ft, 2, 3, rot_deg=270),
            TilePlacement(ft, 1, 0, rot_deg=180), TilePlacement(fm, 1, 1), TilePlacement(fm, 1, 2), TilePlacement(ft, 1, 3, rot_deg=0),
            TilePlacement(fm_port, 0, 0), TilePlacement(fm, 0, 1), TilePlacement(fm, 0, 2), TilePlacement(ft, 0, 3, rot_deg=270),
        ],
    )

    return [
        ("Symmetric3Turn_CT", "3-Turn Symmetric CT Diff Inductor", "standalone", "3-turn symmetric differential octagonal inductor with alternating M1 crossovers and primary-layer North CT", Symmetric3Turn_CT()),
        ("Ruthroff1to4Balun", "1:4 Ruthroff Broadside Balun", "standalone", "2-port 1:4 impedance (1:2 turns) broadside-coupled Ruthroff transmission-line transformer", Ruthroff1to4Balun()),
        ("DualModeReconfigurableCoil", "Dual-Mode Reconfigurable Tapped Coil", "standalone", "2-layer series-aiding tapped inductor with North mode-switch tap (TAP_MODE) on primary_layer", DualModeReconfigurableCoil()),
        ("SingleLayerSpiral_1T", "1-Turn Planar Spiral", "standalone", "1-turn planar spiral with maximized via array underpass", SingleLayerSpiral(turns=1, exit_via_underpass=True)),
        ("SingleLayerSpiral_2T", "2-Turn Planar Spiral", "standalone", "2-turn planar spiral with maximized via array underpass", SingleLayerSpiral(turns=2, exit_via_underpass=True)),
        ("SingleLayerSpiral_3T", "3-Turn Planar Spiral", "standalone", "3-turn planar spiral with maximized via array underpass", SingleLayerSpiral(turns=3, exit_via_underpass=True)),
        ("Spiral_3T_CT", "3-Turn Center-Tapped Spiral", "standalone", "3-turn planar spiral on M2 with M1 underpass exit and North M1 center tap", CenterTapped3TurnSpiral()),
        ("OctagonalTaperedSpiral", "Tapered-Width 2-Turn Spiral", "standalone", "Width-tapered 2-turn spiral (wide outer turn for low Rdc, narrow inner turn for low eddy loss)", OctagonalTaperedSpiral()),
        ("BalancedTwinSpiral_1P", "Balanced Twin-Spiral Choke", "standalone", "Counter-wound twin 1.5-turn spirals on M2 joined by a symmetric M1 bridge for EMI cancellation", BalancedTwinSpiral()),
        ("FoldedDipole_1P", "Folded-Dipole Pinched Inductor", "standalone", "Compact 50%-footprint pinched-waist bow-tie 1-port inductor (M2 || M1) for high f_SRF", FoldedDipoleSpiral()),
        ("DualBandNestedInductor", "Dual-Band Nested Tapped Inductor", "standalone", "2-turn nested dual-band inductor with mid-turn North tap (TAP_MID) for switched L_low/L_high", DualBandNestedInductor()),
        ("RatRace180Hybrid", "Planar 180° Rat-Race Hybrid", "standalone", "4-port planar 180-degree rat-race ring hybrid with meandered 3-lambda/4 delay arm", RatRace180Hybrid()),
        ("DiffSym2T_CT", "2-Turn Center-Tapped Diff Inductor", "standalone", "2-turn symmetric differential inductor with primary-layer South center tap and North crossover", DiffSym2T_CT()),
        ("LangeCoupler", "4-Finger Lange Quadrature Coupler", "standalone", "4-finger interdigitated 90-degree Lange coupler with 2-layer crossover straps", LangeCoupler()),
        ("LangeCoupler_4F", "Zero-Via Interleaved Lange Coupler", "standalone", "2-port zero-via 4-finger interleaved broadside directional coupler (M2/M1 U-pairs)", LangeInterleavedCoupler()),
        ("Trifilar3WindingTransformer", "Trifilar 3-Winding Transformer", "standalone", "6-port 1:1:1 trifilar transformer combining broadside and nested planar windings", Trifilar3WindingTransformer()),
        ("MeanderedSerpentineInductor", "Meandered Serpentine Inductor", "standalone", "1-port high-SRF boustrophedon serpentine meander inductor on primary_layer", MeanderedSerpentineInductor()),
        ("StepUpTransformer_1to3", "1:3 Step-Up Hybrid Transformer", "standalone", "2-port 1:3 step-up hybrid transformer (1-turn M1 primary + 3-turn M2 secondary)", StepUpTransformer_1to3()),
        ("Differential3TurnOctagonal", "3-Turn Differential Octagonal", "standalone", "1-port 3-turn symmetric differential octagonal inductor with alternating crossovers", Differential3TurnOctagonal()),
        ("Quadrature4PortCoupler90", "4-Port 90° Quadrature Branch-Line", "standalone", "4-port planar 90-degree branch-line quadrature hybrid coupler on primary_layer", Quadrature4PortCoupler90()),
        ("DifferentialTaperedSpiral_2T", "Width-Tapered 2T Diff Spiral", "standalone", "1-port 2-turn width-tapered differential symmetric inductor on primary_layer", DifferentialTaperedSpiral_2T()),
        ("DualCTBroadsideBalun", "Dual-CT Broadside 1:1 Balun", "standalone", "2-port broadside 1:1 balun with symmetric primary (N) and secondary (S) center taps", DualCTBroadsideBalun()),
        ("DiffMeanderChoke_CT", "Center-Tapped Differential Meander Choke", "standalone", "1-port symmetric differential meander choke with North primary-layer center tap", DiffMeanderChoke_CT()),
        ("InterleavedMarchandBalun", "Coplanar Interleaved Marchand Balun", "standalone", "2-port coplanar interleaved re-entrant Marchand balun on primary_layer for high f_SRF", InterleavedMarchandBalun()),
        ("CommonModeChoke_2L", "2-Layer Broadside Common-Mode Choke", "standalone", "2-conductor broadside-coupled symmetric meander common-mode choke (W->E through-line)", CommonModeChoke_2L()),
        ("StackedSpiral_1Lx2", "Offset-Stacked 2-Turn Spiral", "standalone", "1-port 2-turn offset-stacked series-aiding spiral (outer M2 + inner-shifted M1 for low C_ox)", StackedSpiral_1Lx2()),
        ("TaperedBroadsideTransformer", "Tapered Broadside 1:1 Transformer", "standalone", "2-port width-tapered broadside 1:1 transformer (1.25x wider M2 primary over M1 secondary)", TaperedBroadsideTransformer()),
        ("ParallelDoubleLoopInductor", "Parallel Double-Loop Inductor", "standalone", "1-port planar parallel-shunted double-loop inductor on primary_layer for low R_dc", ParallelDoubleLoopInductor()),
        ("InterleavedTransformer_2T", "1.5-Turn Interleaved Transformer", "standalone", "2-port planar 1.5-turn interleaved transformer with M1 exit bridges", InterleavedTransformer_2T()),
        ("Figure8BroadsideTransformer", "Figure-8 Broadside Transformer", "standalone", "2-port counter-wound Figure-8 broadside transformer for far-field magnetic EMI rejection", Figure8BroadsideTransformer()),
        ("Symmetric3PortSplitter", "Symmetric 3-Port Y-Splitter", "standalone", "3-port planar Y-junction meandered equal-split power divider", Symmetric3PortSplitter()),
        ("CoupledSplitRingResonator", "Coupled Split-Ring Resonator", "standalone", "2-port edge-coupled dual D-shaped split-ring bandpass resonator on primary_layer", CoupledSplitRingResonator()),
        ("StackedSeriesAidingTapped", "2-Layer Series-Aiding Tapped Coil", "standalone", "3-terminal 2-layer series-aiding stacked inductor with North secondary-layer midpoint tap", StackedSeriesAidingTapped()),
        ("WilkinsonMeanderDivider", "Meandered Wilkinson 3-Port Divider", "standalone", "3-port meandered Wilkinson-style power divider on primary_layer", WilkinsonMeanderDivider()),
        ("DiffSymInductor", "Differential Symmetric Inductor", "standalone", "Continuous M2 symmetric differential inductor with M1 crossover and center tap", DifferentialSymmetricInductor(center_tap=True)),
        ("StackedDiffSymInductor", "2-Layer Stacked Differential Inductor", "standalone", "2-layer series-aiding symmetric differential inductor with top X-bridge and South center tap", StackedDiffSymInductor(center_tap=True)),
        ("StackedHairpinBPF", "Stacked Broadside Hairpin BPF", "standalone", "2-port broadside-coupled opposite-facing U-hairpin bandpass filter (M2 over M1)", StackedHairpinFilter()),
        ("Figure8DiffInductor", "Figure-8 Differential Inductor", "standalone", "Counter-wound 2-lobe Figure-8 inductor for far-field magnetic EMI cancellation", Figure8DifferentialInductor(center_tap=True)),
        ("Figure8_2L_Stacked", "2-Layer Stacked Figure-8 Inductor", "standalone", "2-layer series-aiding Figure-8 inductor for ~3x inductance density and EMI cancellation", DualLayerFigure8Inductor()),
        ("ParallelFigure8", "Parallel Figure-8 Inductor", "standalone", "Parallel-connected 2-lobe counter-wound Figure-8 inductor for ultra-low ESR and EMI cancellation", ParallelFigure8Inductor()),
        ("QuadrupoleDiffInductor", "Quadrupole 4-Lobe Differential Inductor", "standalone", "2x2 checkerboard counter-wound quadrupole inductor for octupole far-field EMI cancellation", QuadrupoleFigure8Inductor()),
        ("InterleavedTransformer", "Interleaved 2-Port Transformer", "standalone", "Planar interleaved 2-port transformer with M1 exit bridges", InterleavedTransformer()),
        ("CompactCoplanarBalun", "Compact 50%-Cell Coplanar Balun", "standalone", "Compact 50%-footprint coplanar edge-coupled 1:1 transformer/balun for high f_SRF", CompactCoplanarBalun()),
        ("TopMetalTransformer", "Top-Metal Interleaved Transformer", "standalone", "2-port interleaved transformer with all 4 signal ports on primary_layer via M1 underpass", PlanarTopMetalTransformer()),
        ("BroadsideTransformer", "Broadside Stacked Transformer", "standalone", "2-layer broadside-coupled vertical transformer (M2 over M1)", BroadsideStackedTransformer()),
        ("BroadsideDiffTransformer_CT", "Center-Tapped Broadside Transformer", "standalone", "2-port broadside-coupled differential transformer with symmetric South M1 center tap", BroadsideCenterTappedTransformer()),
        ("BroadsideMeanderXfmr", "Broadside Meander Transformer", "standalone", "2-port zero-via broadside-coupled 4-column serpentine meander transformer (M2 over M1)", BroadsideMeanderTransformer()),
        ("AsymmetricTransformer_1to2", "Asymmetric 1:2 Transformer", "standalone", "1:2 turns-ratio planar impedance-matching transformer", AsymmetricTransformer(sec_turns=2)),
        ("StackedStepUpTransformer", "Stacked 1:2 Step-Up Transformer", "standalone", "2-layer 1:2 broadside + interleaved stacked step-up transformer", StackedStepUpTransformer()),
        ("PlanarMarchandBalun", "Planar Marchand Balun", "standalone", "2-layer broadside-coupled Marchand/Guanella single-ended-to-differential balun", PlanarMarchandBalun()),
        ("StackedSpiral_2Lx2", "2-Layer Stacked Spiral", "standalone", "2-layer series-aiding stacked spiral (constructive mutual flux, ~3x inductance density)", StackedSpiralInductor(turns_per_layer=2)),
        ("StackedTapered_2L", "2-Layer Stacked Tapered Spiral", "standalone", "2-layer series-aiding tapered-width spiral (1.35x wide M2 outer + 1.0x M1 inner, both ports on M2)", StackedTaperedSpiral()),
        ("DiffTapered_2T", "2-Turn Differential Tapered Inductor", "standalone", "2-turn symmetric differential inductor with 1.35x wide outer turn on M2, 1.0x inner turn, M1 North crossover, and South M1 center tap", DifferentialTaperedInductor(center_tap=True)),
        ("StackedDualBand_2L", "2-Layer Dual-Band Tapped Spiral", "standalone", "2-turn M2 outer spiral + 1-turn M1 inner loop with East inter-layer tap", StackedDualBandInductor()),
        ("BroadsideDualSpiral_Xfmr", "2:2 Broadside Dual-Spiral Transformer", "standalone", "2-port 2:2 symmetric broadside-stacked transformer (1.75-turn M2 over M1, zero vias)", BroadsideDualSpiralTransformer()),
        ("StackedAutotransformer", "Stacked Tapped Autotransformer", "standalone", "3-terminal 2-layer series-aiding tapped autotransformer with edge tap", StackedAutotransformer()),
        ("CoupledHairpinResonator", "Coupled Hairpin Resonator", "standalone", "2-port edge-coupled U-hairpin bandpass resonator pair", CoupledHairpinResonator()),
        ("DualLayerSolenoid", "2-Layer Toroidal Solenoid", "standalone", "2-layer horizontal-flux solenoid confining magnetic field between M2 and M1", DualLayerSolenoidInductor()),
        ("Solenoid_3Turn_2L", "3-Turn Helical Solenoid", "standalone", "3-loop 2-layer helical solenoid confining horizontal flux between M2 and M1", MultiTurnStackedSolenoid()),
        ("EdgeBroadsideHybrid_Xfmr", "Edge+Broadside Hybrid Transformer", "standalone", "2-port hybrid transformer combining M2/M1 vertical broadside and coplanar edge coupling", EdgeBroadsideHybridTransformer()),
        ("BroadsideTransformer_2T", "2-Turn Broadside Transformer", "standalone", "Nested 2-loop broadside-coupled 2-port transformer (M2 primary over M1 secondary)", Broadside2TurnTransformer()),
        ("DiffStackedInductor", "2-Layer Diff Stacked Inductor", "standalone", "3-terminal 2-layer symmetric differential stacked inductor with center tap", DiffStackedInductor()),
        ("InterdigitalCoupler", "Interdigital Finger Coupler", "standalone", "2-port interleaved 4-finger M2/M1 edge-and-broadside coupler", InterdigitalCoupler()),
        ("BranchLine90Coupler", "90° Branch-Line Coupler", "standalone", "2-port folded branch-line / quadrature bridge coupler on M2 and M1", Hybrid90BranchCoupler()),
        ("PlanarEdgeCoupler_90", "Planar Edge-Coupled 90° Coupler", "standalone", "2-port coplanar edge-coupled directional coupler on M2 with M1 coupling straps", PlanarEdgeCoupler_90()),
        ("GuanellaBalun_1to1", "Guanella 1:1 Broadside Balun", "standalone", "2-port twisted broadside Guanella 1:1 transmission-line transformer", BroadsideGuanellaBalun()),
        ("ParallelStackedInductor", "Parallel-Stacked Ultra-Q Spiral", "standalone", "2-layer parallel-shunted spiral (M2 || M1 via max_via_arrays for low ESR)", ParallelStackedInductor()),
        ("HybridSeriesParallel_2L", "Hybrid Series-Parallel 2-Layer Spiral", "standalone", "2-layer spiral shunting M2||M1 on outer turn for low ESR and stacking M2+M1 in series on inner turn", HybridSeriesParallelInductor()),
        ("InterleavedDiffTransformer_CT", "Center-Tapped Interleaved Transformer", "standalone", "2-port coplanar interleaved differential transformer on M2 with symmetric South M1 center tap", InterleavedDiffTransformer_CT()),
        ("StepDownTransformer_2to1", "2:1 Step-Down Transformer", "standalone", "2-port 2:1 step-down transformer (2-loop M2 primary over 1-loop M1 secondary)", StepDownTransformer_2to1()),
        ("Broadside_2to1_CT", "2:1 Center-Tapped Transformer", "standalone", "2-port 2:1 step-down broadside transformer with symmetric West M1 center tap", Broadside2to1CenterTapped()),
        ("AsymmetricTransformer_2to3", "2:3 Step-Up Hybrid Transformer", "standalone", "2-port 2:3 step-up hybrid transformer (2-turn M1 primary + 3-turn M2 secondary)", AsymmetricTransformer_2to3()),
        ("MultiPortCoupled_3L", "3-Line Coupled Array", "standalone", "3-line 2-layer N-port coupled transmission array", MultiPortCoupledArray(num_lines=3)),
        ("Abutted_2x1_SymInductor", "2×1 Abutted Symmetric Inductor", "abutted", "2x1 mirrored SymmetricHalfTurnTile forming a 1-port inductor", sym_2x1),
        ("Abutted_2x1_DiffTappedChoke", "2×1 Abutted Tapped Diff Choke", "abutted", "2x1 mirrored differential loop with DifferentialTapTile North M1 center tap", sym_tapped_2x1),
        ("Abutted_2x1_Figure8Choke", "2×1 Abutted Figure-8 Choke", "abutted", "2x1 mirrored TwinLoopTile forming an EMI-cancelling figure-8 choke", figure8_2x1),
        ("Abutted_2x1_DiffMeander", "2×1 Abutted Diff Meander", "abutted", "2x1 mirrored MeanderedDiffTile forming a high-L differential meander choke", diff_meander_2x1),
        ("Abutted_2x2_Spiral", "2×2 Abutted Quarter Spiral", "abutted", "2x2 rotated QuarterSpiralTile array forming a 200x200um 1-port spiral", spiral_2x2),
        ("Abutted_2x2_SerpentineChoke", "2×2 Abutted Serpentine Choke", "abutted", "2x2 rotated SerpentineMeanderTile array forming a compact meander RF choke", serpentine_2x2),
        ("Abutted_2x2_QuadChoke", "2×2 Abutted Quad-Layer Choke", "abutted", "2x2 rotated CrossCoupledQuadTile array alternating M2/M1 per quadrant", quad_2x2),
        ("Abutted_2x2_SlowWaveCoil", "2×2 Abutted Slow-Wave Coil", "abutted", "2x2 rotated SlowWaveStubTile array with M1 capacitive loading stubs", slowwave_2x2),
        ("Abutted_4x4_FractalCoil", "4×4 Abutted Fractal Coil", "abutted", "4x4 self-similar Peano/Hilbert meander tiling forming a high-density 1-port coil", fractal_4x4),
        ("Abutted_2x2_BroadsideTransformer", "2×2 Abutted Broadside Transformer", "abutted", "2x2 rotated QuarterBroadsideTile array forming a 200x200um 2-port transformer", xfmr_2x2),
        ("Abutted_2x2_BroadsideTappedXfmr", "2×2 Abutted Broadside Tapped Xfmr", "abutted", "2x2 rotated broadside transformer with BroadsideTapQuarterTile North M1 center tap", xfmr_tapped_2x2),
        ("Abutted_2x2_MeanderTransformer", "2×2 Abutted Meander Transformer", "abutted", "2x2 rotated CoupledMeanderQuarterTile array forming a meandered broadside transformer", meander_xfmr_2x2),
        ("Abutted_2x2_InterleavedTransformer", "2×2 Abutted Interleaved Transformer", "abutted", "2x2 rotated InterleavedQuarterTile array forming a planar edge-coupled 2-port transformer", interleaved_2x2),
        ("Abutted_2x2_StackedSpiral", "2×2 Abutted Stacked Spiral", "abutted", "2x2 rotated StackedQuarterTile array forming a 2-layer series-aiding stacked spiral", stacked_2x2),
        ("Abutted_2x2_TappedSpiral", "2×2 Abutted Tapped Spiral", "abutted", "2x2 rotated spiral with TappedQuarterTile providing a North M1 center tap", tapped_spiral_2x2),
        ("Abutted_2x2_ParallelSpiral", "2×2 Abutted Parallel-Shunted Spiral", "abutted", "2x2 rotated ParallelQuarterTile array shunting M2 || M1 for ultra-low ESR", parallel_2x2),
        ("Abutted_3x1_CoupledLine", "3×1 Abutted Coupled Line", "abutted", "3x1 chained CoupledSegmentTile broadside coupler", coupled_3x1),
        ("Abutted_2x1_MeanderCoupler", "2×1 Abutted Meander Coupler", "abutted", "2x1 chained MeanderBroadsideTile high-density broadside meander coupler", meander_coupler_2x1),
        ("Abutted_2x1_EdgeBroadsideLine", "2×1 Abutted Mode-Converter Line", "abutted", "2x1 mirrored DualLayerModeTile converting broadside to coplanar edge-coupled mode", edge_broadside_2x1),
        ("Abutted_2x1_TwistedCoupler", "2×1 Abutted Twisted Coupler", "abutted", "2x1 chained CrossoverBridgeTile twisted differential coupler", twisted_2x1),
        ("Abutted_2x1_TappedLine", "2×1 Abutted Tapped Line", "abutted", "2x1 chained TapJunctionTile multi-tap line", tapped_2x1),
        ("QuarterSpiralTile", "Quarter Spiral Motif", "motif", "Incomplete 90-degree quarter-turn motif (valid upon 2x2 abutment)", q_closed),
        ("TappedQuarterTile", "Tapped Quarter Spiral Motif", "motif", "90-degree quarter-turn motif with M1 center-tap breakout (valid upon 2x2 abutment)", qt_tap),
        ("ParallelQuarterTile", "Parallel Quarter Spiral Motif", "motif", "2-layer M2||M1 parallel-shunted quarter-turn motif (valid upon 2x2 abutment)", qp_closed),
        ("SerpentineMeanderTile", "Serpentine Meander Motif", "motif", "Incomplete 90-degree serpentine meander motif (valid upon 2x2 abutment)", serp),
        ("CrossCoupledQuadTile", "Cross-Coupled Quad Motif", "motif", "90-degree M2->M1->M2 layer-alternating corner motif (valid upon 2x2 abutment)", quad_tile),
        ("SlowWaveStubTile", "Slow-Wave Stub Motif", "motif", "90-degree corner motif with M1 capacitive loading stub (valid upon 2x2 abutment)", slow_tile),
        ("FractalMeanderTile", "Fractal Meander Motif", "motif", "Incomplete Peano/Hilbert U-meander motif for NxN fractal coils", fm),
        ("FractalTurnTile", "Fractal Turn Motif", "motif", "Incomplete 90-degree corner meander motif for NxN fractal coils", ft),
        ("QuarterBroadsideTile", "Quarter Broadside Motif", "motif", "Incomplete 2-layer broadside quarter-turn motif (valid upon 2x2 abutment)", qb_closed),
        ("BroadsideTapQuarterTile", "Tapped Quarter Broadside Motif", "motif", "2-layer broadside quarter-turn motif with M1 center-tap breakout", qb_tap),
        ("CoupledMeanderQuarterTile", "Meandered Quarter Broadside Motif", "motif", "2-layer broadside-coupled meandered quarter-turn motif (valid upon 2x2 abutment)", qm_tile),
        ("InterleavedQuarterTile", "Quarter Interleaved Motif", "motif", "Planar edge-coupled interleaved quarter-turn motif (valid upon 2x2 abutment)", qi_closed),
        ("StackedQuarterTile", "Quarter Stacked Spiral Motif", "motif", "2-layer series-aiding stacked quarter-turn motif (valid upon 2x2 abutment)", qs_closed),
        ("SymmetricHalfTurnTile", "Symmetric Half-Turn Motif", "motif", "Left-half differential loop motif (valid upon 2x1 mirror)", half_tile),
        ("DifferentialTapTile", "Tapped Differential Half-Turn Motif", "motif", "Left-half differential loop motif with North M1 center-tap breakout", tap_half_tile),
        ("TwinLoopTile", "Twin-Loop Figure-8 Motif", "motif", "Twisted half-figure-8 motif with M2/M1 crossover (valid upon 2x1 abutment)", twin_fwd),
        ("MeanderedDiffTile", "Differential Meander Motif", "motif", "Left-half differential meander motif (valid upon 2x1 mirror)", meander_diff),
        ("MeanderBroadsideTile", "Broadside Meander Coupler Motif", "motif", "2-layer broadside-coupled serpentine meander motif with W/E abutment", MeanderBroadsideTile()),
        ("DualLayerModeTile", "Broadside-to-Edge Mode Motif", "motif", "Broadside (W) to coplanar edge-coupled (E) mode-converter motif (valid upon 2x1 mirror)", mode_tile),
        ("CrossoverBridgeTile", "M2/M1 Crossover Bridge Motif", "motif", "2-layer M2<->M1 swap bridge tile for multi-tile routing", CrossoverBridgeTile()),
        ("TapJunctionTile", "Center-Tap Junction Motif", "motif", "T-junction center-tap tile with W/E abutment and South tap", TapJunctionTile()),
    ]


def _serialize_pcell(
    item_id: str,
    display_name: str,
    category: str,
    description: str,
    pcell: PCell,
    stackup: Stackup,
    gds_dir: Path,
    gerber_dir: Path | None = None,
    spice_dir: Path | None = None,
    openems_cache: Dict[str, Any] | None = None,
) -> Dict[str, Any]:
    spec = pcell.build(stackup)
    report = pcell.verify(stackup)
    gds_filename = f"{item_id}_{stackup.name}.gds"
    pcell.write_gds(gds_dir / gds_filename, stackup)
    spice_filename = f"{item_id}_{stackup.name}.sp"

    gerber_url = None
    if gerber_dir is not None and stackup.substrate.kind.startswith("pcb"):
        gerber_zip_name = f"{item_id}_{stackup.name}_gerber.zip"
        gerber_zip_path = gerber_dir / gerber_zip_name
        with tempfile.TemporaryDirectory() as tmp_g:
            bundle = write_spec_gerber(spec, stackup, tmp_g)
            with zipfile.ZipFile(gerber_zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
                for fp in (bundle.top_copper, bundle.bottom_copper, bundle.edge_cuts, bundle.drill):
                    zf.write(fp, arcname=fp.name)
        gerber_url = f"assets/gerber/{gerber_zip_name}"

    sec_polys: List[List[List[float]]] = []
    pri_polys: List[List[List[float]]] = []
    via_polys: List[List[List[float]]] = []

    for trace in spec.traces:
        lspec = stackup.get_layer(trace.layer)
        polys = [
            [[round(float(x), 3), round(float(y), 3)] for x, y in p.points]
            for p in trace.to_polygons(lspec.gds_layer, lspec.gds_datatype)
        ]
        if lspec.name == stackup.secondary_layer:
            sec_polys.extend(polys)
        else:
            pri_polys.extend(polys)

    for via in spec.vias:
        vspec = stackup.get_via(via.via_name)
        bot_l = stackup.get_layer(vspec.bottom_layer)
        top_l = stackup.get_layer(vspec.top_layer)
        vp, bp, tp = via.to_polygons(
            vspec.gds_pair,
            bot_l.gds_pair,
            top_l.gds_pair,
            vspec.width_um,
            vspec.space_um,
            vspec.enclosure_um,
        )
        sec_polys.extend([[[round(float(x), 3), round(float(y), 3)] for x, y in p.points] for p in bp])
        pri_polys.extend([[[round(float(x), 3), round(float(y), 3)] for x, y in p.points] for p in tp])
        via_polys.extend([[[round(float(x), 3), round(float(y), 3)] for x, y in p.points] for p in vp])

    # Compute genuine geometric & electrical scaling metrics from traces and polygons
    pi = extract_pi_model(spec, stackup)
    topo_kind = classify_topology_kind(spec)
    if stackup.substrate.kind.startswith("pcb"):
        import numpy as np
        freqs_sweep = tuple(float(f) for f in np.linspace(0.005, 0.5, 16).round(4))
    else:
        freqs_sweep = (0.1, 0.5, 1.0, 2.0, 4.0, 6.0, 8.0, 10.0, 12.0, 14.0, 16.0, 20.0)
    sparam = sweep_sparameters(pi, freqs_ghz=freqs_sweep)
    footprint_um2 = spec.cell_size_um[0] * spec.cell_size_um[1]

    cache_key = f"{item_id}__{stackup.name}"
    cached = openems_cache.get(cache_key) if openems_cache else None
    xf_params = extract_transformer_model(spec, stackup) if topo_kind == "2-port" else None
    pi_for_spice = pi

    if cached and topo_kind == "2-port" and cached["openems"].get("s21_db") is not None and cached["openems"].get("k_coupling") is not None:
        em = cached["openems"]
        fit_xf = fit_transformer_model_to_openems(OpenEMSResult(**em), xf_params)
        xf_params = fit_xf.params
        em_source = (
            f"openEMS 3D FDTD + 2-Port Transformer "
            f"(S11_err={fit_xf.s11_rmse_pct}%, S21_RMSE={fit_xf.s21_rmse_db}dB)"
        )
        pi_dict = {
            "l_s_nh": xf_params.l1_nh,
            "r_dc_ohm": xf_params.r1_dc_ohm,
            "r_skin_ohm_per_sqrt_ghz": xf_params.r1_skin_ohm_per_sqrt_ghz,
            "c_p_ff": xf_params.c_p1_ff,
            "c_ox_ff": xf_params.c_ox1_ff,
            "r_sub_ohm": xf_params.r_sub1_ohm,
            "k_coupling": xf_params.k_coupling,
            "f_srf_ghz": xf_params.f_srf1_ghz,
        }
        sparam_dict = {
            "freqs_ghz": em["freqs_ghz"],
            "s11_db": em["s11_db"],
            "s21_db": em["s21_db"],
            "s11_fit_db": fit_xf.fitted_s11_db,
            "s21_fit_db": fit_xf.fitted_s21_db,
            "q": em["q"],
            "q_fit": fit_xf.fitted_q,
            "has_openems_fit": True,
            "is_2port_em": True,
        }
        l_metric = em["l_at_1ghz_nh"]
        q_peak = em["q_peak"]
        f_srf = em["f_srf_ghz"] if em.get("f_srf_ghz") is not None else xf_params.f_srf1_ghz
    elif cached:
        em = cached["openems"]
        fit_pi = fit_pi_model_to_openems(OpenEMSResult(**em), pi)
        pi_for_spice = fit_pi.params
        em_source = (
            f"openEMS 3D FDTD + ABCD Transmission-Line (Z_RMSE={fit_pi.z_rel_rmse_pct}%)"
            if em.get("abcd_b_re") is not None and em.get("k_coupling") is None
            else f"openEMS 3D FDTD + 2-RL Model (Z_RMSE={fit_pi.z_rel_rmse_pct}%, S11_err={fit_pi.s11_rmse_pct}%)"
        )
        pi_dict = asdict(pi_for_spice)
        has_2port_s21 = em.get("s21_db") is not None
        sparam_dict = {
            "freqs_ghz": em["freqs_ghz"],
            "s11_db": em["s11_db"],
            "s21_db": em["s21_db"] if has_2port_s21 else fit_pi.fitted_s11_db,
            "s11_fit_db": fit_pi.fitted_s11_db,
            "q": em["q"],
            "q_fit": fit_pi.fitted_q,
            "has_openems_fit": True,
            "is_2port_em": has_2port_s21,
        }
        l_metric = em["l_at_1ghz_nh"]
        q_peak = em["q_peak"]
        f_srf = em["f_srf_ghz"] if em.get("f_srf_ghz") is not None else pi_for_spice.f_srf_ghz
    elif topo_kind == "2-port" and xf_params is not None:
        em_source = "Analytical 3D PEEC 2-Port Transformer (openEMS pending)"
        pi_dict = {
            "l_s_nh": xf_params.l1_nh,
            "r_dc_ohm": xf_params.r1_dc_ohm,
            "r_skin_ohm_per_sqrt_ghz": xf_params.r1_skin_ohm_per_sqrt_ghz,
            "c_p_ff": xf_params.c_p1_ff,
            "c_ox_ff": xf_params.c_ox1_ff,
            "r_sub_ohm": xf_params.r_sub1_ohm,
            "k_coupling": xf_params.k_coupling,
            "f_srf_ghz": xf_params.f_srf1_ghz,
            "r_skin1_ohm": xf_params.r1_skin1_ohm,
            "l_skin1_nh": xf_params.l1_skin1_nh,
            "r_skin2_ohm": xf_params.r1_skin2_ohm,
            "l_skin2_nh": xf_params.l1_skin2_nh,
        }
        sparam_dict = sweep_transformer_sparameters(xf_params, freqs_ghz=freqs_sweep)
        l_metric = xf_params.l1_nh
        q_peak = max(sparam_dict["q"]) if sparam_dict["q"] else 0.0
        f_srf = xf_params.f_srf1_ghz
    else:
        em_source = "Analytical 3D PEEC 2-RL Model (openEMS pending)"
        pi_dict = asdict(pi)
        sparam_dict = sparam
        l_metric = pi.l_s_nh
        q_peak = max(sparam["q"]) if sparam["q"] else 0.0
        f_srf = pi.f_srf_ghz

    subckt_name = f"{item_id}_{stackup.name}"
    spice_subckt = generate_spice_subckt(
        spec, stackup, pi_params=pi_for_spice, xfmr_params=xf_params, subckt_name=subckt_name
    )
    spice_url = None
    if spice_dir is not None:
        write_spice_subckt(
            spice_dir / spice_filename,
            spec,
            stackup,
            pi_params=pi_for_spice,
            xfmr_params=xf_params,
            subckt_name=subckt_name,
        )
        spice_url = f"assets/spice/{spice_filename}"

    return {
        "id": item_id,
        "display_name": display_name,
        "stackup": stackup.name,
        "category": category,
        "description": description,
        "device_kind": report.device_kind,
        "schematic_kind": topo_kind,
        "drc_passed": report.drc_passed,
        "lvs_passed": report.lvs_passed,
        "is_complete_device": report.is_complete_device,
        "num_external_ports": report.num_external_ports,
        "num_abut_ports": report.num_abut_ports,
        "cell_size_um": list(spec.cell_size_um),
        "grid": list(spec.metadata.get("grid", [1, 1])),
        "gds_url": f"assets/gds/{gds_filename}",
        "gerber_url": gerber_url,
        "spice_url": spice_url,
        "spice_subckt": spice_subckt,
        "em_source": em_source,
        "pi_model": pi_dict,
        "transformer_model": asdict(xf_params) if xf_params is not None else None,
        "sparameters": sparam_dict,
        "metrics": {
            "wire_length_um": pi.wire_length_um,
            "metal_area_um2": pi.metal_area_um2,
            "footprint_um2": round(footprint_um2, 2),
            "fill_pct": round(100.0 * pi.metal_area_um2 / max(footprint_um2, 1.0), 1),
            "r_dc_ohm": pi_dict["r_dc_ohm"],
            "est_l_nh": l_metric,
            "q_peak": q_peak,
            "f_srf_ghz": f_srf,
            "via_count": len(spec.vias),
        },
        "layers": {
            "secondary_name": stackup.secondary_layer,
            "primary_name": stackup.primary_layer,
            "via_name": stackup.default_via,
            "secondary": sec_polys,
            "primary": pri_polys,
            "via": via_polys,
        },
        "ports": [
            {
                "name": p.name,
                "xy": [round(p.xy[0], 3), round(p.xy[1], 3)],
                "role": p.role,
                "layer": stackup.get_layer(p.layer).name,
                "net": p.net_name,
            }
            for p in spec.ports
        ],
    }


def export_website_data(out_dir: str | Path = "websites") -> Path:
    out = Path(out_dir)
    data_dir = out / "data"
    gds_dir = out / "assets" / "gds"
    gerber_dir = out / "assets" / "gerber"
    spice_dir = out / "assets" / "spice"
    rules_dir = out / "assets" / "rules"
    data_dir.mkdir(parents=True, exist_ok=True)
    gds_dir.mkdir(parents=True, exist_ok=True)
    gerber_dir.mkdir(parents=True, exist_ok=True)
    spice_dir.mkdir(parents=True, exist_ok=True)
    rules_dir.mkdir(parents=True, exist_ok=True)

    write_klayout_drc_deck(rules_dir / "generic_2l_10u_1u.drc", GENERIC_2L_10U_1U)
    write_klayout_drc_deck(rules_dir / "ihp_sg13g2_thick.drc", IHP_SG13G2_THICK)
    write_klayout_drc_deck(rules_dir / "pcb_fr4_2l.drc", PCB_FR4_2L)
    write_klayout_drc_deck(rules_dir / "pcb_rogers_ro4350b.drc", PCB_ROGERS_RO4350B)

    cache_file = Path("outputs/openems_cache.json")
    openems_cache = json.loads(cache_file.read_text(encoding="utf-8")) if cache_file.exists() else {}

    all_stackups = (GENERIC_2L_10U_1U, IHP_SG13G2_THICK, PCB_FR4_2L, PCB_ROGERS_RO4350B)
    items: List[Dict[str, Any]] = []
    for stackup in all_stackups:
        for item_id, display_name, category, desc, pcell in _catalog_entries():
            items.append(_serialize_pcell(item_id, display_name, category, desc, pcell, stackup, gds_dir, gerber_dir, spice_dir, openems_cache))

    stackup_info = []
    for st in all_stackups:
        stackup_info.append(
            {
                "name": st.name,
                "default_width_um": st.default_width_um,
                "default_space_um": st.default_space_um,
                "cell_size_um": list(st.default_cell_size_um),
                "layers": [
                    {
                        "name": l.name,
                        "gds": f"{l.gds_layer}/{l.gds_datatype}",
                        "thickness_um": l.thickness_um,
                        "z_bottom_um": l.z_bottom_um,
                        "min_width_um": l.min_width_um,
                        "min_space_um": l.min_space_um,
                        "sheet_ohm_per_sq": l.sheet_ohm_per_sq,
                    }
                    for l in st.layers.values()
                ],
                "vias": [
                    {
                        "name": v.name,
                        "gds": f"{v.gds_layer}/{v.gds_datatype}",
                        "connects": f"{v.bottom_layer} <-> {v.top_layer}",
                        "width_um": v.width_um,
                        "space_um": v.space_um,
                        "enclosure_um": v.enclosure_um,
                    }
                    for v in st.vias.values()
                ],
            }
        )

    scaling_regression = None
    reg_path = Path("outputs/sizing_regression.json")
    if reg_path.exists():
        scaling_regression = json.loads(reg_path.read_text(encoding="utf-8"))

    payload = {
        "items": items,
        "stackups": stackup_info,
        "scaling_regression": scaling_regression,
    }
    out_json = data_dir / "catalog.json"
    out_json.write_text(json.dumps(payload), encoding="utf-8")
    return out_json


def main() -> None:
    parser = argparse.ArgumentParser(description="Export PCell catalog JSON/GDS for GitHub Pages.")
    parser.add_argument("--out", default="websites", help="Website root directory")
    args = parser.parse_args()
    out_json = export_website_data(args.out)
    print(f"Exported website catalog to {out_json}")


if __name__ == "__main__":
    main()
