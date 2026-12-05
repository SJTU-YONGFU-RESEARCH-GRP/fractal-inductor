# Roadmap & Next-Phase Plan (`fractal-inductor`)

## Current Baseline (Completed)
- **Parametric Vector PCell Engine (`inductor_pcell/`):** Continuous Manhattan and $45^\circ$ octagonal vector paths (`TracePath`), full-width edge-aligned via arrays (`max_via_array`), and modular tile abutment (`AbutmentComposer` with discrete boundary slots and `stub` port support).
- **Verification & Export:** Polygon-level `gdstk` DRC, polygon-extracted `networkx` LVS, KLayout `.drc` rule-deck generation, GDSII export, and Gerber export (`PCB`).
- **Multi-Stackup Presets:** `GENERIC_2L_10U_1U` ($100\,\mu\text{m}$), `IHP_SG13G2_THICK` (`TopMetal1`/`TopMetal2`/`TopVia2`), `PCB_FR4_2L` ($6\,\text{mm}$), and `PCB_ROGERS_RO4350B` ($4\,\text{mm}$).
- **3D Full-Wave EM & Website:** `openEMS` FDTD 1-port, 2-port & ABCD through-line simulation + $\pi$-model/transformer fitting cached across all 4 stackups (50 runs in `outputs/openems_cache.json`), deployed to GitHub Pages (`websites/`).
- **Agentic Skill:** Workspace skill at `.agents/skills/inductor/SKILL.md`.
- **Phase 3 (Completed) — Sizing Regression & Closed-Form Scaling Laws (`inductor_pcell/sizing_regression.py`):**
  - Executed 18-point `openEMS` FDTD sweep across `(turns, width_um, space_um, cell_size_um)` on `SingleLayerSpiral` and `Abutted_2x2_Spiral` (`GENERIC_2L_10U_1U` & `IHP_SG13G2_THICK`, cached in `outputs/sizing_sweep_cache.json`).
  - Regressed closed-form models for $L_s(w, s, N, D_{\text{out}})$, $R_{\text{DC}}(w, L_{\text{wire}})$, $R_{\text{skin}}(w, t, f)$, $C_{\text{eff}} = C_p + \frac{1}{2}C_{\text{ox}}$, and $f_{\text{SRF}}$ (`outputs/sizing_regression.json`), achieving unseen holdout MAPE of `5.74%` ($L_s$), `9.07%` ($R_{\text{DC}}$), and `9.95%` ($f_{\text{SRF}}$), and published scaling curves to the website's **Pareto & Scaling** tab.
- **Phase 4 (Completed) — Coupled-$2\pi$ Transformer Model, `ngspice` Cross-Check & ABCD Transmission-Line EM (`inductor_pcell/em_openems.py`, `inductor_pcell/spice.py`):**
  - **Coupled-$2\pi$ Transformer Model:** `fit_transformer_model_to_openems` with 6-section coupled ABCD distributed fallback achieves `0.02%–0.22%` `S11` RMSE on 11/12 transformer runs and `3.08%` (`0.30 dB` `S21` RMSE) on `Abutted_2x2_BroadsideTransformer__PCB_FR4_2L`.
  - **`ngspice` Cross-Verification:** Parametric `.subckt` netlists exported for all 72 catalog items (`websites/assets/spice/`), with live `ngspice` 1-port and 2-port AC parity verified in `tests/test_equivalent_models.py`.
  - **ABCD / Transmission-Line Extraction:** Added `extract_abcd_from_sparams` ($B = Z_{\text{series}}$, $Z_c = \sqrt{B/C}$) and vertical broadside port support (`p_dir="z"`) in `em_openems.py`, characterizing `Abutted_3x1_CoupledLine` and `Abutted_2x1_TwistedCoupler` in `openEMS` across all 4 stackups.

- **Phase 5 (Completed) — New Topological Structures (`inductor_pcell/catalog/`):**
  - **Figure-8 Differential Inductor (`Figure8DifferentialInductor`):** Counter-wound 2-lobe topology with central 2-layer crossover and optional center tap for far-field EMI cancellation.
  - **Asymmetric Turns-Ratio Transformer (`AsymmetricTransformer`):** $1:N$ planar impedance-matching transformer ($1:2$, $1:3$) with multi-turn inner secondary.
  - **Planar Balun (`PlanarMarchandBalun`):** 2-layer broadside-coupled Marchand/Guanella balun with balanced North ports and center-ground tap.
  - **Recursive Fractal Coil (`FractalMeanderTile`, `FractalTurnTile`, `Abutted_4x4_FractalCoil`):** $4\times 4$ self-similar Peano/Hilbert meander tiling, DRC/LVS-clean across all 4 stackups.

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
- **Web-Interactive UI (`websites/`):**
  - **Tier 1 (Static GitHub Pages):** Add a **Synthesizer** tab using exported `scaling_regression` coefficients and `stackups` in `websites/data/catalog.json` for instant client-side surrogate optimization, live SVG layout & $Q(f)/S_{11}$ preview, `.sp` download, and copyable `agent_synth` CLI commands.
  - **Tier 2 (Optional FastAPI Backend, `inductor_pcell/api.py`):** Progressive enhancement when a local or hosted Python backend is reachable, unlocking live `gdstk` DRC/LVS, synthesized `.gds`/Gerber downloads, and `openEMS` 3D FDTD verification.
  - *Deferred / Future Exploration:* Browser-native JS/WebGPU EM simulation tool (PEEC or FDTD in-browser) — parked for now.
