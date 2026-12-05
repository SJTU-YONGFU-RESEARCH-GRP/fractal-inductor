"""Export the PCell catalog (vector polygons, DRC/LVS status, GDS files) to websites/data/."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any, Dict, List, Tuple
import gdstk

from .catalog import (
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
from .compose import AbutmentComposer, TilePlacement
from .pcell import PCell
from .rules import write_klayout_drc_deck
from .stackup import GENERIC_2L_10U_1U, IHP_SG13G2_THICK, Stackup


def _catalog_entries() -> List[Tuple[str, str, str, str, PCell]]:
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

    coupled_3x1 = AbutmentComposer(
        "Abutted_3x1_CoupledLine",
        [
            TilePlacement(CoupledSegmentTile(), row=0, col=0),
            TilePlacement(CoupledSegmentTile(), row=0, col=1),
            TilePlacement(CoupledSegmentTile(), row=0, col=2),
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

    return [
        ("SingleLayerSpiral_2T", "2-Turn Planar Spiral", "standalone", "2-turn planar spiral with maximized via array underpass", SingleLayerSpiral(turns=2, exit_via_underpass=True)),
        ("DiffSymInductor", "Differential Symmetric Inductor", "standalone", "Continuous M2 symmetric differential inductor with M1 crossover and center tap", DifferentialSymmetricInductor(center_tap=True)),
        ("InterleavedTransformer", "Interleaved 2-Port Transformer", "standalone", "Planar interleaved 2-port transformer with M1 exit bridges", InterleavedTransformer()),
        ("BroadsideTransformer", "Broadside Stacked Transformer", "standalone", "2-layer broadside-coupled vertical transformer (M2 over M1)", BroadsideStackedTransformer()),
        ("MultiPortCoupled_3L", "3-Line Coupled Array", "standalone", "3-line 2-layer N-port coupled transmission array", MultiPortCoupledArray(num_lines=3)),
        ("Abutted_2x1_SymInductor", "2×1 Abutted Symmetric Inductor", "abutted", "2x1 mirrored SymmetricHalfTurnTile forming a 1-port inductor", sym_2x1),
        ("Abutted_2x2_Spiral", "2×2 Abutted Quarter Spiral", "abutted", "2x2 rotated QuarterSpiralTile array forming a 200x200um 1-port spiral", spiral_2x2),
        ("Abutted_2x2_BroadsideTransformer", "2×2 Abutted Broadside Transformer", "abutted", "2x2 rotated QuarterBroadsideTile array forming a 200x200um 2-port transformer", xfmr_2x2),
        ("Abutted_3x1_CoupledLine", "3×1 Abutted Coupled Line", "abutted", "3x1 chained CoupledSegmentTile broadside coupler", coupled_3x1),
        ("Abutted_2x1_TwistedCoupler", "2×1 Abutted Twisted Coupler", "abutted", "2x1 chained CrossoverBridgeTile twisted differential coupler", twisted_2x1),
        ("Abutted_2x1_TappedLine", "2×1 Abutted Tapped Line", "abutted", "2x1 chained TapJunctionTile multi-tap line", tapped_2x1),
        ("QuarterSpiralTile", "Quarter Spiral Motif", "motif", "Incomplete 90-degree quarter-turn motif (valid upon 2x2 abutment)", q_closed),
        ("QuarterBroadsideTile", "Quarter Broadside Motif", "motif", "Incomplete 2-layer broadside quarter-turn motif (valid upon 2x2 abutment)", qb_closed),
        ("SymmetricHalfTurnTile", "Symmetric Half-Turn Motif", "motif", "Left-half differential loop motif (valid upon 2x1 mirror)", half_tile),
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
) -> Dict[str, Any]:
    spec = pcell.build(stackup)
    report = pcell.verify(stackup)
    gds_filename = f"{item_id}_{stackup.name}.gds"
    pcell.write_gds(gds_dir / gds_filename, stackup)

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
    wire_length_um = 0.0
    r_dc_ohm = 0.0
    for trace in spec.traces:
        lspec = stackup.get_layer(trace.layer)
        pts = trace.resolved_points()
        seg_len = sum(
            math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1])
            for i in range(len(pts) - 1)
        )
        wire_length_um += seg_len
        r_dc_ohm += lspec.sheet_ohm_per_sq * (seg_len / max(trace.width_um, 1e-6))

    all_metal_gdstk = []
    for trace in spec.traces:
        lspec = stackup.get_layer(trace.layer)
        all_metal_gdstk.extend(trace.to_polygons(lspec.gds_layer, lspec.gds_datatype))
    metal_area_um2 = sum(p.area() for p in all_metal_gdstk)
    footprint_um2 = spec.cell_size_um[0] * spec.cell_size_um[1]
    # First-order analytical inductance proxy (~1 nH/mm for planar thick-metal traces)
    est_l_nh = 0.001 * wire_length_um

    return {
        "id": item_id,
        "display_name": display_name,
        "stackup": stackup.name,
        "category": category,
        "description": description,
        "device_kind": report.device_kind,
        "drc_passed": report.drc_passed,
        "lvs_passed": report.lvs_passed,
        "is_complete_device": report.is_complete_device,
        "num_external_ports": report.num_external_ports,
        "num_abut_ports": report.num_abut_ports,
        "cell_size_um": list(spec.cell_size_um),
        "grid": list(spec.metadata.get("grid", [1, 1])),
        "gds_url": f"assets/gds/{gds_filename}",
        "metrics": {
            "wire_length_um": round(wire_length_um, 2),
            "metal_area_um2": round(metal_area_um2, 2),
            "footprint_um2": round(footprint_um2, 2),
            "fill_pct": round(100.0 * metal_area_um2 / max(footprint_um2, 1.0), 1),
            "r_dc_ohm": round(r_dc_ohm, 3),
            "est_l_nh": round(est_l_nh, 3),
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
    rules_dir = out / "assets" / "rules"
    data_dir.mkdir(parents=True, exist_ok=True)
    gds_dir.mkdir(parents=True, exist_ok=True)
    rules_dir.mkdir(parents=True, exist_ok=True)

    write_klayout_drc_deck(rules_dir / "generic_2l_10u_1u.drc", GENERIC_2L_10U_1U)
    write_klayout_drc_deck(rules_dir / "ihp_sg13g2_thick.drc", IHP_SG13G2_THICK)

    items: List[Dict[str, Any]] = []
    for stackup in (GENERIC_2L_10U_1U, IHP_SG13G2_THICK):
        for item_id, display_name, category, desc, pcell in _catalog_entries():
            items.append(_serialize_pcell(item_id, display_name, category, desc, pcell, stackup, gds_dir))

    stackup_info = []
    for st in (GENERIC_2L_10U_1U, IHP_SG13G2_THICK):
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

    payload = {"items": items, "stackups": stackup_info}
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
