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

---

## Publication & Experimental Validation Plan (IEEE T-MTT Priority / TCAD-Compatible)

### Core Framing: Agentic Inductor Structure Discovery & Design Space Exploration
- **Positioning:** Frame the work as an **agentic AI-driven design-space exploration and structure-discovery framework** for planar passive components (inductors, transformers, baluns, and coupled-line structures), extending our prior `icas2026-fractal-capacitor` (`momcap`) work from electrostatic MOM capacitance to **3D magnetic coupling, multi-port ABCD/coupled-$2\pi$ modeling, and experimental RF validation**.
- **Target Venues:**
  - **Primary Target:** **IEEE Transactions on Microwave Theory and Techniques (T-MTT)** — framed around agentic topology discovery + coupled-$2\pi$/ABCD extraction + fabricated VNA experimental validation.
  - **Alternative / Companion Framing:** **IEEE Transactions on Computer-Aided Design of Integrated Circuits and Systems (TCAD)** — emphasizing DRC/LVS-clean modular tile abutment, surrogate-assisted design space exploration, and spec-driven synthesis (`agent_synth.py`).
- **Four Paper Pillars:**
  1. **Agentic Structure Discovery & Composable Abutment Grammar:** Autonomous ideation, formulation, and composition of non-pixelated 1–2 layer motifs (`AbutmentComposer`, Manhattan/$45^\circ$ `TracePath`, full-width `max_via_array`, `.agents/skills/inductor/SKILL.md`), guaranteed DRC/LVS-clean by construction across IC (`GENERIC_2L_10U_1U`, `IHP_SG13G2_THICK`) and PCB (`PCB_FR4_2L`, `PCB_ROGERS_RO4350B`) stackups.
  2. **Discovered Topological Library:** Systematic design-space coverage across 72+ catalog structures, highlighting agent-discovered/composed topologies (`Abutted_4x4_FractalCoil`, `Figure8DifferentialInductor`, `AsymmetricTransformer`, `PlanarMarchandBalun`, `Abutted_2x2_BroadsideTransformer`, `Abutted_3x1_CoupledLine`).
  3. **Surrogate-Assisted Sizing & Coupled-$2\pi$/ABCD Extraction:** Physics-informed scaling regression (`sizing_regression.py` with `<10%` holdout MAPE), 6-section coupled ABCD & $2\pi$ fitting (`fit_transformer_model_to_openems`), `ngspice` `.subckt` parity, and closed-loop spec-driven synthesis (`agent_synth.py`).
  4. **Experimental Fabrication & Cross-Solver Validation (Mandatory for T-MTT):** VNA $S$-parameter measurements on fabricated PCB coupons co-plotted against `openEMS` 3D FDTD, an independent commercial EM solver (e.g., HFSS/ADS), and `ngspice` equivalent circuits.

### Manuscript Outline (IEEE T-MTT Two-Column Format, ~10–12 Pages)
- **Working Title:** *Agentic Structure Discovery and Design-Space Exploration of Modular Planar Inductors, Transformers, and Baluns*
- **Section I — Introduction:**
  - Motivation: Limitations of rigid monolithic spiral PCells vs. pixelated inverse-design layouts (DRC/via-density failures) and manual full-wave EM tuning.
  - Contrast with `icas2026-fractal-capacitor` (`momcap`): Extending from electrostatic MOM capacitance to 3D magnetic coupling, multi-port ABCD/coupled-$2\pi$ extraction, and experimental RF validation.
  - Summary of contributions: Agentic abutment grammar, 72+ topology design-space exploration, closed-form scaling + coupled-$2\pi$/ABCD modeling, and fabricated Rogers RO4350B VNA validation.
- **Section II — Unit-Cell Composition & Agentic Structure Discovery Architecture:**
  - **Unit-Cell-Based Complex Design Construction:** Rather than hand-coding monolithic layouts or relying on DRC-fragile pixelated grids, complex inductors, transformers, and couplers are constructed from a compact library of **composable unit cells (motif tiles)** (e.g., `QuarterSpiralTile`, `QuarterBroadsideTile`, `InterleavedQuarterTile`, `SymmetricHalfTurnTile`, `FractalMeanderTile`, `FractalTurnTile`, `CrossoverBridgeTile`, `TapJunctionTile`, `SlowWaveStubTile`).
  - **Abutment Grammar & Vector PCell Engine:** `AbutmentComposer` enforces discrete boundary-slot alignment, `stub` port termination, continuous Manhattan/$45^\circ$ octagonal `TracePath` routing, and full-width `max_via_array` stitching—allowing $M \times N$ array composition (`2x1`, `2x2`, `3x1`, `4x4`) that is **DRC/LVS-clean by construction** (`gdstk` + `networkx`) across IC & PCB stackups.
  - **Agentic Discovery Loop:** Ideation-formulation-verification workflow (`.agents/skills/inductor/SKILL.md`, `agent_synth.py`) that composes unit cells and standalone primitives to explore novel topologies and meet target electrical specs.
- **Section III — Unit-Cell-Composed & Standalone Topological Library:**
  - Structural taxonomy showing how reusable unit cells scale into complex 1P, 2P, and multi-port ($N$P) passives: `SingleLayerSpiral`, `Abutted_2x2_Spiral`, `Abutted_4x4_FractalCoil` (Peano/Hilbert self-similar tiling), `Figure8DifferentialInductor` (EMI cancellation), `AsymmetricTransformer` ($1:N$), `Abutted_2x2_BroadsideTransformer`, `PlanarMarchandBalun`, and `Abutted_3x1_CoupledLine`.
- **Section IV — Design-Space Exploration, Closed-Form Scaling & Equivalent-Circuit Modeling:**
  - **Multi-Objective Pareto Analysis** (exported directly from `websites/` Pareto & Scaling tab via `⇩ SVG` and `Copy LaTeX Table`): $L_{\text{est}}$ vs. $R_{\text{DC}}$, $Q_{\text{peak}}$ vs. $L_{\text{est}}$, $f_{\text{SRF}}$ vs. $L_{\text{est}}$, and $Q_{\text{peak}}$ vs. Inductance Density ($\text{nH/mm}^2$), comparing Grid-Abutted vs. Non-Grid discovery modes.
  - **Physics-Informed Scaling Surrogates:** Regressed $L_s, R_{\text{DC}}, R_{\text{skin}}, C_{\text{eff}}, f_{\text{SRF}}$ models vs. `openEMS` 3D FDTD train/unseen holdout (`5.74%`/`9.07%`/`9.95%` MAPE).
  - **Coupled-$2\pi$ / 6-Section ABCD Extraction & `ngspice` Parity:** `fit_transformer_model_to_openems` (`0.02%–0.22%` $S_{11}$ RMSE) and `extract_abcd_from_sparams` with automated `.subckt` netlist verification.
- **Section V — Fabrication, De-Embedding & Experimental Validation:**
  - `PCB_ROGERS_RO4350B` test coupon photographs, VNA measurement setup, and TRL / 2x-Thru de-embedding procedure.
  - Co-plotted **Measured vs. `openEMS` 3D FDTD vs. HFSS/ADS vs. `ngspice`** ($S_{11}$, $S_{21}$, $L_{\text{eff}}(f)$, $Q(f)$, coupling $k(f)$, balun amplitude/phase imbalance).
  - State-of-the-Art (SOTA) comparison table (topology flexibility, DRC/LVS automation, modeling error, synthesis runtime, measured $Q$/$f_{\text{SRF}}$, open-source artifact).
- **Section VI — Conclusion.**

### Phase 6: PCB Fabrication, VNA Measurement & T-MTT Readiness
- **Fabrication Vehicle:** `PCB_ROGERS_RO4350B` (primary low-loss RF substrate up to 20–40 GHz) and optionally `PCB_FR4_2L` via `inductor_pcell` Gerber export; optionally pair with `IHP_SG13G2_THICK` if an IC MPW shuttle is available.
- **Representative DUT Selection (5–6 Prototypes + De-Embedding):**
  1. `SingleLayerSpiral` — baseline $L_s$, $Q(f)$, and $f_{\text{SRF}}$ reference.
  2. `Abutted_4x4_FractalCoil` — recursive Peano/Hilbert tile abutment and inductance density.
  3. `Figure8DifferentialInductor` — differential 2-port/center-tapped EMI-cancelling topology.
  4. `Abutted_2x2_BroadsideTransformer` (or `AsymmetricTransformer`) — coupled-$2\pi$ / 6-section ABCD and $k$/$S_{21}$ validation.
  5. `PlanarMarchandBalun` (or `Abutted_3x1_CoupledLine`) — broadband amplitude/phase balance and transmission-line extraction.
  6. **Calibration / De-Embedding Structures:** On-board **TRL (Thru–Reflect–Line)** or **2x-Thru / Open–Short** coupons matching the exact SMA/end-launch or GSG pad transitions.
- **Pre-Tapeout & Measurement Checklist:**
  - Complete Phase 2 (`agent_synth.py`) so fabricated DUTs are generated via the automated spec-driven agentic pipeline.
  - Verify copper conductivity, thickness, surface roughness, and dielectric $\tan\delta$ settings in `em_openems.py` for Rogers RO4350B / FR-4.
  - Run 2–3 cross-solver checks (e.g., HFSS or CST/Momentum vs. `openEMS` FDTD) on the exact fabricated geometries.
  - Measure 1-port/2-port/4-port $S$-parameters on VNA, apply TRL/2x-Thru de-embedding, and co-plot **Measured vs. `openEMS` vs. HFSS vs. `ngspice`** ($S_{11}$, $S_{21}$, $L_{\text{eff}}(f)$, $Q(f)$, $k(f)$, phase/amplitude imbalance).
  - Compile State-of-the-Art (SOTA) comparison table and archive reproducible release tag on GitHub.

### Target Execution Timeline
- **Weeks 1–2:** Complete `agent_synth.py` (Phase 2) and run cross-solver EM verification on candidate PCB geometries.
- **Weeks 3–4:** Generate Gerber layout for `PCB_ROGERS_RO4350B` test board (5–6 DUTs + TRL/2x-Thru de-embedding) and submit for fabrication.
- **Weeks 5–6:** Conduct VNA measurements, de-embed launches, and correlate `openEMS` + `ngspice` models with hardware data.
- **Weeks 7–8:** Draft T-MTT manuscript framed around **Agentic Inductor Structure Discovery & Design Space Exploration**, generate publication figures, and finalize GitHub artifact release.
