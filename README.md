# inductor-pcell

Parametric vector Python PCell and abuttable topology library for exploring **1–2 layer**, **1-port / 2-port / N-port** inductors and transformers—without pixelated/bitmap grids.

## Features
- **Non-pixelated vector geometry:** Continuous centerline polylines (`manhattan` or `octagonal` $45^\circ$ bends) compiled to GDSII via `gdstk`.
- **Thick-metal PDK presets:** Includes `GENERIC_2L_10U_1U` ($w = 10\,\mu\text{m}, s = 1\,\mu\text{m}, 100\,\mu\text{m}\times 100\,\mu\text{m}$ cell) and `IHP_SG13G2_THICK` (`TopMetal1`, `TopMetal2`, `TopVia2`).
- **Abuttable unit-cell motifs:** Individual $100\,\mu\text{m}\times 100\,\mu\text{m}$ motif PCells (incomplete alone) stitch seamlessly via `AbutmentComposer` (rotation, mirroring, port-stitching, and `networkx` + `gdstk` composite DRC/topology verification).

## Quickstart
```bash
pytest -v
python3 -m inductor_pcell.demo --out outputs/ --stackup generic
python3 -m inductor_pcell.demo --out outputs/ --stackup ihp
```
