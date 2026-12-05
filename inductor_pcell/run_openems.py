"""Run openEMS 3D FDTD sweep on planar spiral sizing and cache fitted pi-models."""

from __future__ import annotations

from dataclasses import asdict
import json
from pathlib import Path
from typing import Any, Dict

from .catalog import (
    DifferentialSymmetricInductor,
    QuarterSpiralTile,
    SingleLayerSpiral,
    SymmetricHalfTurnTile,
)
from .compose import AbutmentComposer, TilePlacement
from .em_openems import fit_pi_model_to_openems, run_openems_1port
from .physics import extract_pi_model
from .stackup import GENERIC_2L_10U_1U, IHP_SG13G2_THICK


def run_spiral_sweep(out_path: str | Path = "outputs/openems_cache.json") -> Path:
    out = Path(out_path).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)

    half_tile = SymmetricHalfTurnTile()
    sym_2x1 = AbutmentComposer(
        "Abutted_2x1_SymInductor",
        [
            TilePlacement(half_tile, row=0, col=0, rot_deg=0),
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

    cases = [
        ("SingleLayerSpiral_1T", GENERIC_2L_10U_1U, SingleLayerSpiral(turns=1, exit_via_underpass=True)),
        ("SingleLayerSpiral_2T", GENERIC_2L_10U_1U, SingleLayerSpiral(turns=2, exit_via_underpass=True)),
        ("SingleLayerSpiral_3T", GENERIC_2L_10U_1U, SingleLayerSpiral(turns=3, exit_via_underpass=True)),
        ("DiffSymInductor", GENERIC_2L_10U_1U, DifferentialSymmetricInductor(center_tap=True)),
        ("Abutted_2x1_SymInductor", GENERIC_2L_10U_1U, sym_2x1),
        ("Abutted_2x2_Spiral", GENERIC_2L_10U_1U, spiral_2x2),
        ("SingleLayerSpiral_2T", IHP_SG13G2_THICK, SingleLayerSpiral(turns=2, exit_via_underpass=True)),
        ("DiffSymInductor", IHP_SG13G2_THICK, DifferentialSymmetricInductor(center_tap=True)),
    ]

    results: Dict[str, Any] = {}
    for item_id, st, pcell in cases:
        spec = pcell.build(st)
        init = extract_pi_model(spec, st)
        em = run_openems_1port(spec, st)
        fit = fit_pi_model_to_openems(em, init)
        key = f"{item_id}__{st.name}"
        results[key] = {
            "item_id": item_id,
            "stackup": st.name,
            "openems": asdict(em),
            "fitted_pi": asdict(fit.params),
            "z_rel_rmse_pct": fit.z_rel_rmse_pct,
            "q_rmse": fit.q_rmse,
            "fitted_s11_db": fit.fitted_s11_db,
            "fitted_q": fit.fitted_q,
        }
        print(
            f"[{key}] L@1GHz={em.l_at_1ghz_nh}nH Q_peak={em.q_peak}@{em.f_q_peak_ghz}GHz | "
            f"Fit: Ls={fit.params.l_s_nh}nH Cp={fit.params.c_p_ff}fF Cox={fit.params.c_ox_ff}fF | "
            f"Z_RMSE={fit.z_rel_rmse_pct}% Q_RMSE={fit.q_rmse}"
        )

    out.write_text(json.dumps(results, indent=2), encoding="utf-8")
    return out


if __name__ == "__main__":
    p = run_spiral_sweep()
    print(f"Saved {p}")
