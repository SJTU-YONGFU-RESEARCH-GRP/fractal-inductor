"""Phase 3: openEMS sizing sweep, closed-form scaling-law regression, and holdout validation."""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass, replace
import json
import math
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple
import numpy as np
from scipy.optimize import least_squares

from .catalog import QuarterSpiralTile, SingleLayerSpiral
from .compose import AbutmentComposer, TilePlacement
from .em_openems import OpenEMSResult, fit_pi_model_to_openems, run_openems_1port
from .physics import MU0, PiModelParams, extract_pi_model
from .stackup import GENERIC_2L_10U_1U, IHP_SG13G2_THICK, Stackup


@dataclass(frozen=True)
class SweepPoint:
    """Single geometry point in the Phase 3 sizing sweep."""

    key: str
    topology: str  # "SingleLayerSpiral" or "Abutted_2x2_Spiral"
    stackup_name: str
    turns: int
    width_um: float
    space_um: float
    cell_size_um: float
    split: str  # "train" or "test"


def default_sweep_plan() -> List[SweepPoint]:
    """Curated Pareto-frontier sizing sweep across standalone and abutted topologies."""
    return [
        # Baseline points (also present in openems_cache.json)
        SweepPoint("Spiral_1T_w10_s1_c100_GEN", "SingleLayerSpiral", "GENERIC_2L_10U_1U", 1, 10.0, 1.0, 100.0, "train"),
        SweepPoint("Spiral_2T_w10_s1_c100_GEN", "SingleLayerSpiral", "GENERIC_2L_10U_1U", 2, 10.0, 1.0, 100.0, "train"),
        SweepPoint("Spiral_3T_w10_s1_c100_GEN", "SingleLayerSpiral", "GENERIC_2L_10U_1U", 3, 10.0, 1.0, 100.0, "train"),
        SweepPoint("Abut2x2_1T_w10_s1_c100_GEN", "Abutted_2x2_Spiral", "GENERIC_2L_10U_1U", 1, 10.0, 1.0, 100.0, "train"),
        SweepPoint("Spiral_1T_w10_s2_c100_IHP", "SingleLayerSpiral", "IHP_SG13G2_THICK", 1, 10.0, 2.0, 100.0, "train"),
        SweepPoint("Spiral_2T_w10_s2_c100_IHP", "SingleLayerSpiral", "IHP_SG13G2_THICK", 2, 10.0, 2.0, 100.0, "train"),
        SweepPoint("Spiral_3T_w8_s2_c110_IHP", "SingleLayerSpiral", "IHP_SG13G2_THICK", 3, 8.0, 2.0, 110.0, "train"),
        # New sizing sweep points (Generic)
        SweepPoint("Spiral_2T_w10_s1_c140_GEN", "SingleLayerSpiral", "GENERIC_2L_10U_1U", 2, 10.0, 1.0, 140.0, "train"),
        SweepPoint("Spiral_2T_w10_s1_c180_GEN", "SingleLayerSpiral", "GENERIC_2L_10U_1U", 2, 10.0, 1.0, 180.0, "train"),
        SweepPoint("Spiral_2T_w14_s3_c180_GEN", "SingleLayerSpiral", "GENERIC_2L_10U_1U", 2, 14.0, 3.0, 180.0, "train"),
        SweepPoint("Spiral_2T_w12_s4_c140_GEN", "SingleLayerSpiral", "GENERIC_2L_10U_1U", 2, 12.0, 4.0, 140.0, "train"),
        SweepPoint("Abut2x2_1T_w10_s2_c140_GEN", "Abutted_2x2_Spiral", "GENERIC_2L_10U_1U", 1, 10.0, 2.0, 140.0, "train"),
        # New sizing sweep points (IHP SG13G2)
        SweepPoint("Spiral_2T_w6_s2_c100_IHP", "SingleLayerSpiral", "IHP_SG13G2_THICK", 2, 6.0, 2.0, 100.0, "train"),
        SweepPoint("Spiral_2T_w12_s3_c140_IHP", "SingleLayerSpiral", "IHP_SG13G2_THICK", 2, 12.0, 3.0, 140.0, "train"),
        # Unseen holdout test sizes
        SweepPoint("Spiral_3T_w10_s2_c160_GEN", "SingleLayerSpiral", "GENERIC_2L_10U_1U", 3, 10.0, 2.0, 160.0, "test"),
        SweepPoint("Spiral_2T_w14_s3_c160_GEN", "SingleLayerSpiral", "GENERIC_2L_10U_1U", 2, 14.0, 3.0, 160.0, "test"),
        SweepPoint("Spiral_3T_w8_s4_c140_IHP", "SingleLayerSpiral", "IHP_SG13G2_THICK", 3, 8.0, 4.0, 140.0, "test"),
        SweepPoint("Abut2x2_1T_w15_s2_c120_GEN", "Abutted_2x2_Spiral", "GENERIC_2L_10U_1U", 1, 15.0, 2.0, 120.0, "test"),
    ]


def _stackup_for_point(pt: SweepPoint) -> Stackup:
    base = GENERIC_2L_10U_1U if pt.stackup_name == "GENERIC_2L_10U_1U" else IHP_SG13G2_THICK
    return replace(
        base,
        default_width_um=pt.width_um,
        default_space_um=pt.space_um,
        default_cell_size_um=(pt.cell_size_um, pt.cell_size_um),
    )


def _build_point(pt: SweepPoint) -> Tuple[Any, Any, Stackup]:
    st = _stackup_for_point(pt)
    if pt.topology == "SingleLayerSpiral":
        pcell = SingleLayerSpiral(turns=pt.turns, width_um=pt.width_um, space_um=pt.space_um, exit_via_underpass=True)
    else:
        q_closed = QuarterSpiralTile(turns=pt.turns, width_um=pt.width_um, space_um=pt.space_um, open_end=False)
        q_open = QuarterSpiralTile(turns=pt.turns, width_um=pt.width_um, space_um=pt.space_um, open_end=True)
        pcell = AbutmentComposer(
            "Abutted_2x2_Spiral",
            [
                TilePlacement(q_open, row=0, col=0, rot_deg=0),
                TilePlacement(q_closed, row=0, col=1, rot_deg=90),
                TilePlacement(q_closed, row=1, col=1, rot_deg=180),
                TilePlacement(q_closed, row=1, col=0, rot_deg=270),
            ],
        )
    return pcell, pcell.build(st), st


def _baseline_cache_key(pt: SweepPoint) -> Optional[str]:
    if pt.topology == "SingleLayerSpiral" and pt.cell_size_um == 100.0 and pt.width_um == 10.0:
        if (pt.stackup_name == "GENERIC_2L_10U_1U" and pt.space_um == 1.0) or (
            pt.stackup_name == "IHP_SG13G2_THICK" and pt.space_um == 2.0
        ):
            return f"SingleLayerSpiral_{pt.turns}T__{pt.stackup_name}"
    if pt.topology == "Abutted_2x2_Spiral" and pt.turns == 1 and pt.width_um == 10.0 and pt.space_um == 1.0 and pt.cell_size_um == 100.0:
        if pt.stackup_name == "GENERIC_2L_10U_1U":
            return f"Abutted_2x2_Spiral__{pt.stackup_name}"
    return None


def _geometry_features(pt: SweepPoint, spec: Any, st: Stackup, pi: PiModelParams) -> Dict[str, float]:
    n_eff = float(pt.turns)
    d_out_um = pt.cell_size_um * (2.0 if pt.topology == "Abutted_2x2_Spiral" else 1.0)
    # Inner diameter from turn pitch
    pitch = pt.width_um + pt.space_um
    d_in_um = max(pt.width_um, d_out_um - 2.0 * n_eff * pitch - 2.0 * pt.width_um)
    d_avg_um = 0.5 * (d_out_um + d_in_um)
    rho = max(0.05, min(0.95, (d_out_um - d_in_um) / max(d_out_um + d_in_um, 1e-6)))
    top_layer = st.layers[st.primary_layer]
    under_layer = st.layers[st.secondary_layer]
    return {
        "n_turns": n_eff,
        "width_um": pt.width_um,
        "space_um": pt.space_um,
        "cell_size_um": pt.cell_size_um,
        "d_out_um": d_out_um,
        "d_in_um": d_in_um,
        "d_avg_um": d_avg_um,
        "rho": rho,
        "wire_length_um": pi.wire_length_um,
        "metal_area_um2": pi.metal_area_um2,
        "thickness_um": top_layer.thickness_um,
        "sheet_ohm_per_sq": top_layer.sheet_ohm_per_sq,
        "z_bottom_um": under_layer.z_bottom_um,
        "ox_eps_r": st.substrate.dielectric_eps_r,
        "via_count": float(sum(v.rows * v.cols for v in spec.vias)),
    }


def run_sizing_sweep(
    sweep_cache_path: str | Path = "outputs/sizing_sweep_cache.json",
    baseline_cache_path: str | Path = "outputs/openems_cache.json",
    force: bool = False,
) -> Path:
    """Execute openEMS 3D FDTD sweep across sizing points, reusing baseline cache where exact."""
    out = Path(sweep_cache_path).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    results: Dict[str, Any] = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
    base_path = Path(baseline_cache_path)
    base_cache: Dict[str, Any] = json.loads(base_path.read_text(encoding="utf-8")) if base_path.exists() else {}

    for pt in default_sweep_plan():
        if pt.key in results and not force:
            print(f"[SKIP cached] {pt.key}")
            continue

        pcell, spec, st = _build_point(pt)
        ver = pcell.verify(st)
        if not (ver.drc_passed and ver.lvs_passed):
            raise RuntimeError(f"Sweep point {pt.key} failed DRC/LVS: drc={ver.drc_passed}, lvs={ver.lvs_passed}")

        init = extract_pi_model(spec, st)
        bkey = _baseline_cache_key(pt)
        if bkey and bkey in base_cache:
            em = OpenEMSResult(**base_cache[bkey]["openems"])
            fit = fit_pi_model_to_openems(em, init)
            source = f"baseline_cache:{bkey}"
        else:
            em = run_openems_1port(spec, st)
            fit = fit_pi_model_to_openems(em, init)
            source = "openems_fdtd"

        feats = _geometry_features(pt, spec, st, init)
        results[pt.key] = {
            "point": asdict(pt),
            "features": feats,
            "openems": asdict(em),
            "fitted_pi": asdict(fit.params),
            "z_rel_rmse_pct": fit.z_rel_rmse_pct,
            "s11_rmse_pct": fit.s11_rmse_pct,
            "source": source,
        }
        out.write_text(json.dumps(results, indent=2), encoding="utf-8")
        print(
            f"[{pt.key}] ({pt.split}) L_em={fit.params.l_s_nh:.3f}nH Rdc={fit.params.r_dc_ohm:.3f}Ohm "
            f"Rsk={fit.params.r_skin_ohm_per_sqrt_ghz:.3f} Cox={fit.params.c_ox_ff:.2f}fF "
            f"Cp={fit.params.c_p_ff:.2f}fF fSRF={fit.params.f_srf_ghz:.2f}GHz ({source})"
        )
    return out


def _mape(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    mask = np.abs(y_true) > 1e-9
    if not np.any(mask):
        return 0.0
    return float(np.mean(np.abs(y_pred[mask] - y_true[mask]) / np.abs(y_true[mask])) * 100.0)


def fit_scaling_laws(
    sweep_cache_path: str | Path = "outputs/sizing_sweep_cache.json",
) -> Dict[str, Any]:
    """Regress closed-form geometric scaling laws against openEMS and evaluate unseen holdout error."""
    data = json.loads(Path(sweep_cache_path).read_text(encoding="utf-8"))
    rows = [
        r for r in data.values()
        if r["openems"]["l_at_1ghz_nh"] < 1000.0 and r["openems"]["r_eff_ohm"][0] < 1000.0
    ]
    train_rows = [r for r in rows if r["point"]["split"] == "train"]
    test_rows = [r for r in rows if r["point"]["split"] == "test"]

    def _skin_slope(r: Dict[str, Any]) -> float:
        em = r["openems"]
        freqs = np.asarray(em["freqs_ghz"], dtype=float)
        reff = np.asarray(em["r_eff_ohm"], dtype=float)
        f_srf = r["fitted_pi"]["f_srf_ghz"]
        # Measure skin-effect slope well below f_SRF (<= 0.4 * f_SRF, or <= 12 GHz)
        f_hi = min(12.0, 0.4 * f_srf) if f_srf > 0 else 12.0
        idx = int(np.argmin(np.abs(freqs - max(freqs[1], f_hi))))
        idx = max(idx, 1)
        dr = max(0.0, float(reff[idx] - reff[0]))
        df = max(1e-3, float(math.sqrt(freqs[idx]) - math.sqrt(freqs[0])))
        return dr / df

    def _ceff_ff(r: Dict[str, Any]) -> float:
        l_h = r["openems"]["l_at_1ghz_nh"] * 1e-9
        f_hz = max(r["fitted_pi"]["f_srf_ghz"], 0.1) * 1e9
        return 1.0 / ((2.0 * math.pi * f_hz) ** 2 * max(l_h, 1e-15)) * 1e15

    def extract_arrays(rs: List[Dict[str, Any]]) -> Dict[str, np.ndarray]:
        return {
            "n": np.array([r["features"]["n_turns"] for r in rs], dtype=float),
            "w": np.array([r["features"]["width_um"] for r in rs], dtype=float),
            "s": np.array([r["features"]["space_um"] for r in rs], dtype=float),
            "d_out": np.array([r["features"]["d_out_um"] for r in rs], dtype=float),
            "d_avg": np.array([r["features"]["d_avg_um"] for r in rs], dtype=float),
            "rho": np.array([r["features"]["rho"] for r in rs], dtype=float),
            "l_wire": np.array([r["features"]["wire_length_um"] for r in rs], dtype=float),
            "area": np.array([r["features"]["metal_area_um2"] for r in rs], dtype=float),
            "t": np.array([r["features"]["thickness_um"] for r in rs], dtype=float),
            "rsq": np.array([r["features"]["sheet_ohm_per_sq"] for r in rs], dtype=float),
            "zbot": np.array([r["features"]["z_bottom_um"] for r in rs], dtype=float),
            "eps_ox": np.array([r["features"]["ox_eps_r"] for r in rs], dtype=float),
            "via_cnt": np.array([r["features"]["via_count"] for r in rs], dtype=float),
            "is_abut": np.array([1.0 if r["point"]["topology"] == "Abutted_2x2_Spiral" else 0.0 for r in rs], dtype=float),
            # Targets from openEMS
            "y_ls": np.array([r["openems"]["l_at_1ghz_nh"] for r in rs], dtype=float),
            "y_rdc": np.array([r["fitted_pi"]["r_dc_ohm"] for r in rs], dtype=float),
            "y_rsk": np.array([_skin_slope(r) for r in rs], dtype=float),
            "y_ceff": np.array([_ceff_ff(r) for r in rs], dtype=float),
            "y_fsrf": np.array([r["fitted_pi"]["f_srf_ghz"] for r in rs], dtype=float),
        }

    tr = extract_arrays(train_rows)
    te = extract_arrays(test_rows)

    # 1. Inductance Ls(w, s, N, D_out): modified Mohan current-sheet law
    def pred_ls(c: np.ndarray, a: Dict[str, np.ndarray]) -> np.ndarray:
        d_m = a["d_avg"] * 1e-6
        core = np.maximum(0.15, np.log(np.maximum(c[1] / a["rho"], 1.05)) + c[2] * a["rho"] + c[3] * a["rho"] ** 2)
        return c[0] * 0.5 * MU0 * (a["n"] ** 2) * d_m * core * 1e9 * (1.0 + c[4] * a["is_abut"])

    sol_ls = least_squares(
        lambda c: (pred_ls(c, tr) - tr["y_ls"]) / np.maximum(tr["y_ls"], 0.05),
        x0=np.array([1.0, 2.46, 0.0, 0.2, 0.0]),
        bounds=([0.2, 1.2, -1.5, -1.5, -0.5], [3.0, 8.0, 1.5, 1.5, 1.0]),
    )
    c_ls = sol_ls.x

    # 2. DC resistance Rdc(w, L_wire): Rdc = c0 * rsq * (L_wire / w) + c1 / max(via_cnt, 1) + c2
    def pred_rdc(c: np.ndarray, a: Dict[str, np.ndarray]) -> np.ndarray:
        return c[0] * a["rsq"] * (a["l_wire"] / a["w"]) + c[1] / np.maximum(a["via_cnt"], 1.0) + c[2]

    sol_rdc = least_squares(
        lambda c: (pred_rdc(c, tr) - tr["y_rdc"]) / np.maximum(tr["y_rdc"], 0.02),
        x0=np.array([1.0, 0.5, 0.01]),
        bounds=([0.2, 0.0, 0.0], [5.0, 10.0, 1.0]),
    )
    c_rdc = sol_rdc.x

    # 3. Skin-effect resistance Rskin(w, t, f): Rsk(1GHz) = c0 * (L_wire / (2*(w+t))) + c1 * (N - 1) + c2
    def pred_rsk(c: np.ndarray, a: Dict[str, np.ndarray]) -> np.ndarray:
        return c[0] * (a["l_wire"] / (2.0 * (a["w"] + a["t"]))) + c[1] * np.maximum(a["n"] - 1.0, 0.0) + c[2]

    sol_rsk = least_squares(
        lambda c: (pred_rsk(c, tr) - tr["y_rsk"]) / np.maximum(tr["y_rsk"], 0.05),
        x0=np.array([0.005, 0.02, 0.01]),
        bounds=([0.0, 0.0, 0.0], [0.5, 2.0, 1.0]),
    )
    c_rsk = sol_rsk.x

    # 4 & 5. Effective parasitic capacitance Ceff = Cp(s, N) + 0.5 * Cox(A, z_bot)
    def pred_cp(c: np.ndarray, a: Dict[str, np.ndarray]) -> np.ndarray:
        return c[0] * (a["l_wire"] * a["t"] / a["s"]) * 1e-3 + c[1] * (a["n"] * a["w"] * a["w"] * 1e-3) + c[2]

    def pred_cox(c: np.ndarray, a: Dict[str, np.ndarray]) -> np.ndarray:
        eps0_ff_per_um = 8.854e-3
        return c[0] * eps0_ff_per_um * a["eps_ox"] * (a["area"] / a["zbot"])

    def pred_ceff(c: np.ndarray, a: Dict[str, np.ndarray]) -> np.ndarray:
        return pred_cp(c[:3], a) + 0.5 * pred_cox(c[3:4], a)

    sol_ceff = least_squares(
        lambda c: (pred_ceff(c, tr) - tr["y_ceff"]) / np.maximum(tr["y_ceff"], 1.0),
        x0=np.array([0.2, 0.2, 2.0, 0.6]),
        bounds=([0.0, 0.0, 0.0, 0.05], [5.0, 5.0, 30.0, 3.0]),
    )
    c_cp = sol_ceff.x[:3]
    c_cox = np.array([sol_ceff.x[3], 0.0])

    # 6. Self-resonant frequency f_SRF from regressed Ls, Cp, Cox
    def pred_fsrf(a: Dict[str, np.ndarray]) -> np.ndarray:
        ls_h = pred_ls(c_ls, a) * 1e-9
        c_eff_f = (pred_cp(c_cp, a) + 0.5 * pred_cox(c_cox, a)) * 1e-15
        return 1.0 / (2.0 * math.pi * np.sqrt(np.maximum(ls_h * c_eff_f, 1e-30))) / 1e9

    metrics = {
        "ls_nh": {"train_mape_pct": round(_mape(tr["y_ls"], pred_ls(c_ls, tr)), 2), "test_mape_pct": round(_mape(te["y_ls"], pred_ls(c_ls, te)), 2)},
        "r_dc_ohm": {"train_mape_pct": round(_mape(tr["y_rdc"], pred_rdc(c_rdc, tr)), 2), "test_mape_pct": round(_mape(te["y_rdc"], pred_rdc(c_rdc, te)), 2)},
        "r_skin_ohm": {"train_mape_pct": round(_mape(tr["y_rsk"], pred_rsk(c_rsk, tr)), 2), "test_mape_pct": round(_mape(te["y_rsk"], pred_rsk(c_rsk, te)), 2)},
        "c_eff_ff": {"train_mape_pct": round(_mape(tr["y_ceff"], pred_ceff(sol_ceff.x, tr)), 2), "test_mape_pct": round(_mape(te["y_ceff"], pred_ceff(sol_ceff.x, te)), 2)},
        "f_srf_ghz": {"train_mape_pct": round(_mape(tr["y_fsrf"], pred_fsrf(tr)), 2), "test_mape_pct": round(_mape(te["y_fsrf"], pred_fsrf(te)), 2)},
    }

    # Build per-point comparison table for website & reporting
    all_arr = extract_arrays(rows)
    ls_p = pred_ls(c_ls, all_arr)
    rdc_p = pred_rdc(c_rdc, all_arr)
    rsk_p = pred_rsk(c_rsk, all_arr)
    cp_p = pred_cp(c_cp, all_arr)
    cox_p = pred_cox(c_cox, all_arr)
    ceff_p = pred_ceff(sol_ceff.x, all_arr)
    fsrf_p = pred_fsrf(all_arr)

    points_table = []
    for i, r in enumerate(rows):
        pt = r["point"]
        points_table.append({
            "key": pt["key"],
            "topology": pt["topology"],
            "stackup": pt["stackup_name"],
            "split": pt["split"],
            "turns": pt["turns"],
            "width_um": pt["width_um"],
            "space_um": pt["space_um"],
            "cell_size_um": pt["cell_size_um"],
            "d_out_um": r["features"]["d_out_um"],
            "wire_length_um": round(r["features"]["wire_length_um"], 1),
            "ls_em_nh": round(float(all_arr["y_ls"][i]), 4),
            "ls_pred_nh": round(float(ls_p[i]), 4),
            "rdc_em_ohm": round(float(all_arr["y_rdc"][i]), 4),
            "rdc_pred_ohm": round(float(rdc_p[i]), 4),
            "rsk_em_ohm": round(float(all_arr["y_rsk"][i]), 4),
            "rsk_pred_ohm": round(float(rsk_p[i]), 4),
            "ceff_em_ff": round(float(all_arr["y_ceff"][i]), 2),
            "ceff_pred_ff": round(float(ceff_p[i]), 2),
            "cp_pred_ff": round(float(cp_p[i]), 2),
            "cox_pred_ff": round(float(cox_p[i]), 2),
            "fsrf_em_ghz": round(float(all_arr["y_fsrf"][i]), 2),
            "fsrf_pred_ghz": round(float(fsrf_p[i]), 2),
        })

    # Smooth scaling curve for D_out sweep (80..220 um, N=1,2,3 on GENERIC_2L_10U_1U, w=10, s=1)
    d_grid = np.linspace(80.0, 220.0, 15)
    curves: Dict[str, List[Dict[str, float]]] = {}
    for n_t in (1, 2, 3):
        curve_pts = []
        for d_val in d_grid:
            pitch = 11.0
            d_in = max(10.0, d_val - 2.0 * n_t * pitch - 20.0)
            d_avg = 0.5 * (d_val + d_in)
            rho = max(0.05, min(0.95, (d_val - d_in) / (d_val + d_in)))
            l_wire = 4.0 * n_t * d_avg
            area = l_wire * 10.0
            a_pt = {
                "n": np.array([float(n_t)]),
                "w": np.array([10.0]),
                "s": np.array([1.0]),
                "d_out": np.array([d_val]),
                "d_avg": np.array([d_avg]),
                "rho": np.array([rho]),
                "l_wire": np.array([l_wire]),
                "area": np.array([area]),
                "t": np.array([3.0]),
                "rsq": np.array([0.01]),
                "zbot": np.array([8.0]),
                "eps_ox": np.array([3.9]),
                "via_cnt": np.array([9.0]),
                "is_abut": np.array([0.0]),
            }
            curve_pts.append({
                "d_out_um": round(float(d_val), 1),
                "ls_nh": round(float(pred_ls(c_ls, a_pt)[0]), 4),
                "rdc_ohm": round(float(pred_rdc(c_rdc, a_pt)[0]), 4),
                "fsrf_ghz": round(float(pred_fsrf(a_pt)[0]), 2),
            })
        curves[f"N={n_t}"] = curve_pts

    return {
        "num_total": len(rows),
        "num_train": len(train_rows),
        "num_test": len(test_rows),
        "coefficients": {
            "ls_mohan": [round(float(v), 5) for v in c_ls],
            "r_dc": [round(float(v), 5) for v in c_rdc],
            "r_skin": [round(float(v), 5) for v in c_rsk],
            "c_p": [round(float(v), 5) for v in c_cp],
            "c_ox": [round(float(v), 5) for v in c_cox],
        },
        "metrics": metrics,
        "points": points_table,
        "scaling_curves": curves,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--sweep-out", default="outputs/sizing_sweep_cache.json")
    parser.add_argument("--summary-out", default="outputs/sizing_regression.json")
    args = parser.parse_args()

    run_sizing_sweep(sweep_cache_path=args.sweep_out, force=args.force)
    summary = fit_scaling_laws(sweep_cache_path=args.sweep_out)
    Path(args.summary_out).write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print("Regression metrics:", json.dumps(summary["metrics"], indent=2))


if __name__ == "__main__":
    main()
