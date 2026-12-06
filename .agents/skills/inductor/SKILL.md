---
name: inductor
description: >-
  Agentic AI workflow to ideate, formulate, compose, and verify novel
  non-pixelated 1-2 layer inductor, transformer, and coupled-line topologies
  (1-port, tapped, 2-port, N-port, and abuttable unit-cell motifs) using
  inductor_pcell across IC (Generic 10um/1um, IHP SG13G2) and PCB (FR-4,
  Rogers RO4350B) stackups, with openEMS 3D FDTD, ABCD/2-pi fitting,
  ngspice parity, sizing regression, and GitHub Pages export.
---

# Agentic Inductor & Transformer Topology Exploration Skill

Use this skill to **invent, formalize, compose, simulate, and verify 1–2 layer inductor, transformer, and transmission-line structures** as clean parametric Python PCells (`inductor_pcell`), backed by polygon DRC/LVS, `openEMS` 3D FDTD, fitted SPICE `.subckt` models, and website benchmarks.

## Core Design Constraints
- **Zero Pixelation:** Represent all conductors as continuous vector centerlines (`TracePath` with `manhattan` or `octagonal` $45^\circ$ bends) and full-width edge-aligned `max_via_array`s (for skin-effect current distribution)—never bitmaps, pixel grids, or undersized single-via bottlenecks.
- **No Patterned Ground Shields (PGS) on `secondary_layer` (`M1` / `TopMetal1` / `B_Cu`):** Do NOT place patterned ground shields on `secondary_layer` in this 2-layer stackup; `secondary_layer` is reserved for underpasses, crossovers, and broadside/stacked windings, and placing a ground shield directly underneath `primary_layer` adds excessive $C_{\text{ox}}$ (degrading $f_{\text{SRF}}$) instead of sitting on a deep Poly/M1 layer.
- **Multi-Stackup Presets (`inductor_pcell/stackup.py`):**
  - IC Generic: `GENERIC_2L_10U_1U` ($w = 25\,\mu\text{m}$, $s = 5\,\mu\text{m}$, $1\,\text{mm} \times 1\,\text{mm}$ / $1000\,\mu\text{m} \times 1000\,\mu\text{m}$ cell, default sweep $0.1\text{--}20\,\text{GHz}$).
  - IC Thick-Metal PDK: `IHP_SG13G2_THICK` (`TopMetal1`, `TopMetal2`, `TopVia2`, $w = 25\,\mu\text{m}$, $s = 5\,\mu\text{m}$, $1\,\text{mm} \times 1\,\text{mm}$ cell, default sweep $0.1\text{--}20\,\text{GHz}$).
  - PCB Standard: `PCB_FR4_2L` ($w = 2000\,\mu\text{m}$, $s = 1000\,\mu\text{m}$, $10\,\text{cm} \times 10\,\text{cm}$ / $100\,\text{mm} \times 100\,\text{mm}$ cell, `F_Cu`/`B_Cu`/`PTH`, default sweep $0.005\text{--}0.5\,\text{GHz}$).
  - PCB RF: `PCB_ROGERS_RO4350B` ($w = 2000\,\mu\text{m}$, $s = 1000\,\mu\text{m}$, $10\,\text{cm} \times 10\,\text{cm}$ cell, default sweep $0.005\text{--}0.5\,\text{GHz}$).
- **Abutment Contract:** Place `role="abut"` boundary pins on canonical `discrete_edge_slots(cell_span_um, width_um, space_um)` offsets so independent motif cells can be rotated, mirrored, and stitched via `AbutmentComposer` into larger valid devices. Tag intentional open terminations as `role="stub"`.

---

## Agentic Ideation & Verification Flow

Follow this closed-loop workflow whenever asked to explore, invent, or characterize structures:

### 1. First-Principles Topology Ideation (Divergent Thinking)
Before writing code, reason explicitly about electromagnetic and geometric mechanisms to propose **distinct topological concepts** (not minor parameter tweaks):
- **Flux & EMI shaping:** Counter-wound Figure-8 / quadrupole differential inductors (far-field magnetic dipole cancellation), octagonal vs. chamfered loops, flux-concentrating multi-turn returns, and 2-layer series-aiding stacked coils.
- **Coupling architectures (2-port / $N$-port):**
  - *Planar interleaved / edge-coupled* vs. *2-layer broadside-stacked* vs. *hybrid series-parallel* windings.
  - *Asymmetric turns-ratio* ($1:2$, $1:3$, $2:3$) transformers, planar center-tapped baluns (Marchand / Guanella), multi-tap autotransformers, and $N$-port coupled-line networks.
- **Compositional / Abuttable Motifs:**
  - Design unit cells that are *incomplete alone* (corners, crossover swaps, coupled-line couplers, center-tap junctions, quarter-windings) and become valid 1/2/$N$-port devices when tiled ($2\times 1$, $2\times 2$, $3\times 1$, $4\times 4$ fractal) with rotations and mirrors.
  - Check **flux-sign consistency** across tiles so adjacent windings add constructively (or intentionally cancel for figure-8 EMI rejection).
- **Target Metrics & Novelty Gate:** Before coding, state the target trade-off (inductance density $L/\text{Area}$, peak $Q$, $f_{\text{SRF}}$, coupling $k$, or common-mode/EMI rejection) and verify the concept is not already covered by `inductor_pcell/catalog/`.

### 2. Parametric Python PCell Formulation
Translate each new topology into a clean, reusable `PCell` subclass (or `AbutmentComposer` recipe) rather than hardcoded polygons:
- **Differential & Port Symmetry Contract:** Terminate differential ports (`P1`/`P2`, `P1_P`/`P1_N`) on the **same metal layer** (`primary_layer`) using localized `max_via_array` transitions rather than asymmetric full-cell-height lower-metal return traces. Balance half-winding layer usage and path lengths to `CT`.
- **Self-Intersection & Multi-Turn Bounds:** When exposing `turns`, validate `(cell_size_um, width_um, space_um)` against inner-turn and crossover-bridge clearances (raising `ValueError` if a bridge would cross an inner turn on the same layer).
- **Clean Via, Taper & Bend Transitions (No Protruding Rectangular Blocks):**
  - Never place `max_via_array` landing pads on 45° chamfered (`octagonal`) corner vertices; place vias on straight segments (typically $\ge 1.5\,w$ from any chamfered corner) so rectangular pads stay inside the trace width and do not trigger PCB spacing violations.
  - Never route a `TracePath` in a 180° fold-back over itself, and avoid overhanging wide return traces (`2*w`) into narrow bends/ports.
  - When tapering trace widths (`w_out` $\to$ `w_in`), turn the corner at `w_out` first and perform the width transition on a straight segment rather than ending `w_out` flush at a corner vertex.
- Expose meaningful geometric parameters (`turns`, `width_um`, `space_um`, `bend_style`, `tap_offset`, `ratio`, etc.) with stackup-aware defaults (`stackup.default_width_um`, `stackup.default_space_um`, `stackup.default_cell_size_um`).
- Use `max_via_array(...)` for inter-layer transitions so via current density matches trace width.
- Keep standalone devices in `inductor_pcell/catalog/standalone.py` and modular tiles in `inductor_pcell/catalog/motifs.py`.
- Document physical intent in docstrings and `PCellSpec.metadata` (`topology`, `ports`, `layers`, `coupling_mode`, `symmetry`, `design_rationale`).

### 3. Automated Verification & Self-Critique Loop
For every generated PCell and abutted composite:
1. **Run DRC & LVS Verification (`inductor_pcell/drc.py`, `inductor_pcell/lvs.py`):**
   ```python
   report = pcell.verify(stackup)
   assert report.drc_passed and report.lvs_passed and report.is_complete_device
   ```
   - **DRC Rules:** Min width, min spacing (inter-net & turn-to-turn), cell bounds, and via enclosure.
   - **LVS Rules (Polygon-Extracted):** Physical connected components extracted from `gdstk` polygons + via cuts must match the declared port schematic with zero opens, zero physical shorts, zero floating islands, and valid port-to-metal contact.
2. **Cross-Stackup & Export Check (`gerber.py`, `rules.py`):**
   - Verify across all 4 stackups (`GENERIC_2L_10U_1U`, `IHP_SG13G2_THICK`, `PCB_FR4_2L`, `PCB_ROGERS_RO4350B`).
   - Export `.gds` (`write_gds`), PCB Gerber `.zip` (`write_gerber`), and KLayout `.drc` rule decks (`rules.py`), and visually inspect `pcell.plot(stackup)` (on both IC and PCB stackups) to confirm zero protruding rectangular via pads, corner notches, or self-overlapping trace segments.

### 4. 3D Full-Wave EM (`openEMS`), Equivalent-Circuit Fitting & `ngspice` Parity
Use the `openems` Python environment (`/home/yongfu/micromamba/envs/openems/bin/python`) when running 3D FDTD simulations:
1. **3D FDTD Characterization (`inductor_pcell/em_openems.py`, `run_openems.py`):**
   - **1-port / Tapped:** `run_openems_1port(spec, stackup)` + `fit_pi_model_to_openems(em, init)` (2-RL skin-effect $\pi$-model or 2-section distributed ladder for PCB).
   - **2-port Transformers:** `run_openems_2port(spec, stackup)` + `fit_transformer_model_to_openems(em, init)` (coupled-$2\pi$ model with 6-section coupled ABCD distributed fallback for in-band SRF PCB transformers, targeting $<3\%$ `S11` RMSE).
   - **2-conductor Through-Lines:** `run_openems_2port` automatically detects shared-net through-lines and extracts ABCD parameters (`extract_abcd_from_sparams`, $B = Z_{\text{series}}$, $Z_c = \sqrt{B/C}$, vertical `p_dir="z"` broadside ports).
2. **Analytical PEEC & `ngspice` Cross-Verification (`physics.py`, `spice.py`):**
   - Extract analytical initial guesses (`extract_pi_model`, `extract_transformer_model`), emit parametric `.subckt` netlists (`generate_spice_subckt`, `write_spice_subckt`) for `1-port`, `tapped`, `2-port`, and `n-port`, and verify AC parity against `ngspice` (`~/.local/bin/ngspice`).
3. **Physical Sanity Gate (Reject Unphysical Fits):**
   - Before caching or exporting, check `fit_pi_model_to_openems` / `fit_transformer_model_to_openems` for: `z_rel_rmse_pct < 5%` (`s11_rmse_pct < 3%`), `Q_max < 1000` (flag FDTD zero-crossing noise), and physically plausible `c_ox_ff` / `f_srf_ghz` (e.g., for $1\,\text{mm} \times 1\,\text{mm}$ IC coils, reject fits where `c_ox_ff > 5000 fF` or `f_srf_ghz < 0.5 GHz`).
4. **Sizing Regression (`sizing_regression.py`):**
   - When adding new Pareto-frontier families, run `run_sizing_sweep` and `fit_scaling_laws` to update closed-form geometric surrogates and quantify unseen holdout MAPE.

### 5. Catalog, Website Update, Tests & Git Commit
- **Website Data & UI (`websites/`):**
  - Register new devices/motifs in `inductor_pcell/web_export.py` and run `python3 -m inductor_pcell.web_export` to regenerate `websites/data/catalog.json`, `.gds`, Gerber `.zip`, and `.sp` assets.
  - Update `websites/index.html`, `websites/app.js`, or `websites/styles.css` whenever new metrics, chart types, or tabs are introduced.
- **Regression Tests:**
  - Add focused regression tests in `tests/` (DRC/LVS, EM fit accuracy, `ngspice` parity, website catalog checks) and run `pytest -q` to ensure everything passes.
- **Git Commit & Deployment:**
  - Review `git status` and `git diff`, stage updated source, `outputs/` caches, `websites/` assets, and tests, and create a descriptive `git commit` (and `git push` to `main` when ready to deploy to GitHub Pages).
