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
from .physics import extract_pi_model, sweep_sparameters
from .rules import write_klayout_drc_deck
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
        ("SingleLayerSpiral_1T", "1-Turn Planar Spiral", "standalone", "1-turn planar spiral with maximized via array underpass", SingleLayerSpiral(turns=1, exit_via_underpass=True)),
        ("SingleLayerSpiral_2T", "2-Turn Planar Spiral", "standalone", "2-turn planar spiral with maximized via array underpass", SingleLayerSpiral(turns=2, exit_via_underpass=True)),
        ("SingleLayerSpiral_3T", "3-Turn Planar Spiral", "standalone", "3-turn planar spiral with maximized via array underpass", SingleLayerSpiral(turns=3, exit_via_underpass=True)),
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
    openems_cache: Dict[str, Any] | None = None,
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
    pi = extract_pi_model(spec, stackup)
    if stackup.substrate.kind.startswith("pcb"):
        import numpy as np
        freqs_pcb = tuple(float(f) for f in np.linspace(0.05, 5.0, 16).round(3))
        sparam = sweep_sparameters(pi, freqs_ghz=freqs_pcb)
    else:
        sparam = sweep_sparameters(pi)
    footprint_um2 = spec.cell_size_um[0] * spec.cell_size_um[1]

    cache_key = f"{item_id}__{stackup.name}"
    cached = openems_cache.get(cache_key) if openems_cache else None
    if cached:
        em = cached["openems"]
        fpi = cached["fitted_pi"]
        em_source = f"openEMS 3D FDTD + Fitted pi-Model (Z_RMSE={cached['z_rel_rmse_pct']}%)"
        pi_dict = {
            "l_s_nh": fpi["l_s_nh"],
            "r_dc_ohm": fpi["r_dc_ohm"],
            "r_skin_ohm_per_sqrt_ghz": fpi["r_skin_ohm_per_sqrt_ghz"],
            "c_p_ff": fpi["c_p_ff"],
            "c_ox_ff": fpi["c_ox_ff"],
            "r_sub_ohm": fpi["r_sub_ohm"],
            "k_coupling": fpi["k_coupling"],
            "f_srf_ghz": fpi["f_srf_ghz"],
        }
        has_2port_s21 = em.get("s21_db") is not None
        sparam_dict = {
            "freqs_ghz": em["freqs_ghz"],
            "s11_db": em["s11_db"],
            "s21_db": em["s21_db"] if has_2port_s21 else cached["fitted_s11_db"],
            "s11_fit_db": cached["fitted_s11_db"],
            "q": em["q"],
            "q_fit": cached["fitted_q"],
            "has_openems_fit": True,
            "is_2port_em": has_2port_s21,
        }
        l_metric = em["l_at_1ghz_nh"]
        q_peak = em["q_peak"]
        f_srf = em["f_srf_ghz"] if em.get("f_srf_ghz") is not None else fpi["f_srf_ghz"]
    else:
        em_source = "Analytical pi-Model (openEMS pending)"
        pi_dict = {
            "l_s_nh": pi.l_s_nh,
            "r_dc_ohm": pi.r_dc_ohm,
            "r_skin_ohm_per_sqrt_ghz": pi.r_skin_ohm_per_sqrt_ghz,
            "c_p_ff": pi.c_p_ff,
            "c_ox_ff": pi.c_ox_ff,
            "r_sub_ohm": pi.r_sub_ohm,
            "k_coupling": pi.k_coupling,
            "f_srf_ghz": pi.f_srf_ghz,
        }
        sparam_dict = sparam
        l_metric = pi.l_s_nh
        q_peak = max(sparam["q"]) if sparam["q"] else 0.0
        f_srf = pi.f_srf_ghz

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
        "em_source": em_source,
        "pi_model": pi_dict,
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
    rules_dir = out / "assets" / "rules"
    data_dir.mkdir(parents=True, exist_ok=True)
    gds_dir.mkdir(parents=True, exist_ok=True)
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
            items.append(_serialize_pcell(item_id, display_name, category, desc, pcell, stackup, gds_dir, openems_cache))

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
