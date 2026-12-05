# Roadmap & Next-Phase Plan (`fractal-inductor`)

## Current Baseline (Completed)
- **Parametric Vector PCell Engine (`inductor_pcell/`):** Continuous Manhattan and $45^\circ$ octagonal vector paths (`TracePath`), full-width edge-aligned via arrays (`max_via_array`), and modular tile abutment (`AbutmentComposer` with discrete boundary slots and `stub` port support).
- **Verification & Export:** Polygon-level `gdstk` DRC, polygon-extracted `networkx` LVS, KLayout `.drc` rule-deck generation, GDSII export, and Gerber export (`PCB`).
- **Multi-Stackup Presets:** `GENERIC_2L_10U_1U` ($100\,\mu\text{m}$), `IHP_SG13G2_THICK` (`TopMetal1`/`TopMetal2`/`TopVia2`), `PCB_FR4_2L` ($6\,\text{mm}$), and `PCB_ROGERS_RO4350B` ($4\,\text{mm}$).
- **3D Full-Wave EM & Website:** `openEMS` FDTD 1-port & 2-port simulation + $\pi$-model fitting cached across all 4 stackups (36 runs), deployed to GitHub Pages (`websites/`).
- **Agentic Skill:** Workspace skill at `.agents/skills/inductor/SKILL.md`.

---

## Planned Next Phases

### Phase 2: Spec-Driven Agentic Synthesizer (`inductor_pcell/agent_synth.py`)
Build an automated synthesis pipeline that generates verified inductors/transformers from user requirements:
- **Inputs:** Target stackup (`GENERIC_2L_10U_1U`, `IHP_SG13G2_THICK`, `PCB_FR4_2L`, `PCB_ROGERS_RO4350B`), port count (`1-port`, `2-port`, `N-port`), target inductance $L$ (and coupling $k$ for transformers), operating frequency $f_{\text{op}}$, max footprint, and optimization goal (e.g., maximize $Q(f_{\text{op}})$, maximize $f_{\text{SRF}}$, or minimize area/$R_{\text{DC}}$).
- **Pipeline:**
  1. Select candidate standalone PCells or compose $M \times N$ abutted motif grids.
  2. Optimize geometric parameters `(turns, width_um, space_um, cell_size_um, tile_grid)` using fast analytical/regressed surrogates.
  3. Gate candidates with `drc` + `lvs` clean checks.
  4. Verify top candidates in `openEMS` 3D FDTD and export final `.gds`/Gerber, fitted SPICE `.subckt`, and verification report.

### Phase 3: Sizing Regression & Closed-Form Scaling Laws
Derive accurate, closed-form surrogate equations fitted against `openEMS` across the Pareto frontier:
- Sweep `(turns, width_um, space_um, cell_size_um)` on Pareto-optimal standalone and abutted topologies in `openEMS`.
- Regress closed-form geometric models for $L_s(w, s, N, D_{\text{out}})$, $R_{\text{DC}}(w, L_{\text{wire}})$, skin-effect $R_{\text{skin}}(w, t, f)$, parasitic capacitances $C_p(s, N)$ / $C_{\text{ox}}(A, z)$, and $f_{\text{SRF}}$.
- Quantify model-vs-`openEMS` prediction error across unseen sizes and publish scaling curves to the website's **Pareto & Scaling** tab.

### Phase 4: True 2-Port Coupled-$\pi$ Model, SPICE Cross-Check & Transmission-Line EM
- **Coupled-$2\pi$ Transformer Model:** Upgrade `fit_pi_model_to_openems` to explicitly fit 2-port mutual coupling $M = k\sqrt{L_1 L_2}$, winding resistances $(R_1, R_2)$, and inter-winding capacitance $C_{12}$ across `S11`/`S21`/`Z11`/`Z21`, reducing transformer fit error to $<3\%$.
- **`ngspice` Cross-Verification:** Emit fitted `.subckt` netlists and verify broadband $S$-parameters in `ngspice` against `openEMS`.
- **ABCD / Transmission-Line Extraction:** Add ABCD-matrix ($B = Z_{\text{series}}$) extraction in `em_openems.py` so 2-conductor through-line topologies (`Abutted_3x1_CoupledLine`, `Abutted_2x1_TwistedCoupler`) also have `openEMS` characterization.

### Phase 5: New Topological Structures (`/inductor` Ideation)
Expand `inductor_pcell/catalog/` with new DRC/LVS-clean, parametric & abuttable families:
- **Figure-8 (Twisted-Loop) Differential Inductors:** Far-field magnetic EMI cancellation for VCOs and high-isolation RF blocks.
- **Asymmetric Turns-Ratio Transformers ($1:2$, $1:3$):** Stacked and interleaved impedance-matching transformers.
- **Planar Baluns (Marchand / Guanella):** 3-port / 4-terminal single-ended-to-differential structures.
- **Recursive / Self-Similar Fractal Coils ($4\times 4$ Abutted):** Multi-level abuttable motif tilings exploring inductance density vs. $Q$ scaling.
