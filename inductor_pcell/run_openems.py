"""Run openEMS 3D FDTD sweep across IC & PCB stackups and cache fitted pi-models."""

from __future__ import annotations

import argparse
from dataclasses import asdict
import json
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

from .catalog import (
    BroadsideStackedTransformer,
    CoupledSegmentTile,
    CrossoverBridgeTile,
    DifferentialSymmetricInductor,
    InterleavedTransformer,
    QuarterBroadsideTile,
    QuarterSpiralTile,
    SingleLayerSpiral,
    SymmetricHalfTurnTile,
)
from .compose import AbutmentComposer, TilePlacement
from .em_openems import fit_pi_model_to_openems, run_openems_1port, run_openems_2port
from .pcell import PCell
from .physics import extract_pi_model
from .stackup import (
    GENERIC_2L_10U_1U,
    IHP_SG13G2_THICK,
    PCB_FR4_2L,
    PCB_ROGERS_RO4350B,
    Stackup,
)


def _design_cases() -> List[Tuple[str, int, PCell]]:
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

    coupled_3x1 = AbutmentComposer(
        "Abutted_3x1_CoupledLine",
        [
            TilePlacement(CoupledSegmentTile(), row=0, col=0),
            TilePlacement(CoupledSegmentTile(), row=0, col=1),
            TilePlacement(CoupledSegmentTile(), row=0, col=2),
        ],
    )
    twisted_2x1 = AbutmentComposer(
        "Abutted_2x1_TwistedCoupler",
        [
            TilePlacement(CrossoverBridgeTile(), row=0, col=0),
            TilePlacement(CrossoverBridgeTile(), row=0, col=1, mirror_y=True),
        ],
    )

    return [
        ("SingleLayerSpiral_1T", 1, SingleLayerSpiral(turns=1, exit_via_underpass=True)),
        ("SingleLayerSpiral_2T", 1, SingleLayerSpiral(turns=2, exit_via_underpass=True)),
        ("SingleLayerSpiral_3T", 1, SingleLayerSpiral(turns=3, exit_via_underpass=True)),
        ("DiffSymInductor", 1, DifferentialSymmetricInductor(center_tap=True)),
        ("Abutted_2x1_SymInductor", 1, sym_2x1),
        ("Abutted_2x2_Spiral", 1, spiral_2x2),
        ("InterleavedTransformer", 2, InterleavedTransformer()),
        ("BroadsideTransformer", 2, BroadsideStackedTransformer()),
        ("Abutted_2x2_BroadsideTransformer", 2, xfmr_2x2),
        ("Abutted_3x1_CoupledLine", 2, coupled_3x1),
        ("Abutted_2x1_TwistedCoupler", 2, twisted_2x1),
    ]


def run_sweep(
    stackups: Sequence[Stackup],
    out_path: str | Path = "outputs/openems_cache.json",
    force: bool = False,
) -> Path:
    out = Path(out_path).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    results: Dict[str, Any] = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}

    cases = _design_cases()
    for st in stackups:
        for item_id, n_ports, pcell in cases:
            key = f"{item_id}__{st.name}"
            if key in results and not force:
                print(f"[SKIP cached] {key}")
                continue

            spec = pcell.build(st)
            init = extract_pi_model(spec, st)
            em = run_openems_2port(spec, st) if n_ports == 2 else run_openems_1port(spec, st)
            fit = fit_pi_model_to_openems(em, init)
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
            out.write_text(json.dumps(results, indent=2), encoding="utf-8")
            k_info = f" k={em.k_coupling}" if em.k_coupling is not None else ""
            print(
                f"[{key}] t={em.sim_time_s}s L={em.l_at_1ghz_nh}nH Qpk={em.q_peak}@{em.f_q_peak_ghz}GHz"
                f"{k_info} f_SRF={em.f_srf_ghz} | Fit Ls={fit.params.l_s_nh}nH Z_RMSE={fit.z_rel_rmse_pct}%"
            )

    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--stackups", nargs="+", default=["GENERIC_2L_10U_1U", "IHP_SG13G2_THICK", "PCB_FR4_2L", "PCB_ROGERS_RO4350B"])
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--out", default="outputs/openems_cache.json")
    args = parser.parse_args()

    by_name = {
        "GENERIC_2L_10U_1U": GENERIC_2L_10U_1U,
        "IHP_SG13G2_THICK": IHP_SG13G2_THICK,
        "PCB_FR4_2L": PCB_FR4_2L,
        "PCB_ROGERS_RO4350B": PCB_ROGERS_RO4350B,
    }
    selected = [by_name[n] for n in args.stackups]
    p = run_sweep(selected, out_path=args.out, force=args.force)
    print(f"Saved {p}")


if __name__ == "__main__":
    main()
