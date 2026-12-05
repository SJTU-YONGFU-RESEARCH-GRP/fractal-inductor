"""Run openEMS 3D FDTD sweep on planar spiral sizing and cache fitted pi-models."""

from __future__ import annotations

from dataclasses import asdict
import json
from pathlib import Path
from typing import Any, Dict

from .catalog import SingleLayerSpiral
from .em_openems import fit_pi_model_to_openems, run_openems_1port
from .physics import extract_pi_model
from .stackup import GENERIC_2L_10U_1U, IHP_SG13G2_THICK


def run_spiral_sweep(out_path: str | Path = "outputs/openems_cache.json") -> Path:
    out = Path(out_path).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)

    cases = [
        ("SingleLayerSpiral_1T", GENERIC_2L_10U_1U, SingleLayerSpiral(turns=1, exit_via_underpass=True)),
        ("SingleLayerSpiral_2T", GENERIC_2L_10U_1U, SingleLayerSpiral(turns=2, exit_via_underpass=True)),
        ("SingleLayerSpiral_3T", GENERIC_2L_10U_1U, SingleLayerSpiral(turns=3, exit_via_underpass=True)),
        ("SingleLayerSpiral_2T", IHP_SG13G2_THICK, SingleLayerSpiral(turns=2, exit_via_underpass=True)),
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
