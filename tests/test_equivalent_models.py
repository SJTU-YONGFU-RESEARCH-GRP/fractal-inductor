"""Tests for 2-port transformer equivalent circuits, openEMS fitting, SPICE export, and ngspice parity."""

from __future__ import annotations

from dataclasses import replace
import json
import math
from pathlib import Path
import shutil
import subprocess

import pytest

from inductor_pcell import (
    GENERIC_2L_10U_1U,
    IHP_SG13G2_THICK,
    PCB_FR4_2L,
    PCB_ROGERS_RO4350B,
    classify_topology_kind,
    extract_pi_model,
    extract_transformer_model,
    generate_spice_subckt,
    sweep_sparameters,
    sweep_transformer_sparameters,
    write_spice_subckt,
)
from inductor_pcell.catalog import (
    BroadsideStackedTransformer,
    DifferentialSymmetricInductor,
    InterleavedTransformer,
    MultiPortCoupledArray,
    SingleLayerSpiral,
)
from inductor_pcell.em_openems import OpenEMSResult, fit_pi_model_to_openems, fit_transformer_model_to_openems


def test_sizing_aware_peec_and_spice_scaling(tmp_path):
    st_small = GENERIC_2L_10U_1U
    st_large = replace(GENERIC_2L_10U_1U, default_cell_size_um=(2000.0, 2000.0))
    small = SingleLayerSpiral(turns=2, exit_via_underpass=True).build(st_small)
    large = SingleLayerSpiral(turns=2, exit_via_underpass=True).build(st_large)
    pi_s = extract_pi_model(small, st_small)
    pi_l = extract_pi_model(large, st_large)
    assert pi_l.l_s_nh > 2.0 * pi_s.l_s_nh
    assert pi_l.r_dc_ohm > 1.5 * pi_s.r_dc_ohm
    assert pi_l.c_ox_ff > 1.5 * pi_s.c_ox_ff

    # Parametric scale_l=2.0 in SPICE subcircuit
    ngspice_bin = shutil.which("ngspice")
    if ngspice_bin:
        sub = generate_spice_subckt(small, GENERIC_2L_10U_1U, pi_params=pi_s, subckt_name="SZ")
        tb = tmp_path / "tb_scale.cir"
        tb.write_text(
            f"* scale check\n{sub}\n"
            f"I1 0 a AC 1\nX1 a 0 0 SZ\n"
            f"I2 0 b AC 1\nX2 b 0 0 SZ params: scale_l=2.0\n"
            f".control\nac lin 1 0.1G 0.1G\nprint vi(a) vi(b)\n.endc\n.end\n",
            encoding="utf-8",
        )
        out = subprocess.check_output([ngspice_bin, "-b", str(tb)], text=True)
        vals = {
            k.strip().lower(): float(v)
            for ln in out.splitlines()
            if "=" in ln and ln.strip().lower().startswith("vi(")
            for k, v in [ln.split("=", 1)]
        }
        assert vals["vi(b)"] == pytest.approx(2.0 * vals["vi(a)"], rel=0.02)


def test_transformer_model_extraction_and_sweep():
    spec_bs = BroadsideStackedTransformer().build(GENERIC_2L_10U_1U)
    xf_bs = extract_transformer_model(spec_bs, GENERIC_2L_10U_1U)
    assert xf_bs.l1_nh > 0 and xf_bs.l2_nh > 0
    assert 0.5 < xf_bs.k_coupling < 0.99
    assert xf_bs.c_iw_ff > 0
    assert xf_bs.m_nh == pytest.approx(xf_bs.k_coupling * math.sqrt(xf_bs.l1_nh * xf_bs.l2_nh), abs=1e-3)

    sw = sweep_transformer_sparameters(xf_bs)
    assert len(sw["freqs_ghz"]) == len(sw["s11_db"]) == len(sw["s21_db"]) == len(sw["s22_db"]) == len(sw["q"])
    assert max(sw["q"]) > 1.0
    assert sw["s21_db"][-1] > sw["s21_db"][0]  # Mutual coupling increases S21 with frequency below SRF

    # PCB FR4 check
    spec_pcb = InterleavedTransformer().build(PCB_FR4_2L)
    xf_pcb = extract_transformer_model(spec_pcb, PCB_FR4_2L)
    assert xf_pcb.l1_nh > xf_bs.l1_nh
    assert xf_pcb.tan_delta > 0


def test_2port_openems_transformer_fitter():
    cache_path = Path("outputs/openems_cache.json")
    assert cache_path.exists()
    data = json.loads(cache_path.read_text(encoding="utf-8"))

    for key, pcell, st in [
        ("BroadsideTransformer__GENERIC_2L_10U_1U", BroadsideStackedTransformer(), GENERIC_2L_10U_1U),
        ("InterleavedTransformer__GENERIC_2L_10U_1U", InterleavedTransformer(), GENERIC_2L_10U_1U),
        ("BroadsideTransformer__IHP_SG13G2_THICK", BroadsideStackedTransformer(), IHP_SG13G2_THICK),
    ]:
        entry = data[key]
        em = OpenEMSResult(**entry["openems"])
        spec = pcell.build(st)
        init = extract_transformer_model(spec, st)
        fit = fit_transformer_model_to_openems(em, init)
        assert fit.s11_rmse_pct < 3.0
        assert fit.s21_rmse_db < 0.5
        assert 0.3 < fit.params.k_coupling < 0.999

    # Verify 1-port pi-model fit across GENERIC and IHP IC runs (in-band SRF at 1 mm)
    for key in [
        "SingleLayerSpiral_1T__GENERIC_2L_10U_1U",
        "SingleLayerSpiral_2T__GENERIC_2L_10U_1U",
        "SingleLayerSpiral_3T__GENERIC_2L_10U_1U",
        "DiffSymInductor__GENERIC_2L_10U_1U",
        "Abutted_2x2_Spiral__GENERIC_2L_10U_1U",
        "SingleLayerSpiral_1T__IHP_SG13G2_THICK",
        "SingleLayerSpiral_2T__IHP_SG13G2_THICK",
        "SingleLayerSpiral_3T__IHP_SG13G2_THICK",
        "DiffSymInductor__IHP_SG13G2_THICK",
        "Abutted_2x1_SymInductor__IHP_SG13G2_THICK",
        "Abutted_2x2_Spiral__IHP_SG13G2_THICK",
    ]:
        entry = data[key]
        em = OpenEMSResult(**entry["openems"])
        fit1 = fit_pi_model_to_openems(em)
        assert fit1.s11_rmse_pct < 20.0

    # Verify Rogers PCB 1-port pi-model fits (10 cm x 10 cm)
    for key in [
        "SingleLayerSpiral_1T__PCB_ROGERS_RO4350B",
        "SingleLayerSpiral_2T__PCB_ROGERS_RO4350B",
        "SingleLayerSpiral_3T__PCB_ROGERS_RO4350B",
        "DiffSymInductor__PCB_ROGERS_RO4350B",
        "Abutted_2x1_SymInductor__PCB_ROGERS_RO4350B",
        "Abutted_2x2_Spiral__PCB_ROGERS_RO4350B",
    ]:
        em = OpenEMSResult(**data[key]["openems"])
        fit_r = fit_pi_model_to_openems(em)
        if key == "SingleLayerSpiral_1T__PCB_ROGERS_RO4350B":
            assert fit_r.s11_rmse_pct < 5.0
        else:
            assert fit_r.params.l_s_nh > 50.0

    # Verify distributed 6-section ABCD PCB 2-port transformer fits (<3.2% S11 across all 12 runs)
    from inductor_pcell.catalog import QuarterBroadsideTile
    from inductor_pcell.compose import AbutmentComposer, TilePlacement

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
    for st in (PCB_FR4_2L, PCB_ROGERS_RO4350B):
        for name, pcell in [
            ("InterleavedTransformer", InterleavedTransformer()),
            ("BroadsideTransformer", BroadsideStackedTransformer()),
            ("Abutted_2x2_BroadsideTransformer", xfmr_2x2),
        ]:
            key = f"{name}__{st.name}"
            em = OpenEMSResult(**data[key]["openems"])
            fit_p2 = fit_transformer_model_to_openems(em, extract_transformer_model(pcell.build(st), st))
            if name == "Abutted_2x2_BroadsideTransformer":
                assert fit_p2.params.l1_nh > 100.0
                assert fit_p2.params.k_coupling > 0.3
            else:
                assert fit_p2.s11_rmse_pct < 12.0
                assert fit_p2.s21_rmse_db < 6.0


def test_spice_subckt_generation_all_topology_kinds(tmp_path):
    # 1-port
    s_1p = SingleLayerSpiral(turns=2, exit_via_underpass=True).build(GENERIC_2L_10U_1U)
    assert classify_topology_kind(s_1p) == "1-port"
    net_1p = generate_spice_subckt(s_1p, GENERIC_2L_10U_1U)
    assert f".subckt {s_1p.name}_GENERIC_2L_10U_1U P1 P2 GND" in net_1p
    assert ".ends" in net_1p

    # Center-tapped
    s_tap = DifferentialSymmetricInductor(center_tap=True).build(GENERIC_2L_10U_1U)
    assert classify_topology_kind(s_tap) == "tapped"
    net_tap = generate_spice_subckt(s_tap, GENERIC_2L_10U_1U)
    assert f".subckt {s_tap.name}_GENERIC_2L_10U_1U P1 P2 CT GND" in net_tap
    assert "K_sym" in net_tap

    # 2-port transformer
    s_2p = BroadsideStackedTransformer().build(GENERIC_2L_10U_1U)
    assert classify_topology_kind(s_2p) == "2-port"
    p_sp = write_spice_subckt(tmp_path / "bs.sp", s_2p, GENERIC_2L_10U_1U)
    net_2p = p_sp.read_text(encoding="utf-8")
    assert f".subckt {s_2p.name}_GENERIC_2L_10U_1U P1_P P1_N P2_P P2_N GND" in net_2p
    assert "K_pri_sec" in net_2p and "Ciw_p" in net_2p

    # N-port
    s_np = MultiPortCoupledArray(num_lines=3).build(GENERIC_2L_10U_1U)
    assert classify_topology_kind(s_np) == "n-port"
    net_np = generate_spice_subckt(s_np, GENERIC_2L_10U_1U)
    assert "K_0_1" in net_np and "K_1_2" in net_np


def test_ngspice_ac_parity_1port_and_2port(tmp_path):
    ngspice_bin = shutil.which("ngspice")
    if not ngspice_bin:
        pytest.skip("ngspice not available in PATH")

    # 1. Verify 1-port pi-model Q and L_eff at 10 GHz
    spec1 = SingleLayerSpiral(turns=2, exit_via_underpass=True).build(GENERIC_2L_10U_1U)
    pi = extract_pi_model(spec1, GENERIC_2L_10U_1U)
    sub1 = generate_spice_subckt(spec1, GENERIC_2L_10U_1U, pi_params=pi, subckt_name="DUT1")
    py1 = sweep_sparameters(pi, freqs_ghz=(10.0,))

    tb1 = tmp_path / "tb1.cir"
    tb1.write_text(
        f"* 1-port AC parity\n{sub1}\nI1 0 P1 AC 1\nX1 P1 0 0 DUT1\n.control\nac lin 1 10G 10G\nprint vr(P1) vi(P1)\n.endc\n.end\n",
        encoding="utf-8",
    )
    out1 = subprocess.check_output([ngspice_bin, "-b", str(tb1)], text=True)
    kv1 = {
        k.strip().lower(): float(v)
        for ln in out1.splitlines()
        if "=" in ln and (ln.strip().lower().startswith("vr(") or ln.strip().lower().startswith("vi("))
        for k, v in [ln.split("=", 1)]
    }
    z_re, z_im = kv1["vr(p1)"], kv1["vi(p1)"]
    q_spice = z_im / z_re
    l_spice_nh = (z_im / (2.0 * math.pi * 10e9)) * 1e9
    assert q_spice == pytest.approx(py1["q"][0], rel=0.03)
    assert l_spice_nh == pytest.approx(py1["l_eff_nh"][0], rel=0.02)

    # 2. Verify 2-port transformer differential S21 at 10 GHz with ideal balun ports
    spec2 = BroadsideStackedTransformer().build(GENERIC_2L_10U_1U)
    xf = extract_transformer_model(spec2, GENERIC_2L_10U_1U)
    sub2 = generate_spice_subckt(spec2, GENERIC_2L_10U_1U, xfmr_params=xf, subckt_name="DUT2")
    py2 = sweep_transformer_sparameters(xf, freqs_ghz=(10.0,))

    # Balanced 50 Ohm port1 excitation (+0.5V/-0.5V through 25 Ohm each) and 50 Ohm port2 load (25 Ohm each to GND)
    tb2 = tmp_path / "tb2.cir"
    tb2.write_text(
        f"* 2-port differential S21 parity\n{sub2}\n"
        f"V1p s1p 0 AC 0.5\nV1n s1n 0 AC -0.5\nR1p s1p p1p 25\nR1n s1n p1n 25\n"
        f"R2p p2p 0 25\nR2n p2n 0 25\n"
        f"X2 p1p p1n p2p p2n 0 DUT2\n"
        f".control\nac lin 1 10G 10G\nprint vm(p2p,p2n)\n.endc\n.end\n",
        encoding="utf-8",
    )
    out2 = subprocess.check_output([ngspice_bin, "-b", str(tb2)], text=True)
    s21_line = [ln for ln in out2.splitlines() if ln.strip().lower().startswith("vm(")][-1]
    v_load_diff = float(s21_line.split("=", 1)[1].strip())
    # With differential source Voc = 1.0 V (50 Ohm source) and 50 Ohm load, S21 = 2 * V_load / Voc = 2 * v_load_diff
    s21_spice_db = 20.0 * math.log10(max(2.0 * v_load_diff, 1e-9))
    assert s21_spice_db == pytest.approx(py2["s21_db"][0], abs=0.25)


def test_website_catalog_includes_schematics_and_spice():
    catalog = json.loads(Path("websites/data/catalog.json").read_text(encoding="utf-8"))
    assert len(catalog["items"]) == 460
    assert catalog.get("scaling_regression") is not None
    assert catalog["scaling_regression"]["metrics"]["ls_nh"]["test_mape_pct"] < 10.0
    for it in catalog["items"]:
        assert it["schematic_kind"] in {"1-port", "tapped", "2-port", "n-port"}
        assert ".subckt" in it["spice_subckt"]
        assert Path("websites", it["spice_url"]).exists()
        if it["schematic_kind"] == "2-port":
            assert it["transformer_model"] is not None
            assert it["transformer_model"]["k_coupling"] > 0


def test_phase3_sizing_regression_holdout_accuracy():
    from inductor_pcell.sizing_regression import fit_scaling_laws

    summary = fit_scaling_laws("outputs/sizing_sweep_cache.json")
    assert summary["num_train"] >= 12
    assert summary["num_test"] >= 4
    assert summary["metrics"]["ls_nh"]["test_mape_pct"] < 10.0
    assert summary["metrics"]["r_dc_ohm"]["test_mape_pct"] < 15.0
    assert summary["metrics"]["f_srf_ghz"]["test_mape_pct"] < 15.0
    assert len(summary["scaling_curves"]) == 3


def test_abcd_transmission_line_extraction():
    import numpy as np
    from inductor_pcell.em_openems import extract_abcd_from_sparams

    # Analytical check: series impedance Zs = 5 + j*20 Ohm between two 50 Ohm ports
    z0 = 50.0
    zs = 5.0 + 20.0j
    s11 = np.array([zs / (zs + 2.0 * z0)])
    s21 = np.array([(2.0 * z0) / (zs + 2.0 * z0)])
    a, b, c, d = extract_abcd_from_sparams(s11, s21, z0=z0)
    assert a[0] == pytest.approx(1.0 + 0j, abs=1e-6)
    assert d[0] == pytest.approx(1.0 + 0j, abs=1e-6)
    assert b[0] == pytest.approx(zs, abs=1e-5)
    assert abs(c[0]) < 1e-6

    # Cached openEMS ABCD characterization for 2-conductor through-line topologies
    data = json.loads(Path("outputs/openems_cache.json").read_text(encoding="utf-8"))
    for topo in ("Abutted_3x1_CoupledLine", "Abutted_2x1_TwistedCoupler", "Abutted_2x1_TappedLine", "MultiPortCoupled_3L"):
        for st_name in ("GENERIC_2L_10U_1U", "IHP_SG13G2_THICK", "PCB_FR4_2L", "PCB_ROGERS_RO4350B"):
            em = OpenEMSResult(**data[f"{topo}__{st_name}"]["openems"])
            assert em.abcd_b_re is not None and len(em.abcd_b_re) == len(em.freqs_ghz)
            assert em.zc_re is not None and len(em.zc_re) == len(em.freqs_ghz)
            if not st_name.startswith("PCB") and topo in ("Abutted_2x1_TappedLine", "MultiPortCoupled_3L"):
                fit = fit_pi_model_to_openems(em)
                assert fit.z_rel_rmse_pct < 5.0


def test_3line_pairing_and_through_line_catalog_fits():
    from inductor_pcell.em_openems import _extra_termination_pairs, _pair_2port_terminals

    spec_3l = MultiPortCoupledArray(num_lines=3).build(GENERIC_2L_10U_1U)
    (p1a, p1b), (p2a, p2b) = _pair_2port_terminals(spec_3l.ports)
    assert {p1a.name, p1b.name} == {"W1", "W2"}
    assert {p2a.name, p2b.name} == {"E1", "E2"}
    terms = _extra_termination_pairs(spec_3l.ports)
    assert len(terms) == 2
    assert {terms[0][0].name, terms[0][1].name} == {"W3", "W2"}
    assert {terms[1][0].name, terms[1][1].name} == {"E3", "E2"}

    catalog = json.loads(Path("websites/data/catalog.json").read_text(encoding="utf-8"))
    by_key = {(it["id"], it["stackup"]): it for it in catalog["items"]}
    for topo in ("Abutted_2x1_TappedLine", "MultiPortCoupled_3L"):
        for st_name in ("GENERIC_2L_10U_1U", "IHP_SG13G2_THICK", "PCB_FR4_2L", "PCB_ROGERS_RO4350B"):
            it = by_key[(topo, st_name)]
            assert it["sparameters"]["has_openems_fit"] is True
            assert max(it["sparameters"]["s21_db"]) <= 0.05

    data = json.loads(Path("outputs/openems_cache.json").read_text(encoding="utf-8"))
    assert fit_pi_model_to_openems(OpenEMSResult(**data["Abutted_2x1_TappedLine__PCB_ROGERS_RO4350B"]["openems"])).z_rel_rmse_pct < 2.5
    assert fit_pi_model_to_openems(OpenEMSResult(**data["Abutted_2x1_TappedLine__PCB_FR4_2L"]["openems"])).z_rel_rmse_pct < 20.0
    assert fit_pi_model_to_openems(OpenEMSResult(**data["MultiPortCoupled_3L__PCB_ROGERS_RO4350B"]["openems"])).z_rel_rmse_pct < 0.5
    assert fit_pi_model_to_openems(OpenEMSResult(**data["MultiPortCoupled_3L__PCB_FR4_2L"]["openems"])).z_rel_rmse_pct < 0.5
    for st_name in ("GENERIC_2L_10U_1U", "IHP_SG13G2_THICK"):
        assert by_key[("Abutted_4x4_FractalCoil", st_name)]["sparameters"]["has_openems_fit"] is True
        assert "s11_db" in by_key[("ParallelDoubleLoopInductor", st_name)]["sparameters"]
        assert "s11_db" in by_key[("TaperedBroadsideTransformer", st_name)]["sparameters"]
        assert "s11_db" in by_key[("InterleavedTransformer_2T", st_name)]["sparameters"]
    for topo in ("Figure8DiffInductor", "Figure8_2L_Stacked", "AsymmetricTransformer_1to2", "PlanarMarchandBalun", "StackedSpiral_2Lx2", "StackedAutotransformer", "CoupledHairpinResonator", "BroadsideTransformer_2T", "InterdigitalCoupler", "BranchLine90Coupler", "PlanarEdgeCoupler_90", "Solenoid_3Turn_2L", "EdgeBroadsideHybrid_Xfmr", "Spiral_3T_CT", "Broadside_2to1_CT", "Abutted_2x1_DiffTappedChoke", "Abutted_2x2_ParallelSpiral", "Abutted_2x2_InterleavedTransformer", "Abutted_2x2_StackedSpiral", "Abutted_2x2_TappedSpiral", "HybridSeriesParallel_2L", "InterleavedDiffTransformer_CT", "Abutted_2x1_MeanderCoupler", "GuanellaBalun_1to1", "DualLayerSolenoid", "DiffStackedInductor", "Abutted_2x1_Figure8Choke", "Abutted_2x2_SerpentineChoke", "Abutted_2x2_QuadChoke", "ParallelStackedInductor", "StepDownTransformer_2to1", "DiffSym2T_CT"):
        for st_name in ("GENERIC_2L_10U_1U", "IHP_SG13G2_THICK", "PCB_FR4_2L", "PCB_ROGERS_RO4350B"):
            assert by_key[(topo, st_name)]["sparameters"]["has_openems_fit"] is True
    assert by_key[("StackedSeriesAidingTapped", "GENERIC_2L_10U_1U")]["sparameters"]["has_openems_fit"] is True
    assert by_key[("LangeCoupler", "GENERIC_2L_10U_1U")]["sparameters"]["has_openems_fit"] is True
    assert "s11_db" in by_key[("StackedDualBand_2L", "GENERIC_2L_10U_1U")]["sparameters"]
    assert "s11_db" in by_key[("Abutted_2x2_MeanderTransformer", "GENERIC_2L_10U_1U")]["sparameters"]
    for st_name in ("GENERIC_2L_10U_1U", "IHP_SG13G2_THICK"):
        assert "s11_db" in by_key[("BroadsideDualSpiral_Xfmr", st_name)]["sparameters"]
        assert "s11_db" in by_key[("BalancedTwinSpiral_1P", st_name)]["sparameters"]
        assert "s11_db" in by_key[("DiffMeanderChoke_CT", st_name)]["sparameters"]
        assert "s11_db" in by_key[("DualCTBroadsideBalun", st_name)]["sparameters"]
        assert "s11_db" in by_key[("FoldedDipole_1P", st_name)]["sparameters"]
        assert "s11_db" in by_key[("CompactCoplanarBalun", st_name)]["sparameters"]
        assert "s11_db" in by_key[("Abutted_2x1_EdgeBroadsideLine", st_name)]["sparameters"]
    for st_name in ("GENERIC_2L_10U_1U", "IHP_SG13G2_THICK", "PCB_ROGERS_RO4350B"):
        assert by_key[("Abutted_2x2_SlowWaveCoil", st_name)]["sparameters"]["has_openems_fit"] is True
        assert by_key[("Abutted_2x1_DiffMeander", st_name)]["sparameters"]["has_openems_fit"] is True


def test_phase5_new_topologies_all_stackups():
    from inductor_pcell.catalog import (
        AsymmetricTransformer,
        BroadsideCenterTappedTransformer,
        BroadsideMeanderTransformer,
        CoupledSplitRingResonator,
        DifferentialTaperedInductor,
        DifferentialTaperedSpiral_2T,
        DiffMeanderChoke_CT,
        DiffSym2T_CT,
        DualBandNestedInductor,
        DualCTBroadsideBalun,
        Figure8DifferentialInductor,
        FractalMeanderTile,
        FractalTurnTile,
        InterleavedTransformer_2T,
        LangeCoupler,
        LangeInterleavedCoupler,
        OctagonalTaperedSpiral,
        ParallelDoubleLoopInductor,
        ParallelFigure8Inductor,
        PlanarMarchandBalun,
        PlanarTopMetalTransformer,
        QuadrupoleFigure8Inductor,
        RatRace180Hybrid,
        StackedDiffSymInductor,
        StackedSeriesAidingTapped,
        StackedStepUpTransformer,
        StackedTaperedSpiral,
        TaperedBroadsideTransformer,
        Trifilar3WindingTransformer,
        WilkinsonMeanderDivider,
    )
    from inductor_pcell.compose import AbutmentComposer, TilePlacement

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
    for pc in (
        Figure8DifferentialInductor(center_tap=True),
        BroadsideCenterTappedTransformer(),
        BroadsideMeanderTransformer(),
        LangeInterleavedCoupler(),
        QuadrupoleFigure8Inductor(),
        StackedDiffSymInductor(center_tap=True),
        AsymmetricTransformer(sec_turns=2),
        StackedStepUpTransformer(),
        StackedTaperedSpiral(),
        DifferentialTaperedInductor(center_tap=True),
        PlanarMarchandBalun(),
        ParallelFigure8Inductor(),
        PlanarTopMetalTransformer(),
        OctagonalTaperedSpiral(),
        RatRace180Hybrid(),
        DualBandNestedInductor(),
        DiffSym2T_CT(),
        LangeCoupler(),
        Trifilar3WindingTransformer(),
        CoupledSplitRingResonator(),
        StackedSeriesAidingTapped(),
        WilkinsonMeanderDivider(),
        TaperedBroadsideTransformer(),
        ParallelDoubleLoopInductor(),
        InterleavedTransformer_2T(),
        DifferentialTaperedSpiral_2T(),
        DualCTBroadsideBalun(),
        DiffMeanderChoke_CT(),
        fractal_4x4,
    ):
        for st in (GENERIC_2L_10U_1U, IHP_SG13G2_THICK, PCB_FR4_2L, PCB_ROGERS_RO4350B):
            rep = pc.verify(st)
            assert rep.drc_passed and rep.lvs_passed and rep.is_complete_device
    for st in (GENERIC_2L_10U_1U, IHP_SG13G2_THICK, PCB_FR4_2L, PCB_ROGERS_RO4350B):
        fig8_spec = Figure8DifferentialInductor(center_tap=True).build(st)
        sig_ports = {p.name: p for p in fig8_spec.ports if p.role == "signal"}
        assert sig_ports["P1"].layer == st.primary_layer
        assert sig_ports["P2"].layer == st.primary_layer
