"""Unit tests for stackup presets, vector DRC, standalone PCells, and abutment composition."""

import pytest

from inductor_pcell import (
    GENERIC_2L_10U_1U,
    IHP_SG13G2_THICK,
    AbutmentComposer,
    PCell,
    PCellSpec,
    Port,
    TilePlacement,
    TracePath,
    verify_pcell,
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


@pytest.mark.parametrize("stackup", [GENERIC_2L_10U_1U, IHP_SG13G2_THICK])
def test_standalone_pcells_pass_drc_and_are_complete(stackup):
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
        assert report.unintended_shorts == []
        assert report.floating_traces == 0
        assert report.is_complete_device, f"{pcell} expected complete device"


def test_drc_catches_spacing_violation():
    class BadSpacingCell(PCell):
        def build(self, stackup=GENERIC_2L_10U_1U):
            # Two parallel 10um traces separated by only 0.2um (< 1.0um min_space)
            t1 = TracePath(((0.0, 20.0), (100.0, 20.0)), width_um=10.0, layer="M2", net_name="a")
            t2 = TracePath(((0.0, 30.2), (100.0, 30.2)), width_um=10.0, layer="M2", net_name="b")
            ports = [
                Port("A1", "W", (0.0, 20.0), "M2", 10.0, role="signal", net_name="a"),
                Port("A2", "E", (100.0, 20.0), "M2", 10.0, role="signal", net_name="a"),
                Port("B1", "W", (0.0, 30.2), "M2", 10.0, role="signal", net_name="b"),
                Port("B2", "E", (100.0, 30.2), "M2", 10.0, role="signal", net_name="b"),
            ]
            return PCellSpec("BadSpacing", traces=[t1, t2], ports=ports)

    report = BadSpacingCell().verify(GENERIC_2L_10U_1U)
    assert not report.drc_passed
    assert any("Spacing violation" in err for err in report.drc_errors)


def test_motif_incomplete_alone_but_valid_upon_abutment(tmp_path):
    half_tile = SymmetricHalfTurnTile()
    solo_report = verify_pcell(half_tile.build(GENERIC_2L_10U_1U), GENERIC_2L_10U_1U)
    assert solo_report.drc_passed
    assert not solo_report.is_complete_device
    assert solo_report.device_kind == "motif"

    composed = AbutmentComposer(
        "Sym2x1",
        [
            TilePlacement(half_tile, row=0, col=0, rot_deg=0),
            TilePlacement(half_tile, row=0, col=1, mirror_x=True),
        ],
    )
    comp_report = composed.verify(GENERIC_2L_10U_1U)
    assert comp_report.passed, f"Errors: {comp_report.drc_errors} {comp_report.unintended_shorts}"
    assert comp_report.is_complete_device
    assert comp_report.device_kind == "1-port"
    assert comp_report.num_external_ports == 2

    gds_file = composed.write_gds(tmp_path / "sym2x1.gds", GENERIC_2L_10U_1U)
    assert gds_file.exists() and gds_file.stat().st_size > 0


def test_2x2_quarter_spiral_abutment():
    q_closed = QuarterSpiralTile(turns=1, open_end=False)
    q_open = QuarterSpiralTile(turns=1, open_end=True)

    assert not q_closed.verify(GENERIC_2L_10U_1U).is_complete_device

    spiral_2x2 = AbutmentComposer(
        "Spiral2x2",
        [
            TilePlacement(q_open, row=0, col=0, rot_deg=0),
            TilePlacement(q_closed, row=0, col=1, rot_deg=90),
            TilePlacement(q_closed, row=1, col=1, rot_deg=180),
            TilePlacement(q_closed, row=1, col=0, rot_deg=270),
        ],
    )
    report = spiral_2x2.verify(GENERIC_2L_10U_1U)
    assert report.passed, f"Errors: {report.drc_errors} {report.unintended_shorts}"
    assert report.is_complete_device
    assert report.device_kind == "1-port"


def test_3x1_coupled_abutment():
    composed = AbutmentComposer(
        "Coupled3x1",
        [
            TilePlacement(CoupledSegmentTile(), row=0, col=0),
            TilePlacement(CoupledSegmentTile(), row=0, col=1),
            TilePlacement(CoupledSegmentTile(), row=0, col=2),
        ],
    )
    report = composed.verify(IHP_SG13G2_THICK)
    assert report.passed, f"Errors: {report.drc_errors} {report.unintended_shorts}"
    assert report.is_complete_device
    assert report.num_external_ports == 4  # PRI_W, PRI_E, SEC_W, SEC_E


def test_tap_junction_with_single_layer_abutment():
    tap = TapJunctionTile()
    assert not tap.verify(GENERIC_2L_10U_1U).is_complete_device
    composed = AbutmentComposer(
        "TapCenter",
        [
            TilePlacement(tap, row=0, col=0),
            TilePlacement(tap, row=0, col=1),
        ],
    )
    report = composed.verify(GENERIC_2L_10U_1U)
    assert report.passed, f"Errors: {report.drc_errors} {report.unintended_shorts}"
    assert report.is_complete_device
    assert report.num_external_ports == 4  # W, E, TAP1, TAP2


def test_stub_port_allowed_and_discrete_slots():
    from inductor_pcell.geometry import discrete_edge_slots

    slots = discrete_edge_slots(100.0, 10.0, 1.0)
    assert 50.0 in slots
    assert len(slots) >= 5

    class StubCell(PCell):
        def build(self, stackup=GENERIC_2L_10U_1U):
            y = slots[len(slots) // 2]
            t1 = TracePath(((0.0, y), (100.0, y)), width_um=10.0, layer="M2", net_name="main")
            t2 = TracePath(((50.0, y), (50.0, 0.0)), width_um=10.0, layer="M1", net_name="main")
            from inductor_pcell import ViaArray

            v = ViaArray((50.0, y), net_name="main")
            ports = [
                Port("P1", "W", (0.0, y), "M2", 10.0, role="signal", net_name="main"),
                Port("P2", "E", (100.0, y), "M2", 10.0, role="signal", net_name="main"),
                Port("STUB_S", "S", (50.0, 0.0), "M1", 10.0, role="stub", net_name="main"),
            ]
            return PCellSpec("StubCell", traces=[t1, t2], vias=[v], ports=ports)

    report = StubCell().verify(GENERIC_2L_10U_1U)
    assert report.passed
    assert report.lvs_passed
    assert report.is_complete_device
    assert report.num_external_ports == 2


def test_lvs_detects_open_and_physical_short(tmp_path):
    from inductor_pcell import verify_lvs, write_klayout_drc_deck

    # 1. Open circuit: P1 and P2 share net_name='coil' but traces are disconnected
    class OpenCell(PCell):
        def build(self, stackup=GENERIC_2L_10U_1U):
            t1 = TracePath(((0.0, 20.0), (40.0, 20.0)), width_um=10.0, layer="M2", net_name="coil")
            t2 = TracePath(((60.0, 20.0), (100.0, 20.0)), width_um=10.0, layer="M2", net_name="coil")
            ports = [
                Port("P1", "W", (0.0, 20.0), "M2", 10.0, role="signal", net_name="coil"),
                Port("P2", "E", (100.0, 20.0), "M2", 10.0, role="signal", net_name="coil"),
            ]
            return PCellSpec("OpenCell", traces=[t1, t2], ports=ports)

    open_lvs = verify_lvs(OpenCell().build(GENERIC_2L_10U_1U), GENERIC_2L_10U_1U)
    assert not open_lvs.lvs_passed
    assert len(open_lvs.opens) == 1

    # 2. Physical short: distinct schematic nets 'pri' and 'sec' physically touch on M2
    class ShortedCell(PCell):
        def build(self, stackup=GENERIC_2L_10U_1U):
            t1 = TracePath(((0.0, 50.0), (60.0, 50.0)), width_um=10.0, layer="M2", net_name="pri")
            t2 = TracePath(((50.0, 50.0), (100.0, 50.0)), width_um=10.0, layer="M2", net_name="sec")
            ports = [
                Port("P1", "W", (0.0, 50.0), "M2", 10.0, role="signal", net_name="pri"),
                Port("P2", "E", (100.0, 50.0), "M2", 10.0, role="signal", net_name="sec"),
            ]
            return PCellSpec("ShortedCell", traces=[t1, t2], ports=ports)

    short_lvs = verify_lvs(ShortedCell().build(GENERIC_2L_10U_1U), GENERIC_2L_10U_1U)
    assert not short_lvs.lvs_passed
    assert len(short_lvs.shorts) == 1

    # 3. KLayout DRC deck generation
    drc_path = write_klayout_drc_deck(tmp_path / "generic.drc", GENERIC_2L_10U_1U)
    text = drc_path.read_text(encoding="utf-8")
    assert "M2_MIN_WIDTH" in text and "VIA12_ENC_M2" in text


def test_max_via_array_esr_optimization_and_new_abutted_types():
    from inductor_pcell import max_via_array

    v_gen = max_via_array((50.0, 50.0), 10.0, GENERIC_2L_10U_1U.get_via())
    v_ihp = max_via_array((50.0, 50.0), 10.0, IHP_SG13G2_THICK.get_via())
    assert v_gen.rows * v_gen.cols == 4  # 2x2
    assert v_ihp.rows * v_ihp.cols == 25  # 5x5 cuts for lower ESR on 10um trace
    assert v_gen.pad_size_um(2.0, 2.0, 1.0) == (10.0, 10.0)
    assert SingleLayerSpiral(turns=3, exit_via_underpass=True).verify(GENERIC_2L_10U_1U).passed

    # 2x2 Broadside Transformer from QuarterBroadsideTile
    qb_closed = QuarterBroadsideTile(open_end=False)
    qb_open = QuarterBroadsideTile(open_end=True)
    assert not qb_closed.verify(GENERIC_2L_10U_1U).is_complete_device
    xfmr = AbutmentComposer(
        "Broadside2x2",
        [
            TilePlacement(qb_open, row=0, col=0, rot_deg=0),
            TilePlacement(qb_closed, row=0, col=1, rot_deg=90),
            TilePlacement(qb_closed, row=1, col=1, rot_deg=180),
            TilePlacement(qb_closed, row=1, col=0, rot_deg=270),
        ],
    )
    r_xfmr = xfmr.verify(GENERIC_2L_10U_1U)
    assert r_xfmr.passed and r_xfmr.lvs_passed and r_xfmr.is_complete_device
    assert r_xfmr.device_kind == "2-port"
    assert r_xfmr.num_external_ports == 4

    # 2x1 Twisted Coupler from CrossoverBridgeTile (mirror_y aligns M2<->M2 and M1<->M1)
    twisted = AbutmentComposer(
        "Twisted2x1",
        [
            TilePlacement(CrossoverBridgeTile(), row=0, col=0),
            TilePlacement(CrossoverBridgeTile(), row=0, col=1, mirror_y=True),
        ],
    )
    r_tw = twisted.verify(GENERIC_2L_10U_1U)
    assert r_tw.passed and r_tw.lvs_passed and r_tw.is_complete_device
    assert r_tw.device_kind == "2-port"


def test_pi_model_and_sparameter_sweep():
    from inductor_pcell.physics import extract_pi_model, sweep_sparameters

    spec = SingleLayerSpiral(turns=2, exit_via_underpass=True).build(GENERIC_2L_10U_1U)
    pi = extract_pi_model(spec, GENERIC_2L_10U_1U)
    assert pi.l_s_nh > 0
    assert pi.r_dc_ohm > 0
    assert pi.f_srf_ghz > 1.0

    sp = sweep_sparameters(pi)
    assert len(sp["freqs_ghz"]) == len(sp["s11_db"]) == len(sp["s21_db"]) == len(sp["q"])
    assert max(sp["q"]) > 0


def test_openems_cache_and_pi_fitter():
    import json
    from pathlib import Path
    from inductor_pcell.em_openems import OpenEMSResult, fit_pi_model_to_openems

    cache_path = Path("outputs/openems_cache.json")
    assert cache_path.exists()
    data = json.loads(cache_path.read_text(encoding="utf-8"))
    entry = data["SingleLayerSpiral_2T__GENERIC_2L_10U_1U"]
    em = OpenEMSResult(**entry["openems"])
    fit = fit_pi_model_to_openems(em)
    assert fit.z_rel_rmse_pct < 5.0
    assert 0.2 < fit.params.l_s_nh < 1.0
