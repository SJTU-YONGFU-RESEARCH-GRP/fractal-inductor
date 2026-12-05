---
name: inductor
description: >-
  Agentic AI workflow to ideate, formulate, compose, and verify novel
  non-pixelated 1-2 layer inductor and transformer topologies (1-port, 2-port,
  N-port, and abuttable unit-cell motifs) using the inductor_pcell Python
  library for generic 10um/1um rules or thick-metal PDKs such as IHP SG13G2.
---

# Agentic Inductor & Transformer Topology Exploration Skill

Use this skill to leverage the AI model to **invent, formalize, compose, and verify new 1–2 layer inductor and transformer structures** as clean parametric Python PCells (`inductor_pcell`), building a diverse topological library for future spec-driven optimization.

## Core Design Constraints
- **Zero Pixelation:** Represent all conductors as continuous vector centerlines (`TracePath` with `manhattan` or `octagonal` $45^\circ$ bends) and `ViaArray`s—never bitmaps or pixel grids.
- **Stackups:**
  - Default exploration: `GENERIC_2L_10U_1U` ($w = 10\,\mu\text{m}$, $s = 1\,\mu\text{m}$, $100\,\mu\text{m} \times 100\,\mu\text{m}$ cell).
  - Thick-metal PDK: `IHP_SG13G2_THICK` (`TopMetal1`, `TopMetal2`, `TopVia2`).
- **Abutment Contract:** Place `role="abut"` boundary pins on canonical `discrete_edge_slots(cell_span_um, width_um, space_um)` offsets so independent motif cells can be rotated, mirrored, and stitched into larger valid devices. Tag intentional open terminations as `role="stub"`.

---

## Agentic Ideation & Exploration Flow

Follow this closed-loop workflow whenever asked to explore or invent new structures:

### 1. First-Principles Topology Ideation (Divergent Thinking)
Before writing code, reason explicitly about electromagnetic and geometric mechanisms to propose **distinct topological concepts** (not minor parameter tweaks):
- **Flux & EMI shaping:** Figure-8 / twisted-loop differential inductors (far-field magnetic cancellation), octagonal vs. chamfered loops, flux-concentrating multi-turn returns.
- **Coupling architectures (2-port / $N$-port):**
  - *Planar interleaved / edge-coupled* vs. *2-layer broadside-stacked* vs. *hybrid series-parallel* windings.
  - *Asymmetric turns-ratio* ($1:2$, $1:3$, $2:3$) transformers, center-tapped baluns (Marchand / Guanella), multi-tap autotransformers, and $N$-port coupled-line networks.
- **Compositional / Abuttable Motifs:**
  - Design $100\,\mu\text{m} \times 100\,\mu\text{m}$ unit cells that are *incomplete alone* (corners, crossover swaps, coupled-line couplers, center-tap junctions, quarter-windings) and become valid 1/2/$N$-port devices when tiled ($2\times 1$, $2\times 2$, $3\times 1$, $3\times 3$) with rotations and mirrors.
  - Check **flux-sign consistency** across tiles so adjacent windings add constructively (or intentionally cancel for figure-8 EMI rejection).

### 2. Parametric Python PCell Formulation
Translate each new topology into a clean, reusable `PCell` subclass (or `AbutmentComposer` recipe) rather than hardcoded polygons:
- Expose meaningful geometric parameters (`turns`, `width_um`, `space_um`, `bend_style`, `tap_offset`, `ratio`, etc.) with sensible defaults for $100\,\mu\text{m} \times 100\,\mu\text{m}$.
- Keep standalone devices in `inductor_pcell/catalog/standalone.py` and modular tiles in `inductor_pcell/catalog/motifs.py` (or a dedicated module under `inductor_pcell/catalog/`).
- Document the topology's physical intent in its docstring and `PCellSpec.metadata` (`topology`, `ports`, `layers`, `coupling_mode`, `symmetry`, `design_rationale`).

### 3. Automated Verification & Self-Critique Loop
For every generated PCell and abutted composite:
1. **Run DRC & LVS Verification:**
   ```python
   report = pcell.verify(stackup)
   assert report.drc_passed and report.lvs_passed and report.is_complete_device
   ```
   - **DRC Rules:** Min width ($10\,\mu\text{m}$ default), min spacing ($1\,\mu\text{m}$ default, inter-net & turn-to-turn), cell bounds, and via enclosure.
   - **LVS Rules (Polygon-Extracted):** Physical connected components extracted from `gdstk` polygons + via cuts must match the declared port schematic with zero opens, zero physical shorts, zero floating islands, and valid port-to-metal contact.
   - Inspect `report.drc_errors`, `report.lvs_report.opens`, `report.lvs_report.shorts`, `report.floating_traces`, and `report.num_abut_ports`; refine geometry until both DRC and LVS are clean.
2. **Visual Geometry Inspection:**
   - Render `pcell.plot(stackup)` to PNG and inspect it visually (or export `.gds` via `pcell.write_gds(...)`) to verify clean $45^\circ$/Manhattan routing, symmetric crossovers, no acute-angle artifacts, and seamless tile boundaries.
3. **Cross-Stackup Check:**
   - Verify on both `GENERIC_2L_10U_1U` and `IHP_SG13G2_THICK` (or parameterize spacing where thick-metal DRC differs).

### 4. Catalog, Test, and Archive
- Add focused regression tests in `tests/` verifying DRC pass, port count, and motif-to-composite completeness.
- Run `pytest -v` to ensure the full catalog remains clean and ready for downstream spec-driven optimization.
