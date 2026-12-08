# A Physical Analytical Model of Multilayer On-Chip Inductors

## Bibliographic information

| Field | Value |
|-------|-------|
| Authors | K. Y. Tong and C. Tsui |
| Affiliations | Department of Electronic and Information Engineering, The Hong Kong Polytechnic University, Kowloon, Hong Kong |
| Venue | IEEE Transactions on Microwave Theory and Techniques |
| Venue type | journal |
| Year | 2005 |
| Volume / issue / pages | Vol. 53, No. 4, pp. 1143–1149 (April 2005) |
| Paper DOI | [10.1109/TMTT.2005.845721](https://doi.org/10.1109/TMTT.2005.845721) |
| arXiv | N/A |
| URL | https://doi.org/10.1109/TMTT.2005.845721 |
| Keywords | Eddy currents, inductor model, on-chip inductors, RF integrated circuits (ICs) |
| Open access | No |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- **Problem:** Existing lumped analytical models for on-chip inductors target planar spirals, assume constant eddy-current width (overpredicting high-frequency metal loss as $f^2$), and mis-scale substrate oxide capacitances for 3D multilayer structures.
- **Method:** Develops a physical lumped $\pi$-model for multilayer CMOS inductors incorporating (1) 3D normal magnetic field projection ($F_k = h_k/d_k$), skin-depth-like frequency-dependent eddy-current width $w_{\text{ed}}$, and eddy-current loop reactance $2\pi f L_{\text{ed}}$; (2) substrate eddy-current loss via center field $B_c$ and effective depth $t_{\text{si}}$; and (3) energy-based coupling capacitance $C_c$ from Grover inductance voltage drops plus $L_{M1}/L_{\text{tot}}$-scaled oxide capacitances $C_{\text{ox1}}, C_{\text{ox2}}$.
- **Main result:** Across 3-metal-layer AMS 0.6-$\mu$m epitaxial CMOS inductors ($W = 5\text{–}20\ \mu\text{m}$, $L \approx 5\ \text{nH}$) up to 5 GHz, the model closely matches measured $S$-parameters (normal wafers) and MicroWave Office EM simulations (back-etched substrates) for $f_o$, $R_{\text{pr}}$, $R_{\text{sub}}$, and $Q$.
- **Why it matters:** Enables fast, physically interpretable design optimization—specifically revealing the frequency-dependent crossover where narrower metal widths outperform wider ones at high GHz frequencies due to reduced proximity and substrate eddy-current losses.

## Problem statement

On-chip inductors in silicon CMOS integrated circuits suffer from low quality factors ($Q$) caused by dc/ac losses in the metal windings and eddy-current/displacement-current losses in the conductive Si substrate. While 3D multilayer inductors substantially reduce chip area compared to planar spirals, their electromagnetic behavior is harder to capture in compact lumped models: magnetic fields from neighboring turns in different metal layers strike conductors at oblique angles, eddy-current crowding varies with frequency, and interlayer parallel-plate capacitances dominate self-resonance.

Prior analytical models either focus exclusively on planar topologies [1], [10]–[13] or rely on simplifying assumptions—such as a constant eddy-current width $w_{\text{ed}}$, neglecting the self-inductance reactance of the eddy-current path, assuming a linear voltage drop along the inductor length, and splitting substrate oxide capacitance equally across the lumped model—that break down for multilayer inductors at multi-GHz frequencies.

## Motivation

Compact, low-cost RF system-on-chip (SoC) designs increasingly adopt multilayer inductors to save silicon area. Although distributed multi-filament analytical models [5], [6] and full-wave EM solvers achieve high accuracy, they are computationally expensive and obscure parameter dependencies. A fast, scalable, physics-based lumped model is needed so circuit designers can directly trade off metal width, turn count, and substrate effects to maximize $Q$ at a target operating frequency.

## Prior art

- **Distributed filament models** [5], [6] (Niknejad & Meyer 1998; Grau et al. 2001): Partition each segment into multiple filaments to capture skin and proximity effects accurately, at the cost of high complexity and simulation time.
- **Planar lumped models** [1], [10]–[13] (Yue & Wong 2000; Mohan et al. 1997; Long & Copeland 1997; Wu et al. 1999; Long & Danesh 2001): Provide fast $\pi$-model expressions for planar spirals, but assume substrate capacitance $C_T$ splits equally into $C_{\text{ox1}} = C_{\text{ox2}} = C_T/2$, which overestimates substrate capacitance in multilayer inductors where only the bottom metal layer faces the substrate.
- **Metal proximity eddy-current models** [7]–[9] (Sieiro et al. 2002; Lopez-Villegas et al. 2000; Kuhn & Ibrahium 2001): Model edge eddy currents using a fixed width $w_{\text{ed}}$ (or $W/4$) and omit the inductive reactance $2\pi f L_{\text{ed}}$ when computing eddy-current magnitude, yielding $R_{\text{pr}} \propto f^2$ that overpredicts high-frequency metal resistance.
- **Substrate loss & micromachining** [2]–[4] (Niknejad & Meyer 2001; Floyd et al. 2000; Ozgur et al. 2000): Characterize conductive-substrate eddy currents and demonstrate $Q$ improvement via high-resistivity substrates or backside etching.
- **Multilayer 3D inductor capacitance models** [14], [15] (Zolfaghari et al. 2001; Tang et al. 2002): Estimate $C_c$ assuming a constant voltage drop per unit length; Tong and Tsui show this linear-voltage assumption deviates by ~10% in $V_i$ for longer-segment inductors ($W = 20\ \mu\text{m}$, side length $191\ \mu\text{m}$).

## Category of work

Primary: `circuit-theory`  
Secondary: `measurement-characterization`  
Note: Physical lumped analytical modeling of 3D multilayer CMOS on-chip inductors (metal proximity eddy currents, substrate eddy currents, capacitive energy / SRF) validated against 0.6-$\mu$m CMOS measurements and MicroWave Office EM simulations.

## Method / approach

The inductor is represented by the lumped $\pi$-equivalent circuit in Fig. 1, comprising total effective inductance $L_{\text{tot}}$, total series resistance $R_{\text{tot}}$, inter-segment coupling capacitance $C_c$, metal-to-substrate oxide capacitances $C_{\text{ox1}}, C_{\text{ox2}}$, and substrate networks ($C_{\text{si1}}, R_{\text{si1}}, C_{\text{si2}}, R_{\text{si2}}$).

### 1. Metal Eddy-Current Losses (Proximity Effect)

For a square-spiral multilayer inductor, the resistance $R_i$ of the $i$th metal segment of length $l_i$, width $W$, and sheet resistance $R_{\text{sh}}$ is:

$$R_i = \frac{R_{\text{sh}} l_i}{W} + R_{\text{ed},i}, \qquad R_{\text{ed},i} = \frac{P_{\text{ed},i}}{I_{\text{imp}}^2}$$

where $I_{\text{imp}}$ is the impressed current and $P_{\text{ed},i}$ is the eddy-current power loss. Summing line-current contributions from all other parallel segments $k$ at horizontal/vertical separation $(d_k, h_k)$ gives the average normal magnetic flux density $B_i$ at segment $i$:

$$B_i = C_m \sum_k \frac{\mu_o I_{\text{imp}} \delta_k F_k}{4\pi d_k} \left[\frac{l_k}{\sqrt{d_k^2 + l_k^2/4}}\right]$$

where $\delta_k \in \{+1, -1\}$ encodes current direction, $F_k = h_k / d_k$ extracts the normal component for 3D multilevel segments, and $C_m < 1$ ($C_m = 0.83$ fitted) compensates for field roll-off toward segment ends.

The induced loop voltage is $v_i = 2\pi f B_i l_i (W - 2w_{\text{ed}})$, where the eddy-current edge width $w_{\text{ed}}$ is modeled analogously to skin depth:

$$w_{\text{ed}} = \frac{1}{\sqrt{\pi f \mu_o \sigma}}$$

Modeling the eddy-current path as two parallel wires of diameter $w_{\text{ed}}$ separated by $(W - w_{\text{ed}})$ yields loop self-inductance $L_{\text{ed}}$ and resistance $r_{\text{ed}}$:

$$L_{\text{ed}} = \frac{\mu_o l_i}{\pi} \ln\left(\frac{W - w_{\text{ed}}}{w_{\text{ed}}}\right), \qquad r_{\text{ed}} = \frac{2 l_i R_{\text{sh}}}{w_{\text{ed}}}$$

Including the loop reactance $2\pi f L_{\text{ed}}$ in the eddy-current magnitude $I_{\text{ed},i} = v_i / \sqrt{r_{\text{ed}}^2 + 4\pi^2 f^2 L_{\text{ed}}^2}$ gives:

$$R_{\text{ed},i} = \frac{v_i^2 r_{\text{ed}}}{\left(r_{\text{ed}}^2 + 4\pi^2 f^2 L_{\text{ed}}^2\right) I_{\text{imp}}^2}, \qquad R_{\text{ac}} = \frac{R_{\text{sh}} l_T}{W} + \sum_{i=1}^n R_{\text{ed},i} = \frac{R_{\text{sh}} l_T}{W} + R_{\text{pr}}$$

where $l_T$ is the total metal length and $R_{\text{pr}}$ is the total proximity resistance.

### 2. Silicon Substrate Eddy-Current Loss

For inductors with a large center hole, the magnetic field in the substrate is approximated by the normal field $B_c$ at the inductor center over an equivalent penetration depth $t_{\text{si}}$ ($t_{\text{si}} = 80\ \mu\text{m}$ fitted):

$$P_{\text{sub}} = \frac{\pi^2 A^2 B_c^2 f^2 t_{\text{si}}}{8 \rho_{\text{si}}} = I_{\text{imp}}^2 R_{\text{sub}}, \qquad R_{\text{tot}} = \frac{R_{\text{sh}} l_T}{W} + \sum_{i=1}^n R_{\text{ed},i} + R_{\text{sub}}$$

where $A$ is the inductor area and $\rho_{\text{si}}$ is the substrate resistivity.

### 3. Self-Resonant Frequency ($C_c$ and $C_{\text{ox1}}, C_{\text{ox2}}$)

Segment voltages are computed from self-inductance $L_i$ and mutual inductance $M_{ij}$ (via Grover's method [16], clamping $M_{ij} = \sqrt{L_i L_j}$ whenever Grover's geometric-mean-distance approximation exceeds $\sqrt{L_i L_j}$ for stacked turns):

$$V_i = j I_{\text{imp}} (2\pi f) \left(L_i + \sum_j \delta_{ij} M_{ij}\right)$$

Node voltages determine the total capacitive energy $E_c$ stored across all interlayer parallel-plate and fringing capacitances, yielding $C_c = 2 E_c / V^2$. Because only the bottom metal layer ($M1$, with effective inductance $L_{M1}$) couples directly to the substrate capacitance $C_T$, the lumped oxide capacitances are scaled by $L_{M1}/L_{\text{tot}}$:

$$C_{\text{ox1}} = C_{\text{ox2}} = \frac{C_T L_{M1}}{2 L_{\text{tot}}}$$

### 4. Parameter Extraction from $S$-Parameters

With port 2 short-circuited, $Q = -\text{Im}(Y_{11}) / \text{Re}(Y_{11})$, self-resonant frequency $f_o \approx \frac{1}{2\pi\sqrt{L(C_c + C_{\text{ox1}})}}$ (since $2\pi f C_{\text{si1}} R_{\text{si1}} \ll 1$ and $2\pi f C_{\text{ox1}} R_{\text{si1}} \ll 1$), and total resistance is extracted as:

$$R_{\text{tot}} \approx \text{Re}(Z_{11}) \left(1 - \frac{f^2}{f_o^2}\right)^2$$

## Experimental setup

- **Process:** AMS 0.6-$\mu$m standard CMOS technology with 3 metal layers ($M1, M2, M3$) on a heavily doped epitaxial Si substrate ($\rho_{\text{si}} = 0.015\ \Omega\cdot\text{cm}$).
- **Inductor topology:** Two-turn 3D multilayer square spiral (one stacked turn $M3 \to M1$ in series with one stacked turn $M2 \to M3$, following Tang et al. [15] to reduce $C_c$).
- **Test matrix:** Four designs (`M05`, `M10`, `M15`, `M20`) with metal width $W \in \{5, 10, 15, 20\}\ \mu\text{m}$, fixed $2\ \mu\text{m}$ turn-to-turn spacing, outer side lengths $\{113, 143, 169, 191\}\ \mu\text{m}$, all targeting 5 nH low-frequency inductance.
- **Characterization:** Coplanar-probe $S$-parameter measurements up to 5 GHz using an 8720ES network analyzer with open-pad deembedding.
- **EM simulation:** MicroWave Office numerical EM simulations of back-etched inductors (Si substrate removed) to isolate metal proximity losses and validate $f_o$ and $Q$ without substrate loss.

## Results summary

- **Self-resonant frequency ($f_o$):** Model predictions match measured $f_o$ on normal epitaxial samples (~12–13 GHz at $W=5\ \mu\text{m}$ down to ~6 GHz at $W=20\ \mu\text{m}$) and simulated $f_o$ on back-etched samples (~15.5–16.3 GHz at $W=5\ \mu\text{m}$ down to ~7.2 GHz at $W=20\ \mu\text{m}$). The segment-voltage calculation differs from the prior linear-voltage assumption by ~10% in $V_i$ for the $20\ \mu\text{m}$ ($191\ \mu\text{m}$ side length) inductor.
- **Metal proximity resistance ($R_{\text{pr}}$):** With $C_m = 0.83$, the model matches MicroWave Office back-etched simulations up to 5 GHz across all four widths (~1.85 $\Omega$ sim / ~1.6 $\Omega$ model at 5 GHz for $W=5\ \mu\text{m}$ up to ~6.9 $\Omega$ sim / ~6.8 $\Omega$ model for $W=20\ \mu\text{m}$). Crucially, $R_{\text{pr}}$ grows sub-quadratically with frequency ($< f^2$), explained by the frequency-dependent $w_{\text{ed}}$ and $L_{\text{ed}}$ reactance (confirming the trend independently of $C_m$).
- **Substrate eddy-current resistance ($R_{\text{sub}}$):** With $t_{\text{si}} = 80\ \mu\text{m}$, the model matches measured $R_{\text{sub}}$ across $W = 5\text{–}20\ \mu\text{m}$ up to 5 GHz (reaching ~27.5 $\Omega$ exp / ~30 $\Omega$ model at 5 GHz for $W=20\ \mu\text{m}$). On the $0.015\ \Omega\cdot\text{cm}$ epi substrate, $R_{\text{sub}}$ is several times larger than $R_{\text{pr}}$ and scales strongly with inductor area $A^2$.
- **Quality factor ($Q$):** Good agreement between model and experiment (normal samples, peak $Q \approx 3.3\text{–}3.4$) and between model and simulation (back-etched samples, peak $Q \approx 5.9\text{–}6.1$). At lower frequencies, wider metal ($20\ \mu\text{m}$) yields higher $Q$ due to lower dc resistance; at higher frequencies (above ~3.5–4 GHz for normal samples), narrower metal ($5\ \mu\text{m}$) achieves higher $Q$ due to lower metal and substrate eddy-current losses.

## Contributions

- Developed a physics-based lumped analytical model for 3D multilayer CMOS on-chip inductors covering metal proximity losses, substrate eddy-current losses, and self-resonant frequency.
- Introduced a frequency-dependent eddy-current width $w_{\text{ed}} = 1/\sqrt{\pi f \mu_o \sigma}$ and included the eddy-current loop reactance $2\pi f L_{\text{ed}}$ in $I_{\text{ed},i}$, explaining the sub-$f^2$ frequency dependence of $R_{\text{pr}}$ observed in EM simulations.
- Incorporated the 3D normal-field geometric factor $F_k = h_k / d_k$ for multilevel metal segments and identified/corrected Grover's $M_{ij} > \sqrt{L_i L_j}$ artifact for tightly stacked turns.
- Proposed an inductive-energy-consistent scaling $C_{\text{ox1}} = C_{\text{ox2}} = C_T L_{M1} / (2 L_{\text{tot}})$ for bottom-layer substrate oxide capacitance and energy-based $C_c$ evaluation using actual segment voltage drops.
- Validated the model against 0.6-$\mu$m CMOS measurements (with epitaxial substrate) and MicroWave Office EM simulations (back-etched) across 5–20 $\mu$m metal widths up to 5 GHz.

## Innovations

- **Frequency-dependent $w_{\text{ed}}$ + loop reactance $L_{\text{ed}}$:** Unlike [7]–[9] which fix $w_{\text{ed}}$ and drop $2\pi f L_{\text{ed}}$ from the denominator of $I_{\text{ed},i}$, combining skin-depth scaling with loop reactance captures the sub-$f^2$ saturation of $R_{\text{pr}}$ above 2 GHz.
- **Bottom-layer inductance ratio $L_{M1}/L_{\text{tot}}$ for $C_{\text{ox}}$:** Corrects the planar $C_T/2$ assumption by matching the $L_{M1}$–$C_T$ resonance to the lumped $L_{\text{tot}}$–$C_{\text{ox}}$ resonance, preventing severe overestimation of substrate capacitive loading in 3D inductors.
- **Analysis:** The Grover coupling clamp ($M_{ij} \leftarrow \sqrt{L_i L_j}$) is a practical numerical safeguard for stacked 3D spirals where thin interlayer oxides make GMD approximations unphysical.

## Limitations and future work

- **Empirical fitting parameters:** The model relies on two fitted constants—$C_m = 0.83$ (magnetic field variation along segment length) and $t_{\text{si}} = 80\ \mu\text{m}$ (effective substrate penetration depth)—rather than closed-form first-principles derivations.
- **Center-field substrate approximation:** $P_{\text{sub}}$ uses a uniform normal field $B_c$ at the inductor center, which assumes a large center-hole-to-total-area ratio and may lose accuracy for inductors with small inner openings or many tightly packed inner turns.
- **Quasi-static / phase-delay assumption:** Neglects phase delay between impressed currents in different segments, restricting validity to inductor sizes and frequencies below/near the first resonance (validated up to 5 GHz).
- **Fixed spacing and single topology:** Experimental validation only varies metal width ($5\text{–}20\ \mu\text{m}$) at a fixed $2\ \mu\text{m}$ spacing for a single 2-turn 3-layer topology in 0.6-$\mu$m CMOS.
- **Analysis:** Displacement current in $R_{\text{si}}$ is neglected relative to substrate eddy current due to the $0.015\ \Omega\cdot\text{cm}$ epi wafer; application to high-resistivity substrates requires retaining the $C_{\text{ox}}$–$R_{\text{si}}$–$C_{\text{si}}$ branch.

## Research opportunity

<!-- Agent synthesis: gaps from prior art, gaps from this paper, concrete follow-on ideas for our lab -->

- **Closed-form $C_m$ and $t_{\text{si}}$:** Replace the fitted $C_m = 0.83$ and $t_{\text{si}} = 80\ \mu\text{m}$ with analytical expressions (e.g., integrating Biot–Savart along the segment for $C_m$ and skin-depth/aspect-ratio-dependent $t_{\text{si}}$) so the model generalizes across arbitrary stackups and turn ratios without EM re-fitting.
- **Extension to modern nanoscale BEOL & 2-port differential/transformer topologies:** Test and extend the $L_{M1}/L_{\text{tot}}$ capacitance scaling and $F_k = h_k/d_k$ proximity model to 6–12 metal-layer FinFET/FD-SOI stackups, thick top-metal / ultra-thick aluminum redistribution layers, and differential/tapped transformers.
- **Unified $R_{\text{sub}}$ + displacement-current regime:** Combine Eq. (11) with an analytical $R_{\text{si}}$–$C_{\text{si}}$ displacement-loss model to bridge low-resistivity epi ($\sim 0.015\ \Omega\cdot\text{cm}$) and standard/high-resistivity ($\sim 10\text{–}1000\ \Omega\cdot\text{cm}$) CMOS substrates.
- **Fast width-per-frequency optimizer:** Embed Eqs. (1)–(18) into an automated PDK/pcell sizing loop (e.g., `inductor_pcell`) to select optimal metal width $W(f_{\text{op}})$ and turn-layer assignment before running expensive 3D FDTD/openEMS verification.

## Pros and cons

<!-- Agent assessment — not author claims. Distinct from Contributions and Limitations. -->

### Pros

- Clean physical derivation that explains *why* $R_{\text{pr}}$ deviates from $f^2$ above 2 GHz ($w_{\text{ed}}(f)$ and $L_{\text{ed}}$ reactance) and *why* narrower traces win in $Q$ at higher GHz frequencies.
- Separates metal loss from substrate loss cleanly by combining on-wafer measurements (epi CMOS) with back-etched EM simulations (MicroWave Office).
- Identifies subtle pitfalls in 3D lumped modeling—Grover's $M_{ij} > \sqrt{L_i L_j}$ violation on stacked turns and planar $C_T/2$ overestimation—and provides simple, physically grounded fixes.

### Cons

- **Analysis:** Relies on two fitted parameters ($C_m = 0.83$, $t_{\text{si}} = 80\ \mu\text{m}$) tuned to the four 5-nH test structures, without out-of-sample validation on different inductances, turn counts, or spacings.
- **Analysis:** No direct comparison plot against prior analytical models (e.g., [7], [9], [14], [15]) is shown in Figs. 4–8—only against experiment and EM simulation.
- **Analysis:** Back-etched results (Figs. 4, 5, 8) are compared against numerical EM simulation rather than physically micromachined silicon samples, leaving real etch-induced stress/parasitics untested.

## Benchmarks and tables

### Table I: DIMENSIONS OF INDUCTORS

Source page 4.  
Data: transcribed from [table_i.png](./tables/table_i.png) (`extraction_method: image_only`, `needs_manual_review: true`).

| Sample | Metal width | Space between metals | Outer side length |
|--------|-------------|----------------------|-------------------|
| M05 | 5 µm | 2 µm | 113 µm |
| M10 | 10 µm | 2 µm | 143 µm |
| M15 | 15 µm | 2 µm | 169 µm |
| M20 | 20 µm | 2 µm | 191 µm |

## Figures

### Figure 1: Lumped model of multilayer on-chip inductors.

![Figure 1](./figures/figure_01.png)

*Page 1. Interpretation: Standard lumped $\pi$-equivalent circuit with series $L_{\text{tot}}$ and $R_{\text{tot}}$, parallel coupling capacitance $C_c$, oxide capacitances $C_{\text{ox1}}, C_{\text{ox2}}$, and shunt substrate $C_{\text{si1}} \parallel R_{\text{si1}}$ and $C_{\text{si2}} \parallel R_{\text{si2}}$ branches.*

### Figure 2: Cross section of a metal segment showing the normal magnetic field $B(x,y)$, and eddy current with width $w_{\text{ed}}$ flowing round the edges.

![Figure 2](./figures/figure_02.png)

*Page 2. Interpretation: Illustrates normal magnetic flux $B(x,y)$ penetrating a conductor of width $W$ and inducing opposing edge eddy currents confined within effective width $w_{\text{ed}}$ along both edges.*

### Figure 3: Structure of multilayer inductor studied.

![Figure 3](./figures/figure_03.png)

*Page 4. Interpretation: 3D perspective of the 2-turn, 3-metal-layer ($M1, M2, M3$) CMOS inductor combining a stacked $M3\to M1$ turn with a stacked $M2\to M3$ turn to reduce $C_c$.*

### Figure 4: Comparison of self-resonant frequencies of inductors with different metal widths: normal samples ($\bigcirc$: model, $\triangle$: experiment), and back-etched samples ($\square$: model, $\nabla$: simulation).

![Figure 4](./figures/figure_04.png)

*Page 5. Interpretation: Self-resonant frequency $f_o$ decreases from ~12–13 GHz (normal) / ~15.5–16.3 GHz (back-etched) at $W=5\ \mu\text{m}$ to ~6 GHz (normal) / ~7.2 GHz (back-etched) at $W=20\ \mu\text{m}$, showing close agreement between model, experiment, and EM simulation.*

### Figure 5: Comparison of metal resistance due to proximity effect ($R_{\text{pr}}$) in inductors with different metal widths between our model (solid line) and numerical simulation ($\blacktriangle$: 20 $\mu$m, $\blacktriangledown$: 15 $\mu$m, $\blacksquare$: 10 $\mu$m, $\bullet$: 5 $\mu$m).

![Figure 5](./figures/figure_05.png)

*Page 5. Interpretation: $R_{\text{pr}}$ increases sub-quadratically from 1 to 5 GHz (reaching ~6.9 $\Omega$ sim / ~6.8 $\Omega$ model for $20\ \mu\text{m}$ vs. ~1.85 $\Omega$ sim / ~1.6 $\Omega$ model for $5\ \mu\text{m}$ at 5 GHz), accurately tracked by the model with $C_m = 0.83$.*

### Figure 6: Comparison of resistance due to substrate eddy-current loss ($R_{\text{sub}}$) in inductors with different metal widths between our model (solid line) and experiment ($\blacktriangle$: 20 $\mu$m, $\blacktriangledown$: 15 $\mu$m, $\blacksquare$: 10 $\mu$m, $\bullet$: 5 $\mu$m).

![Figure 6](./figures/figure_06.png)

*Page 5. Interpretation: $R_{\text{sub}}$ on the $0.015\ \Omega\cdot\text{cm}$ epi substrate rises steeply with both frequency and metal width (up to ~27.5 $\Omega$ exp / ~30 $\Omega$ model at 5 GHz for $20\ \mu\text{m}$), matching the $t_{\text{si}} = 80\ \mu\text{m}$ model.*

### Figure 7: Comparison of $Q$ factors of inductors with different metal widths: our model (solid line) and experiment ($\blacktriangle$: 20 $\mu$m, $\blacktriangledown$: 15 $\mu$m, $\blacksquare$: 10 $\mu$m, $\bullet$: 5 $\mu$m).

![Figure 7](./figures/figure_07.png)

*Page 6. Interpretation: Measured vs. modeled $Q$ up to 5 GHz on normal epi CMOS samples; peak $Q \approx 3.3\text{–}3.4$, with wider $20\ \mu\text{m}$ winning below ~1.5 GHz and narrower $5\ \mu\text{m}$ winning above ~3.5–4 GHz.*

### Figure 8: Comparison of $Q$ factors of inductors with different metal widths after etching the substrate: our model (solid line) and numerical simulation ($\blacktriangle$: 20 $\mu$m, $\blacktriangledown$: 15 $\mu$m, $\blacksquare$: 10 $\mu$m, $\bullet$: 5 $\mu$m).

![Figure 8](./figures/figure_08.png)

*Page 6. Interpretation: Simulated vs. modeled $Q$ up to 5 GHz for back-etched inductors (metal loss only); $Q$ roughly doubles (up to ~5.9–6.1), with $15\text{–}20\ \mu\text{m}$ peaking higher at 4–5 GHz before proximity loss overtakes.*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported |
| Data | Not reported (table dimensions in Table I; plotted curves in Figs. 4–8) |
| Supplement | Not reported |

## References

1. S. P. Yue and S. S. Wong, "Physical modeling of spiral inductors on silicon," *IEEE Trans. Electron Devices*, vol. 47, no. 3, pp. 560–568, Mar. 2000 DOI: [10.1109/16.824729](https://doi.org/10.1109/16.824729) `[resolved]`
2. A. M. Niknejad and R. G. Meyer, "Analysis of eddy-current losses over conductive substrates with applications to monolithic inductors and transformers," *IEEE Trans. Microw. Theory Tech.*, vol. 49, no. 1, pp. 166–176, Jan. 2001 DOI: [10.1109/22.900004](https://doi.org/10.1109/22.900004) `[resolved]`
3. B. A. Floyd, C. M. Hung, and K. K. O, "The effects of substrate resistivity on RF component and circuit performance," in *Proc. Int. Interconnect Technology Conf.*, 2000, pp. 164–166 DOI: not found `[error]`
4. M. Ozgur, M. E. Zaghloul, and M. Gaitan, "Optimization of backside micromachined CMOS inductors for RF applications," in *Proc. IEEE Int. Circuits Systems Symp.*, vol. 5, May 2000, pp. 185–188 DOI: [10.1109/iscas.2000.857394](https://doi.org/10.1109/iscas.2000.857394) `[resolved]`
5. A. M. Niknejad and R. G. Meyer, "Analysis, design and optimization of spiral inductors and transformers for Si RF ICs," *IEEE J. Solid-State Circuits*, vol. 33, no. 10, pp. 1470–1481, Oct. 1998 DOI: [10.1109/4.720393](https://doi.org/10.1109/4.720393) `[resolved]`
6. G. Grau, U. Langmann, W. Winkler, D. Knoll, and K. Pressel, "A 5.8 GHz Si/SiGe VCO with amplitude control for wireless LAN applications," *IEICE Trans. Electron.*, vol. E84-C, pp. 1437–1441, Oct. 2001 DOI: [10.1109/bipol.1999.803550](https://doi.org/10.1109/bipol.1999.803550) `[resolved]`
7. J. Sieiro, J. M. Lopez-Villegas, J. Cabanillas, J. A. Osoriao, and J. Samitier, "A physical frequency-dependent compact model for RF integrated inductors," *IEEE Trans. Microw. Theory Tech.*, vol. 50, no. 1, pp. 384–392, Jan. 2002 DOI: [10.1109/22.981290](https://doi.org/10.1109/22.981290) `[resolved]`
8. J. M. Lopez-Villegas, J. Samitier, C. Cane, and P. Losantos, "Improvement of the quality factor of RF integrated inductors by layout optimization," *IEEE Trans. Microw. Theory Tech.*, vol. 48, no. 1, pp. 76–83, Jan. 2000 DOI: not found `[error]`
9. W. B. Kuhn and N. M. Ibrahium, "Analysis of current crowding effects in multiturn spiral inductors," *IEEE Trans. Microw. Theory Tech.*, vol. 49, no. 1, pp. 166–176, Jan. 2001 DOI: not found `[error]`
10. S. S. Mohan, M. M. Hershenson, S. P. Boyd, and T. H. Lee, "Simple accurate expressions for planar spiral inductors," *IEEE J. Solid-State Circuits*, vol. 32, no. 3, pp. 357–369, Mar. 1997 DOI: not found `[error]`
11. J. R. Long and M. A. Copeland, "The modeling, characterization and design of monolithic inductors for silicon RF ICs," *IEEE J. Solid-State Circuits*, vol. 32, no. 3, pp. 357–369, Mar. 1997 DOI: [10.1109/4.557634](https://doi.org/10.1109/4.557634) `[resolved]`
12. W. C. Wu, Y. J. Chan, and C. K. Wang, "An enhanced model for planar inductors in CMOS technology," in *Int. VLSI Technology, Systems, Applications Symp.*, 1999, pp. 143–146 DOI: [10.1109/vtsa.1999.786021](https://doi.org/10.1109/vtsa.1999.786021) `[resolved]`
13. J. R. Long and M. Danesh, "A uniform compact model for planar RF/MMIC interconnect, inductors and transformers," in *Proc. Bipolar/BiCMOS Circuits Technology Meeting*, Oct. 2001, pp. 167–170 DOI: [10.1109/bipol.2001.957883](https://doi.org/10.1109/bipol.2001.957883) `[resolved]`
14. A. Zolfaghari, A. Chan, and B. Razavi, "Stacked inductors and transformers in CMOS technology," *IEEE J. Solid-State Circuits*, vol. 36, no. 4, pp. 620–627, Apr. 2001 DOI: [10.1109/4.913740](https://doi.org/10.1109/4.913740) `[resolved]`
15. C. C. Tang, C. H. Wu, and S. I. Liu, "Miniature 3-D inductors in standard CMOS process," *IEEE J. Solid-State Circuits*, vol. 37, no. 4, pp. 471–479, Apr. 2002 DOI: [10.1109/4.991385](https://doi.org/10.1109/4.991385) `[resolved]`
16. F. W. Grover, *Inductance Calculations*. New York: Dover, 1962 DOI: not found `[error]`
17. E. Pettenpaul, H. Kapusta, A. Weisgerber, H. Mampe, J. Luginsland, and I. Wolff, "CAD models of lumped elements on GaAs up to 18 GHz," *IEEE Trans. Microw. Theory Tech.*, vol. 36, no. 2, pp. 294–304, Feb. 1988 DOI: [10.1109/22.3518](https://doi.org/10.1109/22.3518) `[resolved]`
## Extraction notes

- Pass 0: scaffold; extract figures/tables; `audit_manifest.json` generated
- Pass 1: initial draft (UTF-8); `table_i.png` transcribed manually (`image_only`)

### Pass 2 audit log:

- Page 1: Verified title, authors (K. Y. Tong, C. Tsui), PolyU Hong Kong affiliation, IEEE TMTT Vol. 53 No. 4 April 2005 pp. 1143–1149, DOI `10.1109/TMTT.2005.845721`, Abstract, Keywords, Section I, Section II-A intro, Eq. (1), and Fig. 1 (`Lumped model of multilayer on-chip inductors.`).
- Page 2: Verified Fig. 2 (`Cross section of a metal segment...`) and Eqs. (2)–(9) covering $R_{\text{ed},i}$, 3D normal field $B_i$ with $F_k = h_k/d_k$, induced voltage $v_i$, skin-depth-like $w_{\text{ed}}$, loop $L_{\text{ed}}$ and $r_{\text{ed}}$, and reactance-inclusive $I_{\text{ed},i}$.
- Page 3: Verified Eq. (10) ($R_{\text{ac}}$ / $R_{\text{pr}}$), Section II-B substrate eddy-current loss Eqs. (11)–(13) ($P_{\text{sub}}, R_{\text{sub}}, R_{\text{tot}}$), Section II-C SRF Eqs. (14)–(15) ($V_i$ via Grover's method with $M_{ij} \le \sqrt{L_i L_j}$ clamp, 10% difference vs linear-voltage model on $20\ \mu\text{m}$/$191\ \mu\text{m}$ sample, and energy-based $C_c$).
- Page 4: Verified Fig. 3 (`Structure of multilayer inductor studied.`), Eq. (16) ($C_{\text{ox1}} = C_{\text{ox2}} = C_T L_{M1} / (2 L_{\text{tot}})$), Section III setup (AMS 0.6-$\mu$m CMOS, epi substrate, 8720ES VNA, MicroWave Office), Table I (`DIMENSIONS OF INDUCTORS`), and Eqs. (17)–(18) ($Q$ and $f_o$).
- Page 5: Verified Figs. 4, 5, 6, Eqs. (19)–(20) ($\text{Re}(Z_{11})$ and $R_{\text{tot}}$ extraction), fitted $C_m = 0.83$, fitted $t_{\text{si}} = 80\ \mu\text{m}$, and epi resistivity $0.015\ \Omega\cdot\text{cm}$.
- Page 6: Verified Figs. 7 and 8 ($Q$ vs frequency up to 5 GHz for normal and back-etched samples), Section IV Conclusion (width crossover for max $Q$ vs frequency), and all 17 References [1]–[17].
- Page 7: Verified author biography for K. Y. Tong and note for C. Tsui; no figures, tables, or equations on page 7.

### Pass 3 accuracy audit:

- Verified: All bibliographic metadata, Eqs. (1)–(20) from rendered pages 1–5, Table I cell values (`M05`–`M20`, widths `5–20 µm`, spacing `2 µm`, outer side lengths `113–191 µm`) against `tables/table_i.png` (`verify_table_extraction.py` skipped image-only table as expected), all 8 figure PNGs against captions, and 17 references via `resolve_dois.py` (12 resolved DOIs, 5 unresolvable/book/conference entries marked `DOI: not found`).
- Corrected: Refined Fig. 5, Fig. 6, and Fig. 8 peak/endpoint values in Results summary and figure interpretations (~6.9 $\Omega$ sim / ~6.8 $\Omega$ model for $R_{\text{pr}}$ at 5 GHz, $20\ \mu\text{m}$; ~27.5 $\Omega$ exp / ~30 $\Omega$ model for $R_{\text{sub}}$ at 5 GHz, $20\ \mu\text{m}$; ~5.9–6.1 peak $Q$ in Fig. 8 instead of ~6.5).

### Pass 3: Figure selection

Review `figures/candidates/` for each figure; confirm or update via `select_figure.py`.

- Fig. 1: `c_column_raster` — clean lumped pi-model circuit diagram and caption without title bleed
- Fig. 2: `c_column_raster` — clean metal cross section diagram and full 2-line caption without header
- Fig. 3: `c_column_raster` — clean 3D multilayer inductor diagram with M1/M2/M3 labels and caption
- Fig. 4: `e_near_caption_drawing` — tight SRF plot and full 3-line caption without running header
- Fig. 5: `z_manual` — manual_clip with white-pad=12 covering full 3-line caption and excluding running header
- Fig. 6: `z_manual` — manual_clip with white-pad=12 covering full 3-line caption without bottom truncation
- Fig. 7: `c_column_raster` — clean Q-factor vs frequency plot and full 2-line caption
- Fig. 8: `z_manual` — manual_clip with white-pad=12 covering full 3-line caption without bottom truncation
