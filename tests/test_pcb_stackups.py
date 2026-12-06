"""Tests for FR4 and Rogers PCB stackups, scale-aware motifs, physics, and Gerber export."""

import pytest

from inductor_pcell import (
    PCB_FR4_2L,
    PCB_ROGERS_RO4350B,
    AbutmentComposer,
    TilePlacement,
    generate_klayout_drc_deck,
)
from inductor_pcell.catalog import (
    BroadsideStackedTransformer,
    CoupledSegmentTile,
    CrossoverBridgeTile,
    DifferentialSymmetricInductor,
    InterleavedTransformer,
    MultiPortCoupledArray,
    QuarterBroadsideTile,
    QuarterSpiralTile,
    SingleLayerSpiral,
    SymmetricHalfTurnTile,
    TapJunctionTile,
)
from inductor_pcell.geometry import discrete_edge_slots
from inductor_pcell.physics import extract_pi_model, sweep_sparameters


@pytest.mark.parametrize("stackup", [PCB_FR4_2L, PCB_ROGERS_RO4350B])
def test_standalone_pcells_pass_on_pcb_stackups(stackup):
    pcells = [
        SingleLayerSpiral(turns=2, exit_via_underpass=False),
        SingleLayerSpiral(turns=2, exit_via_underpass=True),
        DifferentialSymmetricInductor(center_tap=True),
        InterleavedTransformer(),
        BroadsideStackedTransformer(),
        MultiPortCoupledArray(num_lines=3),
    ]
    for pcell in pcells:
        report = pcell.verify(stackup)
        assert report.drc_passed, f"{pcell} failed DRC on {stackup.name}: {report.drc_errors}"
        assert report.lvs_passed, f"{pcell} failed LVS on {stackup.name}: {report.lvs_report}"
        assert report.unintended_shorts == []
        assert report.floating_traces == 0
        assert report.is_complete_device, f"{pcell} expected complete device on {stackup.name}"


@pytest.mark.parametrize("stackup", [PCB_FR4_2L, PCB_ROGERS_RO4350B])
def test_abutted_motifs_pass_on_pcb_stackups(stackup):
    half = SymmetricHalfTurnTile()
    sym_2x1 = AbutmentComposer(
        "PCB_Sym2x1",
        [
            TilePlacement(half, row=0, col=0, rot_deg=0),
            TilePlacement(half, row=0, col=1, mirror_x=True),
        ],
    )
    r_sym = sym_2x1.verify(stackup)
    assert r_sym.passed and r_sym.is_complete_device, r_sym.drc_errors

    q_closed = QuarterSpiralTile(turns=1, open_end=False)
    q_open = QuarterSpiralTile(turns=1, open_end=True)
    spiral_2x2 = AbutmentComposer(
        "PCB_Spiral2x2",
        [
            TilePlacement(q_open, row=0, col=0, rot_deg=0),
            TilePlacement(q_closed, row=0, col=1, rot_deg=90),
            TilePlacement(q_closed, row=1, col=1, rot_deg=180),
            TilePlacement(q_closed, row=1, col=0, rot_deg=270),
        ],
    )
    r_sp = spiral_2x2.verify(stackup)
    assert r_sp.passed and r_sp.is_complete_device, r_sp.drc_errors

    qb_closed = QuarterBroadsideTile(open_end=False)
    qb_open = QuarterBroadsideTile(open_end=True)
    xfmr_2x2 = AbutmentComposer(
        "PCB_Broadside2x2",
        [
            TilePlacement(qb_open, row=0, col=0, rot_deg=0),
            TilePlacement(qb_closed, row=0, col=1, rot_deg=90),
            TilePlacement(qb_closed, row=1, col=1, rot_deg=180),
            TilePlacement(qb_closed, row=1, col=0, rot_deg=270),
        ],
    )
    r_xf = xfmr_2x2.verify(stackup)
    assert r_xf.passed and r_xf.is_complete_device and r_xf.device_kind == "2-port", r_xf.drc_errors

    twisted_2x1 = AbutmentComposer(
        "PCB_Twisted2x1",
        [
            TilePlacement(CrossoverBridgeTile(), row=0, col=0),
            TilePlacement(CrossoverBridgeTile(), row=0, col=1, mirror_y=True),
        ],
    )
    r_tw = twisted_2x1.verify(stackup)
    assert r_tw.passed and r_tw.is_complete_device, r_tw.drc_errors

    coupled_3x1 = AbutmentComposer(
        "PCB_Coupled3x1",
        [
            TilePlacement(CoupledSegmentTile(), row=0, col=0),
            TilePlacement(CoupledSegmentTile(), row=0, col=1),
            TilePlacement(CoupledSegmentTile(), row=0, col=2),
        ],
    )
    r_cp = coupled_3x1.verify(stackup)
    assert r_cp.passed and r_cp.is_complete_device and r_cp.num_external_ports == 4, r_cp.drc_errors

    tap_2x1 = AbutmentComposer(
        "PCB_Tap2x1",
        [
            TilePlacement(TapJunctionTile(), row=0, col=0),
            TilePlacement(TapJunctionTile(), row=0, col=1),
        ],
    )
    r_tap = tap_2x1.verify(stackup)
    assert r_tap.passed and r_tap.is_complete_device and r_tap.num_external_ports == 4, r_tap.drc_errors


def test_pcb_physics_fr4_vs_rogers():
    spiral = SingleLayerSpiral(turns=2, exit_via_underpass=True)
    spec_fr4 = spiral.build(PCB_FR4_2L)
    spec_rog = spiral.build(PCB_ROGERS_RO4350B)

    pi_fr4 = extract_pi_model(spec_fr4, PCB_FR4_2L)
    pi_rog = extract_pi_model(spec_rog, PCB_ROGERS_RO4350B)

    assert pi_fr4.l_s_nh > 5.0
    assert pi_rog.l_s_nh > 5.0
    assert pi_fr4.tan_delta == pytest.approx(0.02)
    assert pi_rog.tan_delta == pytest.approx(0.0037)
    assert pi_fr4.r_sub_ohm == 0.0
    assert pi_rog.r_sub_ohm == 0.0

    # Compare equal-geometry inductor on FR4 vs Rogers: lower tan_delta yields higher Q at GHz
    spec_same = SingleLayerSpiral(turns=2, width_um=400.0, space_um=150.0, exit_via_underpass=True)
    pi_same_fr4 = extract_pi_model(spec_same.build(PCB_FR4_2L), PCB_FR4_2L)
    pi_same_rog = extract_pi_model(spec_same.build(PCB_ROGERS_RO4350B), PCB_ROGERS_RO4350B)
    sp_fr4 = sweep_sparameters(pi_same_fr4, freqs_ghz=(0.01, 0.03, 0.05))
    sp_rog = sweep_sparameters(pi_same_rog, freqs_ghz=(0.01, 0.03, 0.05))
    assert max(sp_rog["q"]) > max(sp_fr4["q"])


def test_pcb_gerber_and_drc_export(tmp_path):
    spiral = SingleLayerSpiral(turns=2, exit_via_underpass=True)
    for stackup, expected_mm_nm, expected_drill in [
        (PCB_FR4_2L, "100000000", "T01C0.3000"),
        (PCB_ROGERS_RO4350B, "100000000", "T01C0.2000"),
    ]:
        bundle = spiral.write_gerber(tmp_path / stackup.name, stackup)
        assert bundle.top_copper.exists()
        assert bundle.bottom_copper.exists()
        assert bundle.edge_cuts.exists()
        assert bundle.drill.exists()

        top_txt = bundle.top_copper.read_text(encoding="utf-8")
        bot_txt = bundle.bottom_copper.read_text(encoding="utf-8")
        edge_txt = bundle.edge_cuts.read_text(encoding="utf-8")
        drl_txt = bundle.drill.read_text(encoding="utf-8")

        assert "%MOMM*%" in top_txt and "G36*" in top_txt and "G37*" in top_txt and "M02*" in top_txt
        assert "%MOMM*%" in bot_txt and "G36*" in bot_txt
        assert f"X{expected_mm_nm}Y{expected_mm_nm}D01*" in edge_txt
        assert "M48" in drl_txt and "METRIC,TZ" in drl_txt and expected_drill in drl_txt and "M30" in drl_txt

        drc_text = generate_klayout_drc_deck(stackup)
        assert "F_Cu_MIN_WIDTH" in drc_text and "PTH_ENC_B_Cu" in drc_text

    slots = discrete_edge_slots(
        PCB_FR4_2L.default_cell_size_um[0],
        PCB_FR4_2L.default_width_um,
        PCB_FR4_2L.default_space_um,
    )
    assert 50000.0 in slots
    assert all(slots[i + 1] - slots[i] >= PCB_FR4_2L.default_width_um + PCB_FR4_2L.default_space_um - 1e-6 for i in range(len(slots) - 1))
