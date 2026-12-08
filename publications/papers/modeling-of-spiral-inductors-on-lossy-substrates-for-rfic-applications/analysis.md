# Modeling of Spiral Inductors on Lossy Substrates for RFIC Applications

## Bibliographic information

| Field | Value |
|-------|-------|
| Authors | R. D. Lutz, Y. Hahm, A. Weisshaar, V. K. Tripathi; A. Grzegorek, W. McFarland; J. Meyer |
| Affiliations | Oregon State University (Electrical and Computer Engineering Department, Corvallis, OR 97331); HP Labs (Palo Alto, CA 94304); HP EEsof (Santa Rosa, CA 95403) |
| Venue | 1998 IEEE Radio Frequency Integrated Circuits (RFIC) Symposium |
| Venue type | conference |
| Year | 1998 |
| Volume / issue / pages | Digest of Papers (Cat. No. 98CH36182), pp. 313–316 |
| Paper DOI | [10.1109/RFIC.1998.682341](https://doi.org/10.1109/RFIC.1998.682341) |
| arXiv | Not applicable |
| URL | https://ieeexplore.ieee.org/document/682341/ |
| Keywords | Not listed in paper |
| Open access | No (IEEE Xplore) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- **Problem:** Existing lumped equivalent-circuit models for Si-$\text{SiO}_2$ spiral inductors account only for transverse shunt substrate currents ($G_s, C_s$), which fail when substrate conductivity and frequency ($\sigma\omega$) are high enough to trigger the skin-effect mode in CMOS bulk silicon.
- **Method:** The authors combine quasi-static Spectral Domain Analysis (SDA) for oxide/coupling capacitances and shunt substrate admittances with a modified Partial Element Equivalent Circuit (PEEC) formulation incorporating Wheeler's incremental inductance rule to model frequency-dependent series $L(f)$, $M(f)$, and $R(f)$, and further reduce the full distributed leg-by-leg network into an $n$-turn lumped ladder network.
- **Main result:** On a 10 nH CMOS spiral over a $\sigma_{\text{Si}} = 10^4\text{ S/m}$ substrate, omitting substrate skin-effect overpredicts the inductance peak (~35.5 nH vs. ~16 nH measured) and peak $|Q|$ (~3.05 vs. ~2.35 measured), whereas both the distributed skin-effect model and the $n$-section ladder network closely track measured $L(f)$ and $|Q|(f)$ from dc to near self-resonance (~3.3 GHz).
- **Why it matters:** Capturing longitudinal substrate eddy/return currents in the skin-effect regime is essential for accurate inductance, $Q$-factor, and self-resonance prediction of monolithic inductors in standard heavily doped CMOS processes.

## Problem statement

Planar microstrip spiral inductors fabricated on standard silicon CMOS and bipolar substrates suffer severe performance degradation from both high-resistivity metallization and semiconducting substrate losses. While existing equivalent-circuit models work adequately for low-loss or lightly doped silicon substrates ($\sigma_{\text{Si}} \le 10\text{ S/m}$) at low gigahertz frequencies by adding transverse shunt conductances $G_s$ and capacitances $C_s$, they neglect longitudinal substrate currents that become dominant at higher conductivity-frequency products ($\sigma\omega$). As the substrate skin depth $\delta$ shrinks to the order of or less than the silicon substrate thickness, neglecting these longitudinal currents causes significant errors in both predicted inductance and quality factor $Q$.

## Motivation

RFICs implemented in standard CMOS processes increasingly integrate passive spiral inductors on moderately to heavily conductive silicon substrates (e.g., $\sigma_{\text{Si}} = 10^4\text{ S/m}$) rather than expensive high-resistivity or GaAs substrates. Because substrate return currents directly reduce effective inductance per unit length and add frequency-dependent series losses near the first self-resonant frequency, RFIC designers need an accurate, physically grounded, and computationally compact equivalent-circuit methodology applicable to both single-level spirals (SLS) and multi-layer/modified spiral structures.

## Prior art

- **Technology-level loss mitigation:** Prior hardware efforts to improve spiral $Q$ include paralleling multiple metallization layers (Burghartz et al. [1]), employing high-resistivity silicon substrates in MCMs (Lin et al. [2]), and etching air-suspended inductors on silicon (Chang, Abidi, and Gaitan [3]).
- **Microstrip propagation on $\text{Si-SiO}_2$:** Hasegawa et al. [4] and Gilb and Balanis [5] established the three fundamental propagation modes on $\text{Si-SiO}_2$ microstrip lines—slow-wave, skin-effect, and quasi-TEM—depending on frequency and substrate parameters.
- **Lumped/PEEC spiral modeling:** Pettenpaul et al. [6] developed lumped CAD models on low-loss GaAs; Greenhouse [7] and Ruehli [8] formulated closed-form partial inductances and the Partial Element Equivalent Circuit (PEEC) method; Burghartz et al. [1] and Long and Copeland [9] modeled Si-$\text{SiO}_2$ spirals with transverse shunt conductances for $\sigma_{\text{Si}} \approx 10\text{ S/m}$.
- **Skin-effect and spectral-domain tools:** Wheeler's incremental inductance rule [10] provides a classical method for skin-effect series impedance, while Kollipara and Tripathi [11] developed quasi-static Spectral Domain Analysis (SDA) for coupled multiconductor microstrip lines.

## Category of work

Primary: `circuit-theory`  
Secondary: ``  
Note: Electromagnetic and equivalent-circuit modeling of planar spiral inductors on lossy $\text{Si-SiO}_2$ substrates (quasi-static SDA + modified PEEC with Wheeler's incremental inductance rule + $n$-turn ladder model-order reduction).

## Method / approach

The modeling flow treats the planar spiral as a collection of coupled $\text{Si-SiO}_2$ microstrip segments operating in the **skin-effect mode** near the first resonance:

1. **Skin-effect regime criterion:** When the semiconducting substrate skin depth

$$\delta = \frac{1}{\sqrt{\pi \mu \sigma f}}$$

becomes comparable to or smaller than the silicon substrate height, the silicon behaves as a lossy conductor wall, concentrating longitudinal return currents near the $\text{Si}/\text{SiO}_2$ interface and reducing inductance per unit length.

2. **Coupled-line microstrip unit cell (Fig. 2):** Each pair of coupled microstrip lines over oxide ($\varepsilon_1$) and bulk silicon ($\varepsilon_2, \sigma_2$) is modeled with:
   - **Transverse capacitive/loss elements** ($C_{\text{ox}}$, inter-line $C_m$, and substrate $G_s \parallel C_s$ to ground), extracted via **quasi-static Spectral Domain Analysis (SDA)** [11] using complex dielectric constants.
   - **Longitudinal frequency-dependent inductive/resistive elements** ($L(f)$, mutual $M(f)$, and $R(f)$), computed via a **modified PEEC** methodology [8] combined with **Wheeler's incremental inductance rule** [10]. The series resistance $R(f)$ accounts for finite skin depth in both the metal trace and the lossy semiconducting substrate, while $L(f)$ and $M(f)$ capture the frequency-dependent reduction in inductance due to substrate skin-effect currents.

3. **Full distributed spiral model:** The complete single-level spiral is subdivided into straight legs (segments), and the coupled-line equivalent circuit is assembled across all segments including all capacitive and inductive mutual coupling terms.

4. **Model-order reduction to an $n$-turn ladder network (Fig. 3):** To avoid excessive circuit complexity for finely discretized layouts, the distributed leg-by-leg network is reduced to an $n$-section lumped ladder network, where $n$ equals the number of spiral turns. Each ladder section contains frequency-dependent series elements $R'(f), L'(f)$ bridged by turn-to-turn capacitance $C_m'$, with shunt oxide-substrate branches $C_{\text{ox}}'$ in series with $G_s' \parallel C_s'$ to ground. Order $n$ is shown to be sufficient to match the distributed model from dc up to the first resonance.

## Experimental setup

- **Test structure 1 (low-conductivity reference, Fig. 4):** A 5 nH planar spiral from Long and Copeland [9] on a lightly doped silicon substrate with $\sigma_{\text{Si}} = 10\text{ S/m}$, evaluated from dc to 4.5 GHz. Simulated with a model *without* substrate skin-effect mode against measured data from [9].
- **Test structure 2 (lossy CMOS spiral, Fig. 5):** A 10 nH single-level spiral fabricated in CMOS technology on a moderately conductive bulk silicon substrate with $\sigma_{\text{Si}} = 10^4\text{ S/m}$, evaluated from dc to 3.5 GHz.
- **Models compared (Test structure 2):**
  1. Proposed distributed leg-by-leg model with substrate skin-effect (`-.`).
  2. Proposed reduced $n$-turn ladder network with substrate skin-effect (`..`).
  3. Baseline model without substrate skin-effect (transverse shunt conductances only, `- -`).
  4. Measured silicon data (`-`).
- **Metrics:** Frequency-dependent effective inductance $L(f)$ in nH and quality factor magnitude $|Q|(f)$ from dc past the first self-resonant frequency. (Detailed geometric dimensions—trace width, spacing, turn count, oxide/substrate thicknesses—and specific circuit simulator names are not disclosed in the paper.)

## Results summary

- **Low-conductivity regime ($\sigma_{\text{Si}} = 10\text{ S/m}$, 5 nH spiral, Fig. 4):** Without modeling the substrate skin-effect mode, simulated inductance tracks measurements within roughly 0.1–0.2 nH across 0–4 GHz (rising from ~5.4 nH near dc to ~7.0 nH at 4 GHz), and $|Q|$ closely matches up to ~2 GHz (peak ~5.35 simulated vs. ~5.6 measured), with modest divergence only above 2.5 GHz (at 4 GHz, simulated $|Q| \approx 3.0$ vs. measured $\approx 4.15$). This confirms that transverse-shunt-only models are adequate when $\sigma\omega$ is small.
- **High-conductivity CMOS regime ($\sigma_{\text{Si}} = 10^4\text{ S/m}$, 10 nH spiral, Fig. 5):**
  - The baseline model *without* substrate skin-effect severely overestimates both the inductance resonance peak (~35.5 nH at ~2.7 GHz vs. ~16 nH measured at ~2.6 GHz) and the peak quality factor ($|Q|_{\max} \approx 3.05$ at ~1.65 GHz vs. ~2.35 measured at ~1.35 GHz), and predicts too low a self-resonant frequency (~2.9 GHz vs. ~3.3 GHz measured).
  - The proposed **distributed model** captures the damped resonance peak (~17.5 nH around 2.8 GHz), self-resonance (~3.3 GHz), and reduced quality factor ($|Q|_{\max} \approx 2.15$ around 1.6 GHz).
  - The **reduced $n$-turn ladder network** produces a response virtually identical to the distributed model from dc to near the first resonance ($L_{\max} \approx 15\text{ nH}$ at ~2.6 GHz, $|Q|_{\max} \approx 1.9$ at ~1.5 GHz, resonance near 3.05 GHz), demonstrating that an $n$-section ladder captures the essential physics with far fewer nodes.

## Contributions

- Formulation of a coupled-microstrip equivalent-circuit model for planar spiral inductors on lossy $\text{Si-SiO}_2$ substrates that explicitly incorporates the propagating **skin-effect mode** via frequency-dependent $L(f)$, $M(f)$, and $R(f)$ (using modified PEEC + Wheeler's incremental inductance rule) combined with quasi-static SDA capacitances and substrate conductances.
- Synthesis of a reduced-order **$n$-turn ladder network** (where $n$ is the number of turns) from the full distributed leg-by-leg model, preserving accuracy from dc to near the first self-resonance.
- Experimental validation against measured inductance and $|Q|$ on a 10 nH CMOS spiral with $\sigma_{\text{Si}} = 10^4\text{ S/m}$, contrasting directly with a low-conductivity 5 nH spiral ($\sigma_{\text{Si}} = 10\text{ S/m}$) to delineate when the skin-effect mode becomes mandatory.

## Innovations

- **Analysis:** Bridging two established modeling regimes—quasi-static SDA for complex multilayer dielectrics [11] and modified PEEC with Wheeler's incremental inductance rule [8], [10]—specifically to capture longitudinal silicon return currents in the skin-effect regime rather than treating silicon purely as a transverse RC shunt network [1], [9].
- **Analysis:** Demonstrating that an $n$-section lumped ladder topology (scaled only by turn count $n$ rather than segment discretization count) retains the frequency-dependent skin-effect behavior ($R'(f), L'(f)$) accurately up to the first resonance.

## Limitations and future work

- **Missing geometric and extraction details:** The paper does not report the exact physical dimensions (turn count $n$, metal width/spacing, metal thickness, oxide thickness, silicon thickness) of the 10 nH CMOS inductor, nor the closed-form or algorithmic mapping used to condense the full distributed leg matrix into the $n$-turn ladder parameters ($R'(f), L'(f), C_m', C_{\text{ox}}', G_s', C_s'$).
- **Frequency validity range:** The reduced $n$-turn ladder network is explicitly valid only from dc to near the first self-resonant frequency; higher-order resonances still require the full distributed model, and Fig. 5(b) shows a small residual gap (~8–15%) between both proposed models and the measured $|Q|$ peak (~2.15/1.9 simulated vs. ~2.35 measured).
- **Scope limited to single-level spirals (SLS):** Although the authors note the methodology is needed for multi-layer parallel spirals [1], high-resistivity substrates [2], and air-suspended spirals [3], all analysis and measurements here are restricted to single-level spirals over bulk silicon.
- **No explicit future work section:** The authors conclude by emphasizing the necessity of skin-effect modeling for CMOS spirals without outlining specific next steps.

## Research opportunity

<!-- Agent synthesis: gaps from prior art, gaps from this paper, concrete follow-on ideas for our lab -->

1. **Gap from prior art:** Prior Si-$\text{SiO}_2$ spiral models ([1], [9]) modeled silicon exclusively via transverse shunt elements ($G_s \parallel C_s$), breaking down whenever $\sigma_{\text{Si}}\omega$ enters the skin-effect mode (e.g., heavily doped CMOS epi/bulk substrates $\sim 10^4\text{ S/m}$ in the low-GHz band), while microstrip dispersion studies ([4], [5]) did not yield compact multi-turn spiral netlists.
2. **Gap from this paper:** The paper omits the explicit synthesis equations mapping modified-PEEC + SDA matrices to the $n$-turn ladder elements, leaves an ~8–19% peak-$|Q|$ discrepancy in Fig. 5(b), evaluates only one $\sigma_{\text{Si}} = 10^4\text{ S/m}$ 10 nH single-level spiral, and does not provide frequency-independent RL-ladder synthesis (e.g., Foster/Cauer $R$-$L$ subcircuits) needed for transient SPICE/ngspice time-domain simulation.
3. **Concrete opportunities:**
   - **Analysis (Causal SPICE-compatible RL ladder synthesis):** Replace the frequency-tabular $R'(f), L'(f)$ branches in Fig. 3 with a 2–3 rung causal $R$-$L$ Foster/Cauer subnetwork fitted to 3D FDTD (openEMS) or analytical Wheeler skin-effect impedance so that time-domain `ngspice` simulations match AC $S$-parameter parity on lossy IC substrates (such as IHP SG13G2).
   - **Analysis (Automated geometry-to-ladder parameter fitting across $\sigma_{\text{Si}}$ regimes):** Build an open-source calibration suite sweeping $\sigma_{\text{Si}}$ from $10\text{ S/m}$ to $10^4\text{ S/m}$ (bridging the Fig. 4 and Fig. 5 regimes) over multi-port, tapped, and differential spiral topologies to quantify exactly where the $2\pi$-equivalent model breaks down and when longitudinal skin-effect $R(f), L(f)$ terms become mandatory.
   - **Analysis (Patterned ground shield and multi-layer extension):** Extend the SDA + modified-PEEC skin-effect formulation to multi-metal stacked inductors and patterned polysilicon/metal ground shields, which alter the effective boundary depth $\delta$ vs. shield pitch and trade reduced substrate eddy loss against higher $C_{\text{ox}}$.

## Pros and cons

<!-- Agent assessment — not author claims. Distinct from Contributions and Limitations. -->

### Pros

- **Clear physical diagnosis:** Cleanly contrasts low-conductivity ($\sigma_{\text{Si}} = 10\text{ S/m}$, Fig. 4) vs. high-conductivity ($\sigma_{\text{Si}} = 10^4\text{ S/m}$, Fig. 5) behavior, proving visually and physically why omitting longitudinal substrate skin-effect causes catastrophic $L$ and $Q$ overestimation near resonance.
- **Practical model-order reduction:** Shows that an $n$-section ladder network (order equal to turn count $n$) reproduces the full distributed leg-by-leg response up to self-resonance, avoiding intractable node counts in circuit simulators.
- **Hybrid EM/circuit synergy:** Combines quasi-static SDA (for multilayer $\text{Si-SiO}_2$ capacitances and transverse conductances) with modified PEEC + Wheeler's incremental inductance rule rather than relying on purely empirical curve fitting.

### Cons

- **Analysis (Under-specified reproducibility):** Lacks the geometry table, layer stackup thicknesses, metal resistivity, and explicit equations for Wheeler-modified PEEC and the distributed-to-ladder reduction step, preventing direct numerical reproduction of Figs. 4 and 5 without external assumptions.
- **Analysis (Frequency-dependent elements hinder transient SPICE):** Expressing $L'(f)$ and $R'(f)$ directly as functions of frequency works in frequency-domain harmonic/AC simulation (e.g., HP EEsof Libra/ADS) but requires rational approximation or $R$-$L$ ladder synthesis for transient SPICE simulation.
- **Analysis (Visible $|Q|$ underprediction):** In Fig. 5(b), both the distributed model ($|Q|_{\max} \approx 2.15$) and especially the ladder model ($|Q|_{\max} \approx 1.9$) underpredict the measured peak quality factor ($\approx 2.35$) and show a slight ~0.25 GHz shift in the $|Q|$ peak frequency, suggesting room for improvement in series loss or coupling extraction.

## Benchmarks and tables

This paper contains **no numbered tables** (`table_caption_count: 0`). The two experimental/simulation validation cases presented in Section V and Figs. 4–5 are summarized below for cross-paper comparison:

| Case | Inductance (dc) | Substrate $\sigma_{\text{Si}}$ | Freq. range | Baseline (no skin-effect) vs. Measured | Proposed Distributed / Ladder vs. Measured | Source |
|------|-----------------|--------------------------------|-------------|----------------------------------------|--------------------------------------------|--------|
| Spiral 1 ([9]) | 5 nH | $10\text{ S/m}$ | 0–4.5 GHz | Tracks $L(f)$ (~5.4–7.0 nH) closely; $|Q|_{\max} \approx 5.35$ vs. ~5.6 meas. (diverges slightly >2.5 GHz) | Not separately plotted (no skin-effect model already adequate) | Fig. 4, p. 315 |
| Spiral 2 (CMOS) | 10 nH | $10^4\text{ S/m}$ | 0–3.5 GHz | Overpredicts $L_{\max} \approx 35.5\text{ nH}$ (vs. ~16 nH) & $|Q|_{\max} \approx 3.05$ (vs. ~2.35); $f_{\text{SR}} \approx 2.9\text{ GHz}$ | Dist.: $L_{\max} \approx 17.5\text{ nH}$, $|Q|_{\max} \approx 2.15$, $f_{\text{SR}} \approx 3.3\text{ GHz}$; Ladder: $L_{\max} \approx 15\text{ nH}$, $|Q|_{\max} \approx 1.9$, $f_{\text{SR}} \approx 3.05\text{ GHz}$ | Fig. 5, p. 316 |

## Figures

### Figure 1: Example of a Si-$\text{SiO}_2$-based spiral structure

![Figure 1](./figures/figure_01.png)

*Page 1 (p. 313). Interpretation: Top-down layout of a 3.5-turn rectangular planar spiral inductor with an underpass bridge and corresponding cross-sectional stackup showing metal traces separated from the bulk silicon substrate by a thin $\text{SiO}_2$ dielectric layer.*

### Figure 2: Equivalent circuit for Si-$\text{SiO}_2$ microstrip coupled lines in skin effect mode

![Figure 2](./figures/figure_02.png)

*Page 2 (p. 314). Interpretation: Physical cross-section of two coupled microstrip lines over $\text{SiO}_2$ ($\varepsilon_1$) and conductive silicon ($\varepsilon_2, \sigma_2$) above a ground reference, mapped to a coupled-line circuit containing frequency-dependent series $L(f), R(f), M(f)$, inter-line capacitance $C_m$, oxide capacitance $C_{\text{ox}}$, and parallel substrate branches $G_s \parallel C_s$.*

### Figure 3: Synthesis of a ladder network from the distributed model for turns of a spiral inductor

![Figure 3](./figures/figure_03.png)

*Page 3 (p. 315). Interpretation: Model-order reduction schematic transforming the full segment-level coupled distributed network into an $n$-section lumped ladder network (one section per turn) with per-turn series $R'(f), L'(f)$, bridging capacitance $C_m'$, and shunt $\text{SiO}_2$-Si branches ($C_{\text{ox}}', G_s', C_s'$).*

### Figure 4: Comparison of (a) inductance and (b) quality factor for simulations without Si substrate effects (-) versus measured data ($\diamond$) [9] for a 5 nH spiral with $\sigma_{\text{Si}} = 10\text{ S/m}$

![Figure 4](./figures/figure_04.png)

*Page 3 (p. 315). Interpretation: Validates that on a low-conductivity $10\text{ S/m}$ silicon substrate, neglecting the substrate skin-effect mode still produces close agreement with measured inductance (5.4–7.0 nH) and $|Q|$ up to ~2.5 GHz, with moderate $|Q|$ underprediction at 3–4 GHz.*

### Figure 5: Comparison of (a) inductance and (b) quality factor for simulations with (`-.` distributed, `..` ladder) and without (`- -`) Si substrate effects, versus measured data (`-`)

![Figure 5](./figures/figure_05.png)

*Page 4 (p. 316). Interpretation: Demonstrates for a 10 nH CMOS spiral ($\sigma_{\text{Si}} = 10^4\text{ S/m}$) that neglecting substrate skin-effect causes severe overprediction of resonant inductance (~35.5 nH) and peak $|Q|$ (~3.05), whereas both the proposed distributed and $n$-turn ladder models closely match measured inductance, $|Q|$, and self-resonance (~3.3 GHz).*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported |
| Data | Not reported |
| Supplement | Not reported |

## References

1. J. N. Burghartz, M. Soyuer, and K. A. Jenkins, "Microwave Inductors and Capacitors in Standard Multilevel Interconnect Silicon Technology," *IEEE Trans. Microwave Theory Tech.*, Vol. MTT-44, pp. 100-104, Jan. 1996 DOI: [10.1109/22.481391](https://doi.org/10.1109/22.481391) `[resolved]`
2. J. Lin et al., "Accurate Design of Inductors on Multi-Chip Module using High-Resistivity Silicon Substrate," *Proc. IEEE 1996 Mtg. EPEP*, pp. 187-189, Oct. 1996 DOI: [10.1109/epep.1996.564826](https://doi.org/10.1109/epep.1996.564826) `[resolved]`
3. J. Y.-C. Chang, A. Abidi, and M. Gaitan, "Large Suspended Inductors on Silicon and Their Use in a 2-μm CMOS RF Amplifier," *IEEE Electron Device Letters*, Vol. 14, No. 5, pp. 246-248, May 1993 DOI: [10.1109/55.215182](https://doi.org/10.1109/55.215182) `[resolved]`
4. H. Hasegawa et al., "Properties of Microstrip Line on Si-SiO2 System," *IEEE Trans. Microwave Theory Tech.*, Vol. MTT-19, pp. 869-881, Nov. 1971 DOI: [10.1109/tmtt.1971.1127658](https://doi.org/10.1109/tmtt.1971.1127658) `[resolved]`
5. J. P. K. Gilb and C. A. Balanis, "MIS Slow-Wave Structures Over a Wide Range of Parameters," *IEEE Trans. Microwave Theory Tech.*, Vol. MTT-40, No. 12, pp. 2148-2154, Dec. 1992 DOI: [10.1109/22.179875](https://doi.org/10.1109/22.179875) `[resolved]`
6. E. Pettenpaul et al., "CAD Models of Lumped Elements on GaAs up to 18 GHz," *IEEE Trans. Microwave Theory Tech.*, Vol. MTT-36, pp. 294-304, Feb. 1988 DOI: [10.1109/22.3518](https://doi.org/10.1109/22.3518) `[resolved]`
7. H. M. Greenhouse, "Design of Planar Rectangular Microelectronic Inductors," *IEEE Trans. Parts, Hybrids, and Packaging*, Vol. PHP-10, pp. 101-109, June 1974 DOI: [10.1109/tphp.1974.1134841](https://doi.org/10.1109/tphp.1974.1134841) `[resolved]`
8. A. E. Ruehli, "Equivalent Circuit Models for Three-Dimensional Multiconductor Systems," *IEEE Trans. Microwave Theory Tech.*, Vol. MTT-22, pp. 216-221, Mar. 1974 DOI: [10.1109/tmtt.1974.1128204](https://doi.org/10.1109/tmtt.1974.1128204) `[resolved]`
9. J. R. Long and M. A. Copeland, "The Modeling, Characterization, and Design of Monolithic Inductors for Silicon RF IC's," *IEEE J. Solid-State Circuits*, Vol. 32, No. 3, pp. 357-369, Mar. 1997 DOI: [10.1109/4.557634](https://doi.org/10.1109/4.557634) `[resolved]`
10. H. A. Wheeler, "Formulas for the skin effect," *Proc. IRE*, Vol. 30, pp. 412-424, Sept. 1942 DOI: [10.1109/jrproc.1942.232015](https://doi.org/10.1109/jrproc.1942.232015) `[resolved]`
11. R. T. Kollipara and V. K. Tripathi, "Spectral Domain Analysis of Multiconductor Structures with Rectangular and Trapezoidal Cross Sections," *Microwave and Optics Letters*, John Wiley, Jan. 1990 DOI: [10.1002/mop.4650030103](https://doi.org/10.1002/mop.4650030103) `[resolved]`
## Extraction notes

- Pass 0: scaffold; extract figures/tables; `audit_manifest.json` generated (note: PDF is a scanned 1998 IEEE Xplore document with an OCR text layer; `audit_manifest.json` captured 4 of 5 figures `[1, 2, 3, 5]` and flagged `figure_number_gaps: [4]`, with 0 tables).
- Pass 1: initial draft (UTF-8), manually verified against rendered page PNGs (`audit_pages/page01_render.png`–`page04_render.png`) to correct OCR artifacts (`17. K. Tripathi` -> `V. K. Tripathi`, `Si-SiOz` -> `Si-SiO2`, `asi = lo4 S/m` -> $\sigma_{\text{Si}} = 10^4\text{ S/m}$, `S = l/ds` -> $\delta = 1/\sqrt{\pi\mu\sigma f}$), and manually clipped missing Fig. 4 plus clean Fig. 1.

### Pass 2 audit log:

- Page 1: Verified title, all 7 authors and 3 affiliations (Oregon State University, HP Labs, HP EEsof), 1998 IEEE RFIC Symposium venue (p. 313, ISBN 0-7803-4439-1/98), Abstract, Section I (Introduction), Fig. 1 layout and cross-section caption, and start of Section II (General Modeling Techniques). Corrected OCR errors in author initial (`V. K. Tripathi`), $\sigma = 10^4\text{ S/m}$, and `RFIC`.
- Page 2: Verified continuation of Section II (lumped PEEC/closed-form models, $10\text{ S/m}$ limit, skin depth formula $\delta = 1/\sqrt{\pi\mu\sigma f}$), Section III (Microstrip in $\text{Si-SiO}_2$, three modes from [4], skin-effect mode, Wheeler's incremental inductance rule, quasi-static SDA for $C, G_s$, modified PEEC for $L(f), M(f), R(f)$), Fig. 2 caption and circuit labels ($L(f), R(f), M(f), C_{\text{ox}}, C_m, G_s, C_s$), and start of Section IV (Spiral Model for High $\sigma_{\text{Si}}$ and $n$-section ladder reduction).
- Page 3: Verified continuation of Section IV, Fig. 3 caption and circuit labels ($R'(f), L'(f), C_m', C_{\text{ox}}', G_s', C_s'$), Section V (Simulation/Measurement Results) covering the 5 nH $\sigma_{\text{Si}} = 10\text{ S/m}$ case [9] and 10 nH CMOS $\sigma_{\text{Si}} = 10^4\text{ S/m}$ case, **Fig. 4** (missed by Pass 0 automated caption detector due to preceding `(b)` line in OCR block; manually captured and added to `figures_manifest.json` and `## Figures`), and start of Section VI (Conclusion).
- Page 4: Verified Fig. 5(a) inductance and Fig. 5(b) $|Q|$ plots (0–3.5 GHz) and caption, continuation of Section VI (Conclusion), Acknowledgement (HP EEsof), and all 11 References `[1]`–`[11]`. Confirmed 0 tables in the paper.

### Pass 3 accuracy audit:

- Verified: All 7 author names and affiliations (`R. D. Lutz, Y. Hahm, A. Weisshaar, V. K. Tripathi` at Oregon State Univ.; `A. Grzegorek, W. McFarland` at HP Labs; `J. Meyer` at HP EEsof), conference venue (`1998 IEEE Radio Frequency Integrated Circuits Symposium`, pp. 313–316) and Crossref paper DOI `10.1109/RFIC.1998.682341`, equation $\delta = 1/\sqrt{\pi\mu\sigma f}$, all 5 figure captions and axis values read directly from `page01_render.png`–`page04_render.png`, and all 11 reference citations `[1]`–`[11]`.
- Verified: All 5 canonical figure PNGs (`./figures/figure_01.png`–`figure_05.png`) visually against their respective PDF pages; no tables present (`tables_manifest.json` is empty `[]`, `verify_table_extraction.py` N/A).
- Corrected: Re-clipped Fig. 1 (`z_manual`, `clip_pt=[300, 262, 540, 466]`, `--white-pad 12`) to remove paper title/author text bleed present in the Pass 0 `a_column_vector` clip; manually captured and added Fig. 4 (`z_manual`, `clip_pt=[300, 60, 545, 527]`, `--white-pad 12`) which Pass 0 missed on Page 3 due to the `(b)\nFig. 4.` OCR block layout; fixed OCR text corruptions (`17. K. Tripathi`, `asi = lo4 S/m`, `S = l/ds`) across bibliographic and body sections.

### Pass 3: Figure selection

Reviewed all candidate files in `figures/candidates/` against `audit_pages/page01_render.png`–`page04_render.png` and updated `figures_manifest.json` via `select_figure.py`:

- Fig. 1: `z_manual` — manual clip (`[300, 262, 540, 466]` + 12 px white pad) excludes the paper title and author block that bled into `a_column_vector` and `z_page_inset`.
- Fig. 2: `a_column_vector` — clean single-column crop containing the full $\text{Si-SiO}_2$ cross-section, equivalent circuit, and caption without bleed.
- Fig. 3: `a_column_vector` — clean single-column crop containing both the distributed network, reduction arrow, $n$-turn ladder schematic, and caption.
- Fig. 4: `z_manual` — manual clip (`[300, 60, 545, 527]` + 12 px white pad) recovering Fig. 4(a)-(b) and its caption on Page 3 right column (missed by Pass 0 OCR caption parser).
- Fig. 5: `a_column_vector` — clean single-column crop containing both (a) inductance and (b) $|Q|$ comparison plots and caption.
