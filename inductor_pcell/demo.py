"""Demo script generating GDSII layouts and PNG previews for standalone & abutted PCells."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import List, Tuple
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from .catalog import (
    BroadsideStackedTransformer,
    CoupledSegmentTile,
    DifferentialSymmetricInductor,
    InterleavedTransformer,
    MultiPortCoupledArray,
    QuarterSpiralTile,
    SingleLayerSpiral,
    SymmetricHalfTurnTile,
    TapJunctionTile,
)
from .compose import AbutmentComposer, TilePlacement
from .pcell import PCell
from .stackup import GENERIC_2L_10U_1U, IHP_SG13G2_THICK, PCB_FR4_2L, PCB_ROGERS_RO4350B


def build_demo_gallery() -> List[Tuple[str, PCell]]:
    half_tile = SymmetricHalfTurnTile()
    sym_2x1 = AbutmentComposer(
        "Abutted_2x1_SymmetricInductor",
        [
            TilePlacement(half_tile, row=0, col=0, rot_deg=0),
            TilePlacement(half_tile, row=0, col=1, mirror_x=True),
        ],
    )

    q_closed = QuarterSpiralTile(turns=1, open_end=False)
    q_open = QuarterSpiralTile(turns=1, open_end=True)
    spiral_2x2 = AbutmentComposer(
        "Abutted_2x2_QuarterSpiral",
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

    return [
        ("SingleLayerSpiral_2T", SingleLayerSpiral(turns=2, exit_via_underpass=True)),
        ("DiffSymInductor", DifferentialSymmetricInductor(center_tap=True)),
        ("InterleavedTransformer", InterleavedTransformer()),
        ("BroadsideTransformer", BroadsideStackedTransformer()),
        ("MultiPortCoupled_3L", MultiPortCoupledArray(num_lines=3)),
        ("Abutted_2x1_SymInductor", sym_2x1),
        ("Abutted_2x2_Spiral", spiral_2x2),
        ("Abutted_3x1_TappedCoupled", coupled_3x1),
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate demo GDSII and PNG previews.")
    parser.add_argument("--out", default="outputs", help="Output directory")
    parser.add_argument("--stackup", choices=["generic", "ihp", "fr4", "rogers"], default="generic")
    args = parser.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    stackup_map = {
        "generic": GENERIC_2L_10U_1U,
        "ihp": IHP_SG13G2_THICK,
        "fr4": PCB_FR4_2L,
        "rogers": PCB_ROGERS_RO4350B,
    }
    stackup = stackup_map[args.stackup]

    gallery = build_demo_gallery()
    fig, axes = plt.subplots(2, 4, figsize=(18, 9))
    axes_flat = axes.flatten()

    for idx, (label, pcell) in enumerate(gallery):
        report = pcell.verify(stackup)
        gds_path = out_dir / f"{label}_{stackup.name}.gds"
        pcell.write_gds(gds_path, stackup)
        pcell.plot(stackup, ax=axes_flat[idx], title=f"{label}\n({report.device_kind}, DRC={'OK' if report.passed else 'FAIL'})")
        print(
            f"[{label}] kind={report.device_kind} drc={report.drc_passed} "
            f"shorts={len(report.unintended_shorts)} complete={report.is_complete_device} -> {gds_path}"
        )
        if not report.passed:
            print("  Errors:", report.drc_errors, report.unintended_shorts)

    fig.tight_layout()
    png_path = out_dir / f"gallery_{stackup.name}.png"
    fig.savefig(png_path, dpi=150)
    print(f"Saved gallery preview to {png_path}")


if __name__ == "__main__":
    main()
