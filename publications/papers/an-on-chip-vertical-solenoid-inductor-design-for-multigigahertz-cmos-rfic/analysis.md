# An On-Chip Vertical Solenoid Inductor Design for Multigigahertz CMOS RFIC

## Bibliographic information

| Field | Value |
|-------|-------|
| Title | An On-Chip Vertical Solenoid Inductor Design for Multigigahertz CMOS RFIC |
| Authors | Hau-Yiu Tsui, Jack Lau |
| Affiliations | H.-Y. Tsui: Department of Electrical and Electronic Engineering, The Hong Kong University of Science and Technology (HKUST), Kowloon, Hong Kong (now with Supertex Ltd., Kowloon, Hong Kong); J. Lau: Department of Electrical and Electronic Engineering, HKUST, Kowloon, Hong Kong |
| Venue | IEEE Transactions on Microwave Theory and Techniques |
| Venue type | journal |
| Year | 2005 |
| Volume / issue / pages | Vol. 53, No. 6, pp. 1883–1890 (June 2005) |
| Paper DOI | [10.1109/TMTT.2005.848090](https://doi.org/10.1109/TMTT.2005.848090) |
| arXiv | Not applicable |
| URL | https://doi.org/10.1109/TMTT.2005.848090 |
| Keywords | CMOS analog integrated circuits, inductors, quality factor (QF) |
| Open access | No (IEEE Xplore subscription) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- **Problem:** Conventional planar spiral inductors in standard CMOS occupy large die area and suffer from low quality factor (QF) and low self-resonant frequency (SRF) due to conductive silicon substrate losses and inter-winding/substrate parasitics.
- **Method:** A vertical solenoid inductor built in standard CMOS by stacking one turn per metal layer across all $n$ available metal layers in series, combined with a two-parameter ($r$, $w$) LC-tank optimization methodology for either maximum tank impedance $R$ or maximum tank phase-noise QF ($Q_\phi$) under a tuning-range constraint.
- **Main result:** Fabricated in a standard $0.18\text{-}\mu\text{m}$ 6-metal-layer bulk CMOS process, a 4.8-nH vertical solenoid inductor without a patterned ground shield (PGS) achieves ~20% higher maximum $Q$, ~50% higher SRF, and ~80% area reduction (occupying 20% of the area) compared to a 4.1-nH planar spiral inductor with poly PGS, while reducing substrate noise coupling ($|S_{21}|$) by ~10 dB at 11 GHz (with n-well).
- **Why it matters:** The topology scales favorably with CMOS metal-layer count ($n$)—reducing area roughly as $n^4$ for fixed inductance (when $L \propto r$ and $L \propto n^2$) while improving $Q$, SRF, and self-shielding without extra micromachining steps or a poly PGS.

## Problem statement

Full integration of multigigahertz CMOS RFICs is limited by the poor quality factor (QF) and large silicon area of on-chip passive inductors. Unlike active MOSFETs whose gate lengths shrink with process scaling, conventional planar spiral inductors do not scale down in area, consuming expensive die space. Furthermore, the conductive silicon substrate induces eddy currents and capacitive coupling that degrade inductor QF and self-resonant frequency (SRF), while multi-turn planar spirals suffer from inner-turn magnetic-field-induced eddy currents (current crowding) and diminishing inductance contribution from inner turns.

## Motivation

Modern deep-submicrometer CMOS processes routinely provide increasing numbers of metal layers (e.g., 6 to 9+ layers) with taller top-metal stackups. Existing remedies for planar inductors—such as patterned ground shields (PGS) [4], hollow-coil layout optimization [5], on-chip transmission lines [9], [10], or micromachined suspended/etched-substrate inductors [6]–[8]—either add layout/modeling complexity and parasitic capacitance (lowering SRF), consume excessive area, or require non-standard post-processing steps that increase cost and hurt yield. A standard-CMOS inductor topology that directly exploits vertical metal-layer scaling ($n$) to shrink area, boost QF and SRF, and suppress substrate coupling without extra process steps is needed for 5-GHz-and-beyond RF amplifiers and VCOs.

## Prior art

- **Patterned ground shields (PGS) and layout optimization:** Yue and Wong [4] introduced poly PGS to block electric-field coupling to the lossy silicon substrate, at the cost of added parasitic capacitance (lower SRF) and layout complexity; Yim et al. [23] and Burghartz [22] further analyzed ground-shield trade-offs. Craninckx and Steyaert [5] optimized hollow planar spirals and recommended limiting turn counts to mitigate inner-coil eddy currents [20], [21].
- **Micromachining and transmission lines:** Suspended or bulk-micromachined inductors [6]–[8] reduce substrate parasitics via extra etching/MEMS steps; on-chip transmission lines [9], [10] target tens of GHz but remain area-prohibitive for low-cost CMOS.
- **Parallel-stacked and series-stacked 3-D inductors:** Parallel-connected multilevel spirals [11] reduce series resistance roughly proportional to $n$. Series-connected multilevel/stacked inductors [12]–[14] boost inductance as $n^2$ for fixed footprint, and horizontal solenoids [17], [18] use Cu-damascene or surface micromachining. However, miniature 3-D inductors like [14] lack self-shielding and suffer from low QF and low SRF, whereas horizontal solenoids require special processing and low-resistance vertical interconnects.
- **This work vs. prior art:** Builds on the authors' earlier RFIC 2003 conference report [16] by providing full analytical QF/tuning-range derivations, 2.5-D EM scaling predictions (6 to 10 layers), a 5.2-GHz LC-tank design methodology with contour plots and optimal geometry curves, and comprehensive $0.18\text{-}\mu\text{m}$ CMOS experimental characterization (including $Q$, $Q_\phi$, lumped-model extraction, $S_{21}$ substrate coupling, and radius scaling).

## Category of work

Primary: `circuit-design`  
Secondary: `circuit-theory`  
Note: Standard-CMOS 3-D vertical solenoid inductor layout, analytical LC-tank QF/tuning-range optimization, EM scaling study, and $0.18\text{-}\mu\text{m}$ 6-metal CMOS experimental characterization.

## Method / approach

### 1. Vertical Solenoid Topology and Scaling
- **Structure (Fig. 3):** All $n$ available metal layers are connected in series, with **exactly one turn per metal layer** directly overlapping vertically. Because every turn encloses the same area and there are no inner turns on a given layer, mutual inductance is maximized and inner-turn current-crowding eddy currents are avoided.
- **Scaling with metal-layer count $n$:** Connecting $n$ layers in series increases inductance as $n^2$ for a fixed coil size. Since inductance scales approximately linearly with coil radius $r$ ($L \propto r$ [15]), maintaining a fixed inductance allows the coil radius to shrink as $n^2$ and the occupied die area to scale down as $n^4$ (in the idealized $L \propto n^2 r$ limit). Smaller area reduces magnetic-field penetration into the conductive substrate and shortens total wire length (lowering DC resistance).
- **Distributed capacitance and high SRF (Fig. 5):** Modeling each single-turn coil as a small $RLC$ section ($L, R, C$) in series yields an equivalent first-order parallel tank with $L_{\text{eq}} = nL$, $R_{\text{eq}} = nR$, and $C_{\text{eq}} = C/n$. Thus, inter-metal overlapping capacitance is divided by $n$ in the equivalent model—and $C$ itself shrinks due to the smaller coil radius—pushing SRF higher.
- **Self-shielding and via resistance:** Each lower metal turn electrically shields the turns above it; the bottom turn (connected to AC ground or differential virtual ground) shields the entire inductor from the silicon substrate, eliminating the need for a poly PGS. To keep via resistance below $0.1\,\Omega$ (compared to $\sim 1\,\Omega$ per-turn metal resistance), at least 100 contact vias ($\sim 10\,\Omega$ each) are used per layer-to-layer transition.

### 2. Dual QF Definitions and LC-Tank Optimization
Two QF definitions are used based on the parallel $RLC$ equivalent circuit (Fig. 1):

1. **Conventional inductor QF ($Q$):**
$$Q = 2\pi \cdot \frac{\text{peak magnetic energy} - \text{peak electric energy}}{\text{energy loss in one oscillation cycle}} = \frac{-Y_I}{Y_R} = \frac{Z_I}{Z_R}$$
where $-Y_I = \frac{1}{\omega L} - \omega C$ and $Y_R = \frac{1}{R}$ (Eqs. (2)–(4)). $Q \to 0$ at the SRF ($\omega L = 1/\omega C$).

2. **Tank/phase-noise QF ($Q_\phi$):** When resonating with an external tuning capacitor $C_t$, parasitic capacitance $C$ forms part of $C_{\text{tank}} = C_t + C$, and $Q_\phi$ is extracted from phase slope at resonance [19]:
$$Q_\phi = 2\pi \cdot \frac{\text{peak magnetic energy}}{\text{energy loss in one oscillation cycle}} = \left.\frac{\omega_o}{2} \frac{d\phi}{d\omega}\right|_{\omega_o} = \frac{1}{2}\left(\frac{f}{Y_R}\frac{dY_I}{df} - \frac{Y_I}{Y_R}\right)$$
(Eqs. (5)–(6)).

3. **Tuning-range constraint (Eqs. (7)–(12)):** With $f_o = \frac{1}{2\pi\sqrt{L C_{\text{tank}}}}$ and $C_{\text{tank}} = C_t + C$, defining $\alpha = C_t / C_{\text{tank}}$ as the fraction of tank capacitance available for external tuning:
$$\frac{\Delta f_o}{f_o} = \frac{1}{2}\frac{\Delta C_{\text{tank}}}{C_{\text{tank}}} = \frac{\alpha}{2}\frac{\Delta C_t}{C_t}$$
For a varactor with $\Delta C_t / C_t = 70\%$, a tuning requirement of $\Delta f_o / f_o > 30\%$ mandates $\alpha > 85.7\%$, while $\Delta f_o / f_o > 15\%$ mandates $\alpha > 42.9\%$. Optimizing over the two remaining design parameters—coil internal radius $r$ and metal width $w$—via 2.5-D EM contour plots (Fig. 6) yields distinct optimal $(r, w)$ pairs for amplifier loads (maximize tank impedance $R$) versus VCO resonators (maximize $Q_\phi$).

## Experimental setup

- **Simulation:** 2.5-D EM simulation using HP ADS Momentum (Agilent Technologies, 2003). Inter-metal oxide thickness and relative permittivity were calibrated to $0.8\,\mu\text{m}$ and $\varepsilon_r = 3.9$, respectively, by matching the 6-turn simulation to fabricated measurements. Scaling simulations evaluated 4.8-nH solenoid inductors with $w = 14\,\mu\text{m}$ across 6, 8, and 10 metal layers, plus 5.2-GHz contour sweeps over $r \in [15, 80]\,\mu\text{m}$ and $w \in [5, 30]\,\mu\text{m}$ in a 6-metal process.
- **Fabrication:** Standard $0.18\text{-}\mu\text{m}$ 6-metal-layer bulk CMOS process, with vertical solenoid inductors and conventional planar spiral inductors fabricated on the same die.
- **Test structures:**
  - Inductance pairs compared: $4.8\text{-nH}$ solenoid vs. $4.1\text{-nH}$ planar spiral (footprint $108\,\mu\text{m}$ vs. $250\,\mu\text{m}$), and $2.8\text{-nH}$ solenoid vs. $2.4\text{-nH}$ planar spiral (footprint $80\,\mu\text{m}$ vs. $190\,\mu\text{m}$), plus $3.9\text{-nH}$ / $2.2\text{-nH}$ solenoid variants in Fig. 10.
  - Substrate isolation variants: either **poly PGS** (similar to [4]) or **n-well with substrate contacts** underneath each inductor.
  - Substrate noise coupling ($S_{21}$): measured without pad de-embedding between pairs of inductors (and floating probes) with $60\text{-}\mu\text{m}$ coil edge separation up to $15\text{ GHz}$.
  - Radius sweep: vertical solenoids with fixed $w = 14\,\mu\text{m}$ and internal radius $r_{\text{in}}$ swept up to $\sim 62\,\mu\text{m}$ (reaching $7.86\text{-nH}$).

## Results summary

- **Measured QF and SRF (Fig. 9, 6-metal $0.18\text{-}\mu\text{m}$ CMOS):**
  - Comparing the $4.8\text{-nH}$ solenoid (without poly PGS, i.e., n-well) to the $4.1\text{-nH}$ planar spiral (with poly PGS), the solenoid achieves **~20% higher maximum $Q$** ($\sim 7.3$ vs. $\sim 6.1$), **~50% higher SRF** ($\sim 12\text{ GHz}$ vs. $\sim 8\text{ GHz}$), and occupies only **20% of the die area** ($108\,\mu\text{m}$ vs. $250\,\mu\text{m}$ width).
  - Poly PGS substantially improves $Q_{\max}$ for planar spirals (from $\sim 4.5$ to $\sim 6.1$ for $4.1\text{ nH}$; $\sim 4.3$ to $\sim 5.5$ for $2.4\text{ nH}$), whereas for solenoids poly PGS yields negligible $Q$ improvement before $Q_{\max}$ while **reducing SRF** (e.g., from $\sim 12\text{ GHz}$ to $\sim 10.5\text{ GHz}$ for $4.8\text{ nH}$).
  - Similar trends hold for $2.8\text{-nH}$ solenoid vs. $2.4\text{-nH}$ spiral (Fig. 9(b)), where the $2.8\text{-nH}$ solenoid reaches $Q_{\max} \approx 8$ and SRF $\approx 18\text{ GHz}$ (n-well).
- **Extracted $Q_\phi$ (Fig. 10):** Solenoids achieve higher $Q_\phi$ than spirals (especially at high frequencies; $\sim 11$–$12$ vs. $\sim 7.5$ for $4.8/4.1\text{ nH}$, and $\sim 13$–$14$ vs. $\sim 6.5$ for $2.8/2.4\text{ nH}$), with virtually no difference between poly PGS and n-well solenoids.
- **Wideband lumped-model stability (Figs. 11–12):** With constant $C_s$, extracted $L_s$ of the vertical solenoid stays flat well beyond SRF (up to $25\text{ GHz}$), whereas planar spiral $L_s$ rolls off sharply near SRF.
- **Substrate noise isolation ($|S_{21}|$, Fig. 13):** Solenoid pairs show much lower substrate coupling than spiral pairs at $60\text{-}\mu\text{m}$ edge separation. N-well with substrate contacts absorbs substrate noise more effectively than poly PGS. At $11\text{ GHz}$, coupling between n-well solenoids is probe-limited ($\sim -55\text{ dB}$) and still $\sim 10\text{ dB}$ lower than n-well spirals ($\sim -45\text{ dB}$).
- **EM metal-layer scaling (Fig. 4):** Increasing from 6 to 10 metal layers for a $4.8\text{-nH}$ solenoid ($w = 14\,\mu\text{m}$) increases $Q_{\max}$ by **20%**, increases SRF by **56%**, and reduces area by **63%** (external radius shrinks from $54\,\mu\text{m}$ to $33\,\mu\text{m}$).
- **5.2-GHz LC-tank design example (Table I, Figs. 6–7):**
  - Maximizing tank impedance $R$ (amplifier load): optimal width stays $w \approx 10\,\mu\text{m}$ ($9.9\,\mu\text{m}$ at $\Delta f_o/f_o > 30\%$ giving $R = 1280\,\Omega, r = 40\,\mu\text{m}$; $9.4\,\mu\text{m}$ at $> 15\%$ giving $R = 3140\,\Omega, r = 78\,\mu\text{m}$, a **7.8-dB gain increase** for the same power).
  - Maximizing tank $Q_\phi$ (oscillator): optimal width is wider ($17\,\mu\text{m}$ at $> 30\%$ giving $Q_\phi = 8.32, r = 36\,\mu\text{m}$; $21.2\,\mu\text{m}$ at $> 15\%$ giving $Q_\phi = 10.04, r = 60\,\mu\text{m}$, enabling an expected **5-dB phase-noise reduction** in the current-limited regime).
- **Radius scaling (Fig. 14):** Measured $L$ increases roughly linearly with $r_{\text{in}}$ ($w = 14\,\mu\text{m}$), while SRF scales inversely with $L$; even a $7.86\text{-nH}$ solenoid ($r_{\text{in}} \approx 62\,\mu\text{m}$) remains usable at $5\text{ GHz}$ (SRF $\approx 7.5\text{ GHz}$).

## Contributions

- Proposes and experimentally validates a single-turn-per-layer vertical solenoid inductor in standard $0.18\text{-}\mu\text{m}$ 6-metal bulk CMOS that uses all $n$ metal layers in series to reduce area while simultaneously improving $Q$ and SRF.
- Explains and experimentally confirms the built-in self-shielding property of the vertical solenoid, showing that a poly PGS is unnecessary and actually degrades SRF without improving $Q$ or $Q_\phi$.
- Demonstrates favorable technology scaling (6 to 10 metal layers via 2.5-D EM simulation) and wideband lumped-element modeling stability (flat $L_s$ beyond SRF).
- Formulates a practical 2-parameter ($r, w$) LC-tank design methodology incorporating varactor tuning-range constraints ($\alpha = C_t / C_{\text{tank}}$) and contour plots for two distinct circuit goals: maximizing tank impedance $R$ (amplifiers) vs. maximizing $Q_\phi$ (oscillators).
- Characterizes substrate noise coupling ($S_{21}$) between adjacent inductors, showing $\sim 10\text{ dB}$ better isolation at $11\text{ GHz}$ than planar spirals.

## Innovations

- **One-turn-per-layer series vertical stacking:** Unlike planar spirals (which suffer inner-turn eddy currents and poor inner-turn area efficiency) and prior multi-turn stacked inductors, restricting each metal layer to a single overlapping turn eliminates same-layer inner-coil eddy currents and divides inter-layer capacitance by $n$ in the first-order distributed model ($C_{\text{eq}} = C/n$).
- **Self-shielding via AC-grounded bottom turn:** Using the bottom-most coil as an AC/virtual ground shield eliminates the extra parasitic capacitance and layout complexity of a poly PGS, turning a structural feature into an SRF and area advantage.
- **Analysis: Tuning-range-constrained $(r, w)$ Pareto selection:** Explicitly coupling varactor tuning range ($\Delta f_o / f_o$) to $\alpha = C_t / C_{\text{tank}}$ prevents designers from choosing artificially high-$Q_\phi$ or high-$R$ inductors whose self-capacitance leaves insufficient tuning headroom.

## Limitations and future work

- **Single-ended vs. differential / AC-ground requirement:** The self-shielding benefit assumes the bottom coil's output node is connected to AC ground or the virtual ground of a differential circuit; floating or high-swing bottom nodes would couple directly to the substrate.
- **Process and via-stack constraints:** Each layer-to-layer transition requires $\ge 100$ contact vias ($\sim 10\,\Omega$ per via) to keep via resistance below $0.1\,\Omega$, which constrains minimum metal width $w$ and layout density; lower metal layers in standard CMOS are typically thinner than top metals, increasing series resistance per turn.
- **Simplified parasitic assumptions in design example:** The 5.2-GHz LC-tank design example ignores external interconnect and transistor parasitic capacitances, which in real circuits further reduce available $\alpha$.
- **Un-deembedded $S_{21}$ measurements:** Substrate coupling measurements were performed without pad de-embedding and hit the floating-probe coupling floor around $11\text{ GHz}$ ($\sim -55\text{ dB}$).
- **Circular coil assumption:** The conclusion recommends circular coils over square coils, but notes this depends on layout-tool and foundry design-rule support.

## Research opportunity

<!-- Agent synthesis: gaps from prior art, gaps from this paper, concrete follow-on ideas for our lab -->

- **Differential / center-tapped vertical solenoid topologies:** Extending the single-ended/virtual-ground vertical solenoid to symmetric differential or transformer-coupled vertical solenoids, where the symmetry plane naturally sits at AC ground and enables baluns or coupled-resonator VCOs.
- **Modern advanced-node (FinFET / mmWave) metal-stack modeling:** Re-evaluating the $C/n$ and $n^4$ scaling laws in modern 10–15 metal-layer processes with non-uniform metal thicknesses, ultra-thin lower layers, and dummy-fill DRC rules, where lower-layer resistance and skin/proximity effects may shift the optimal layer count $n_{\text{opt}} < n_{\text{max}}$.
- **EM-calibrated compact behavioral models:** Developing scalable analytical/ML surrogate models for $(r, w, n) \to (L, R(f), C)$ that include transistor/routing parasitics directly in the $\alpha$-constrained tank optimizer.
- **Pad-de-embedded substrate coupling at >10 GHz:** Designing de-embedded or on-chip active-sensor test structures to measure true solenoid-to-solenoid substrate coupling below the $-55\text{ dB}$ probe floor.

## Pros and cons

<!-- Agent assessment — not author claims. Distinct from Contributions and Limitations. -->

### Pros

- Standard bulk CMOS compatible ($0.18\text{-}\mu\text{m}$ 6-metal) with zero extra micromachining or post-processing steps, backed by fabricated silicon measurements rather than simulation alone.
- Clean, physically intuitive two-parameter ($r, w$) design space with concrete contour plots and actionable design rules for both LNAs/amplifiers and VCOs.
- Evaluates both $Q$ and $Q_\phi$ alongside tuning-range constraints ($\alpha$), avoiding misleading $Q$ comparisons near SRF.
- Demonstrates dramatic simultaneous gains in area ($5\times$ smaller), $Q_{\max}$ ($+20\%$), SRF ($+50\%$), wideband modelability, and substrate isolation ($-10\text{ dB}$ at $11\text{ GHz}$).

### Cons

- **Analysis:** Does not quantify the impact of thinner lower metal layers (e.g., M1–M4 vs. thick top metal M6) on series resistance $R_s(f)$ or compare against a thick-top-metal-only planar spiral with optimized hollow core.
- **Analysis:** The $n^4$ area-scaling claim in Section I assumes idealized $L \propto n^2 r$ without accounting for finite metal thickness, via array resistance, or inter-layer dielectric thickness variations across process nodes.
- **Analysis:** $S_{21}$ measurements are not pad-de-embedded and hit the probe-to-probe coupling floor at $11\text{ GHz}$, obscuring the true isolation limit of the n-well solenoid pair.
- **Analysis:** Table I and Fig. 6 are simulation-only for a single frequency ($5.2\text{ GHz}$) and ignore transistor/wiring parasitics.

## Benchmarks and tables

### Table I: Optimal Inductor Geometry for Different Design Specifications, $f_o = 5.2\text{ GHz}$

Source page 5.  
Image: [table_i.png](./tables/table_i.png) (image-only table in PDF; manually transcribed from PNG).

| Specification | Maximize tank impedance ($R$) | Maximize tank QF ($Q_\phi$) |
|---|---|---|
| $\frac{\Delta f_o}{f_o} > 30\%$ or $\alpha > 85.7\%$ | $r = 40\,\mu\text{m}$, $w = 9.9\,\mu\text{m}$<br>$R = 1280\,\Omega$<br>$L = 5.05\text{ nH}$, $C_t = 159\text{ fF}$ | $r = 36\,\mu\text{m}$, $w = 17\,\mu\text{m}$<br>$Q_\phi = 8.32$<br>$L = 4.22\text{ nH}$, $C_t = 190\text{ fF}$ |
| $\frac{\Delta f_o}{f_o} > 15\%$ or $\alpha > 42.9\%$ | $r = 78\,\mu\text{m}$, $w = 9.4\,\mu\text{m}$<br>$R = 3140\,\Omega$<br>$L = 11.5\text{ nH}$, $C_t = 34.5\text{ fF}$ | $r = 60\,\mu\text{m}$, $w = 21.2\,\mu\text{m}$<br>$Q_\phi = 10.04$<br>$L = 7.55\text{ nH}$, $C_t = 54\text{ fF}$ |

## Figures

### Figure 1: Equivalent parallel RLC circuit for an inductor. External tuning capacitor $C_t$ can be added in parallel to change the resonant frequency of the $LC$ tank.

![Figure 1](./figures/figure_01.png)

*Page 2. Interpretation: Parallel $R$-$L$-$C$ inductor model in shunt with external tuning capacitor $C_t$, defining the tank capacitance $C_{\text{tank}} = C_t + C$ and port admittance $Y$ / impedance $Z$ used for $Q$ and $Q_\phi$.*

### Figure 2: Cross-sectional view of the conventional planar spiral inductor.

![Figure 2](./figures/figure_02.png)

*Page 2. Interpretation: Multi-turn ($m$ turns) planar spiral on a top metal layer at height $h$ above ground, illustrating parasitic capacitances to the lossy silicon substrate and magnetic flux penetrating downward.*

### Figure 3: Cross-sectional view of the vertical solenoid inductor.

![Figure 3](./figures/figure_03.png)

*Page 3. Interpretation: $n$-layer stacked vertical solenoid with one turn per metal layer connected in series; the bottom turn shields upper turns from the substrate, while vertical stacking reduces lateral footprint.*

### Figure 4: Simulated QF of 4.8-nH solenoid inductors with a different number of metal layers using EM simulation.

![Figure 4](./figures/figure_04.png)

*Page 3. Interpretation: HP ADS Momentum 2.5-D EM simulation ($w = 14\,\mu\text{m}$) comparing 6, 8, and 10 metal layers for $L = 4.8\text{ nH}$; going from 6 to 10 layers increases $Q_{\max}$ by 20% (~10 to ~12), SRF by 56% (~12.5 GHz to ~19.5 GHz), and shrinks external radius from $54\,\mu\text{m}$ to $33\,\mu\text{m}$ (-63% area).*

### Figure 5: Single-turn stacked inductor distributed model and simplified first-order model.

![Figure 5](./figures/figure_05.png)

*Page 3. Interpretation: Series stack of $n$ identical single-turn $RLC$ sections reduces to $nL$, $nR$, and $C/n$ in the first-order equivalent, explaining why SRF increases as $n$ grows and coil radius shrinks.*

### Figure 6: Contour plot of (a) impedance and (b) QF of the $LC$ tank using solenoid inductors resonating at 5.2 GHz with different metal width and coil radius.

![Figure 6](./figures/figure_06.png)

*Page 4. Interpretation: 2-D contour maps over internal radius $r$ ($15\text{–}80\,\mu\text{m}$) and width $w$ ($5\text{–}30\,\mu\text{m}$) with dashed tuning-headroom boundaries ($\alpha > 85.7\%$ and $\alpha > 42.9\%$); optimal impedance points sit near $w \approx 10\,\mu\text{m}$, whereas optimal $Q_\phi$ points sit at wider $w$ ($17\text{–}21.2\,\mu\text{m}$).*

### Figure 7: Optimal inductor geometries for the maximum $LC$-tank impedance and maximum $LC$-tank QF at 5.2 GHz under the constraint of a fixed percentage of total tank capacitance available to the external tuning capacitor.

![Figure 7](./figures/figure_07.png)

*Page 5. Interpretation: Design-guideline trajectories in $(r, w)$ space: maximum tank impedance stays flat around $w \approx 10\,\mu\text{m}$ across $r = 35\text{–}80\,\mu\text{m}$, while maximum tank $Q_\phi$ increases linearly from $w \approx 16\,\mu\text{m}$ at $r = 30\,\mu\text{m}$ to $w \approx 22\,\mu\text{m}$ at $r = 65\,\mu\text{m}$.*

### Figure 8: Die photographs of (top) vertical solenoid inductors and (bottom) planar spiral inductors with poly PGS.

![Figure 8](./figures/figure_08.png)

*Page 5. Interpretation: $0.18\text{-}\mu\text{m}$ 6-metal CMOS die photo showing GSG test pads and inductors: 4.8-nH ($108\,\mu\text{m}$) and 2.8-nH ($80\,\mu\text{m}$) vertical solenoids vs. 4.1-nH ($250\,\mu\text{m}$) and 2.4-nH ($190\,\mu\text{m}$) planar spirals.*

### Figure 9: Measured QFs of solenoid inductors and spiral inductors.

![Figure 9](./figures/figure_09.png)

*Page 5. Interpretation: Measured $Q = \text{Imag}(Z)/\text{Real}(Z)$ for (a) 4.8-nH solenoid vs. 4.1-nH spiral and (b) 2.8-nH solenoid vs. 2.4-nH spiral with poly PGS or n-well; poly PGS boosts spiral $Q_{\max}$ but not solenoid $Q_{\max}$, while lowering SRF for both.*

### Figure 10: QF ($Q_\phi$) of the inductor extracted from the measurement results using (6).

![Figure 10](./figures/figure_10.png)

*Page 6. Interpretation: Extracted $Q_\phi$ for (a) 4.8/3.9-nH solenoids vs. 4.1-nH spirals and (b) 2.8/2.2-nH solenoids vs. 2.4-nH spirals; solenoids outperform spirals at high frequencies and show negligible difference between poly PGS and n-well.*

### Figure 11: Simple lumped-circuit model for an on-chip inductor with frequency-dependent $R_s$.

![Figure 11](./figures/figure_11.png)

*Page 6. Interpretation: Three-element model with frequency-independent series inductance $L_s$ and shunt capacitance $C_s$, plus frequency-dependent series resistance $R_s(f)$.*

### Figure 12: Extracted inductance $L_s$ when $C_s$ is constant.

![Figure 12](./figures/figure_12.png)

*Page 6. Interpretation: Extracted $L_s$ up to 25 GHz; vertical solenoids (4.8 nH and 2.8 nH) maintain flat inductance well beyond SRF, whereas planar spirals (4.1 nH and 2.4 nH) roll off sharply near SRF.*

### Figure 13: Magnitude of $S_{21}$ without pad deembedding for different inductor pairs and floating probes.

![Figure 13](./figures/figure_13.png)

*Page 6. Interpretation: Substrate coupling $|S_{21}|$ at $60\text{-}\mu\text{m}$ edge separation up to 15 GHz; n-well solenoids achieve the lowest coupling, hitting the floating-probe floor ($\sim -55\text{ dB}$) at 11 GHz ($\sim 10\text{ dB}$ below n-well spirals).*

### Figure 14: Measured inductance and SRF against the inductor coil radius of vertical solenoid inductors ($w = 14\,\mu\text{m}$).

![Figure 14](./figures/figure_14.png)

*Page 7. Interpretation: Measured $L$ scales roughly linearly with internal coil radius $r_{\text{in}}$ (up to $7.86\text{ nH}$ at $r_{\text{in}} \approx 62\,\mu\text{m}$), while SRF scales inversely with $L$ (staying above $\sim 7.5\text{ GHz}$, usable for 5-GHz designs).*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported (HP ADS Momentum 2003 used for EM simulations) |
| Data | Not reported |
| Supplement | Not reported |

## References

1. T. H. Lee and S. S. Wong, "CMOS RF integrated circuits at 5 GHz and beyond," *Proc. IEEE*, vol. 88, no. 10, pp. 1560–1571, Oct. 2000 DOI: [10.1109/5.888995](https://doi.org/10.1109/5.888995) `[resolved]`
2. J. N. Burghartz, M. Hargrove, C. S. Webster, R. A. Groves, M. Keene, K. A. Jenkins, R. Logan, and E. Nowak, "RF potential of a 0.18-μm CMOS logic device technology," *IEEE Trans. Electron Devices*, vol. 47, no. 4, pp. 864–870, Apr. 2000 DOI: [10.1109/16.831006](https://doi.org/10.1109/16.831006) `[resolved]`
3. L. F. Tiemeijer, H. M. J. Boots, R. J. Havens, A. J. Scholten, P. H. W. de Vreede, P. H. Woerlee, A. Heringa, and D. B. M. Klaassen, "A record high 150 GHz $f_{\max}$ realized at 0.18 μm gate length in an industrial RF-CMOS technology," in *IEEE Int. Electron Devices Meeting*, Dec. 2001, pp. 10.4.1–10.4.4 DOI: not found `[error]`
4. C. P. Yue and S. S. Wong, "On-chip spiral inductors with patterned ground shields for Si-based RF IC's," *IEEE J. Solid-State Circuits*, vol. 33, no. 5, pp. 743–752, May 1998 DOI: not found `[error]`
5. J. Craninckx and M. Steyaert, "A 1.8-GHz low-phase-noise CMOS VCO using optimized hollow spiral inductors," *IEEE J. Solid-State Circuits*, vol. 32, no. 5, pp. 736–744, May 1997 DOI: [10.1109/4.568844](https://doi.org/10.1109/4.568844) `[resolved]`
6. J. Y.-C. Chang, A. A. Abidi, and M. Gaitan, "Large suspended inductors on silicon and their use in a 2-μm CMOS RF amplifier," *IEEE Electron Device Lett.*, vol. 14, no. 5, pp. 246–248, May 1993 DOI: [10.1109/55.215182](https://doi.org/10.1109/55.215182) `[resolved]`
7. H. Lakdawala, X. Zhu, H. Luo, S. Santhanam, L. R. Carley, and G. K. Fedder, "Micromachined high-Q inductors in a 0.18-μm copper interconnect low-k dielectric CMOS process," *IEEE J. Solid-State Circuits*, vol. 37, no. 3, pp. 394–403, Mar. 2002 DOI: [10.1109/4.987092](https://doi.org/10.1109/4.987092) `[resolved]`
8. N. P. Pham, P. M. Sarro, K. T. Ng, and J. N. Burghartz, "IC-compatible two-level bulk micromachining process module for RF silicon technology," *IEEE Trans. Electron Devices*, vol. 48, no. 8, pp. 1756–1764, Aug. 2001 DOI: [10.1109/16.936704](https://doi.org/10.1109/16.936704) `[resolved]`
9. B. Kleveland, T. H. Lee, and S. S. Wong, "50-GHz interconnect design in standard silicon technology," in *IEEE MTT-S Int. Microwave Symp. Dig.*, Jun. 1998, pp. 1913–1916 DOI: [10.1109/mwsym.1998.700873](https://doi.org/10.1109/mwsym.1998.700873) `[resolved]`
10. B. Kleveland, C. H. Diaz, D. Vock, L. Madden, T. H. Lee, and S. S. Wong, "Monolithic CMOS distributed amplifier and oscillator," in *IEEE Int. Solid-State Circuits Conf. Tech. Dig.*, Feb. 1999, pp. 70–71 DOI: [10.1109/isscc.1999.759106](https://doi.org/10.1109/isscc.1999.759106) `[resolved]`
11. J. N. Burghartz, M. Soyuer, K. A. Jenkins, and M. D. Hulvey, "High-Q inductors in standard silicon interconnect technology and its application to an integrated RF power amplifier," in *IEEE Int. Electron Devices Meeting*, Dec. 1995, pp. 1015–1018 DOI: not found `[error]`
12. J. Burghartz, K. Jenkins, and M. Soyuer, "Multilevel-spiral inductors using VLSI interconnect technology," *IEEE Electron Device Lett.*, vol. 17, no. 9, pp. 428–430, Sep. 1996 DOI: not found `[error]`
13. A. Zolfaghari, A. Chan, and B. Razavi, "Stacked inductors and transformers in CMOS technology," *IEEE J. Solid-State Circuits*, vol. 36, no. 4, pp. 620–628, Apr. 2001 DOI: [10.1109/4.913740](https://doi.org/10.1109/4.913740) `[resolved]`
14. C.-C. Tang, C.-H. Wu, and S.-I. Liu, "Miniature 3-D inductors in standard CMOS process," *IEEE J. Solid-State Circuits*, vol. 37, no. 4, pp. 471–480, Apr. 2002 DOI: not found `[error]`
15. S. Ramo, J. R. Whinnery, and T. V. Duzer, *Fields and Waves in Communication Electronics*. New York: Wiley, 1984, pp. 191–191 DOI: not found `[error]`
16. H. Y. Tsui and J. Lau, "Experimental results and die area efficient self-shielded on-chip vertical solenoid inductors for multiGHz CMOS RFIC," in *IEEE Radio Frequency Integrated Circuits Symp.*, Jun. 2003, pp. 243–246 DOI: not found `[error]`
17. D. C. Edelstein and J. N. Burghartz, "Spiral and solenoidal inductor structures on silicon using Cu–damascene interconnects," in *Proc. IEEE Int. Interconnect Technology Conf.*, Jun. 1998, pp. 18–20 DOI: [10.1109/iitc.1998.704740](https://doi.org/10.1109/iitc.1998.704740) `[resolved]`
18. J.-B. Yoon, B.-K. Kim, C.-H. Han, E. Yoon, and C.-K. Kim, "Surface micromachined solenoid on-Si and on-glass inductors for RF applications," *IEEE Electron Device Lett.*, vol. 20, no. 9, pp. 487–489, Sep. 1999 DOI: not found `[error]`
19. A. M. Niknejad and R. G. Meyer, "Analysis, design, and optimization of spiral inductors and transformers for Si RF ICs," *IEEE J. Solid-State Circuits*, vol. 33, no. 10, pp. 1470–1481, Oct. 1998 DOI: not found `[error]`
20. H.-S. Tsai, J. Lin, R. C. Frye, K. L. Tai, M. Y. Lau, D. Kossives, F. Hrycenko, and Y.-K. Chen, "Investigation of current crowding effect on spiral inductors," in *IEEE MTT-S Wireless Applications Technologies Symp. Dig.*, Feb. 1997, pp. 139–142 DOI: not found `[error]`
21. W. B. Kuhn and N. M. Ibrahim, "Analysis of current crowding effects in multiturn spiral inductors," *IEEE Trans. Microw. Theory Tech.*, vol. 49, no. 1, pp. 31–38, Jan. 2001 DOI: [10.1109/22.899959](https://doi.org/10.1109/22.899959) `[resolved]`
22. J. N. Burghartz, "Progress in RF inductors on silicon—Understanding substrate losses," in *IEEE Int. Electron Devices Meeting*, Dec. 1998, pp. 523–526 DOI: not found `[error]`
23. S.-M. Yim, T. Chen, and K. O, "The effects of a ground shield on the characteristics and performance of spiral inductors," *IEEE J. Solid-State Circuits*, vol. 37, no. 2, pp. 237–244, Feb. 2002 DOI: [10.1109/4.982430](https://doi.org/10.1109/4.982430) `[resolved]`
## Extraction notes

- Pass 0: scaffold; extract figures/tables; `audit_manifest.json` generated
- Pass 0.5: `verify_caption_crops.py` passed (exit 0)
- Pass 1: initial draft (UTF-8) covering all 19 sections, Table I transcribed from `table_i.png`, 14 figures, 23 references

### Pass 2 audit log:

- Page 1: Verified title, authors (Hau-Yiu Tsui, Jack Lau), affiliations (HKUST; Tsui now at Supertex Ltd.), IEEE TMTT Vol. 53 No. 6 June 2005 pp. 1883–1890, DOI `10.1109/TMTT.2005.848090`, Abstract, Index Terms, and Section I scaling relations ($n^2$ inductance, $n^4$ area).
- Page 2: Verified Figs. 1–2 and Section II Eqs. (1)–(6) ($Q$ and $Q_\phi$ definitions) plus start of Section III (planar spiral inner-turn eddy current limitation).
- Page 3: Verified Figs. 3–5, HP ADS Momentum 2003 simulation parameters ($\varepsilon_r = 3.9$, $0.8\text{-}\mu\text{m}$ oxide, $w = 14\,\mu\text{m}$, 6 vs. 10 layers: +20% $Q_{\max}$, +56% SRF, -63% area), and distributed $C/n$ model.
- Page 4: Verified self-shielding discussion, $\ge 100$ contact vias ($< 0.1\,\Omega$ via resistance), Section IV Eqs. (7)–(12) ($\alpha = C_t/C_{\text{tank}}$), and Fig. 6 contour plots at 5.2 GHz.
- Page 5: Verified Table I (transcribed from `table_i.png`), Fig. 7, Fig. 8 die photos, Fig. 9 measured $Q$, and $0.18\text{-}\mu\text{m}$ 6-metal CMOS experimental details.
- Page 6: Verified Figs. 10–13 ($Q_\phi$, lumped $L_s$-$C_s$-$R_s(f)$ model, flat $L_s$ beyond SRF, and un-deembedded $|S_{21}|$ at $60\text{-}\mu\text{m}$ spacing).
- Page 7: Verified Fig. 14 ($w = 14\,\mu\text{m}$, $L$ vs. $r_{\text{in}}$ up to $7.86\text{ nH}$), Section VI design rules, and all 23 bibliography entries.
- Page 8: Verified author biographies (Hau-Yiu Tsui, Jack Lau); no additional figures, tables, or technical claims.

### Pass 3 accuracy audit:

- Verified:
  - Title, author order and affiliations (`Hau-Yiu Tsui`, `Jack Lau`, HKUST / Supertex Ltd.), venue (`IEEE Transactions on Microwave Theory and Techniques`, Vol. 53, No. 6, June 2005, pp. 1883–1890), and paper DOI (`10.1109/TMTT.2005.848090`) match Page 1.
  - Equations (1)–(6) ($Q$ and $Q_\phi$) and Eqs. (7)–(12) ($\alpha = C_t / C_{\text{tank}}$ and tuning range) match Pages 2 and 4.
  - Table I (`table_i.png`, image-only in PDF) verified cell-by-cell against PNG: $f_o = 5.2\text{ GHz}$; $\Delta f_o / f_o > 30\%$ ($\alpha > 85.7\%$) $\to$ max $R$: $r = 40\,\mu\text{m}, w = 9.9\,\mu\text{m}, R = 1280\,\Omega, L = 5.05\text{ nH}, C_t = 159\text{ fF}$; max $Q_\phi$: $r = 36\,\mu\text{m}, w = 17\,\mu\text{m}, Q_\phi = 8.32, L = 4.22\text{ nH}, C_t = 190\text{ fF}$; $\Delta f_o / f_o > 15\%$ ($\alpha > 42.9\%$) $\to$ max $R$: $r = 78\,\mu\text{m}, w = 9.4\,\mu\text{m}, R = 3140\,\Omega, L = 11.5\text{ nH}, C_t = 34.5\text{ fF}$; max $Q_\phi$: $r = 60\,\mu\text{m}, w = 21.2\,\mu\text{m}, Q_\phi = 10.04, L = 7.55\text{ nH}, C_t = 54\text{ fF}$.
  - All 14 figure PNGs (`figure_01.png`–`figure_14.png`) visually inspected against PDF pages 2–7: captions, axes, legends, and annotations match with zero neighbor bleed.
- Corrected:
  - Transcribed Table I manually from `tables/table_i.png` (`verify_table_extraction.py` skipped due to `image_only` extraction).
  - Confirmed all 14 figure selections in `figures_manifest.json` via `select_figure.py`.

### Pass 3: Figure selection

All 14 figures visually reviewed and confirmed via `select_figure.py`:

- Fig. 1: `z_manual` — manual_clip with white-pad 12 includes full 3-line caption and RLC schematic
- Fig. 2: `c_column_raster` — clean single-column cross-section and caption with no neighbor bleed
- Fig. 3: `e_near_caption_drawing` — clean top edge below running header without header bleed
- Fig. 4: `c_column_raster` — complete simulated QF curves, legend, axes, and 4-line caption
- Fig. 5: `e_near_caption_drawing` — clean top edge below running header without header bleed
- Fig. 6: `c_column_raster` — complete (a) impedance and (b) QF contour plots with 4-line caption
- Fig. 7: `c_column_raster` — complete optimal geometry plot and 3-line caption below Table I
- Fig. 8: `e_near_caption_drawing` — clean top edge below running header without header bleed
- Fig. 9: `c_column_raster` — complete (a) and (b) measured QF plots with 4-line caption
- Fig. 10: `c_column_raster` — complete (a) and (b) extracted $Q_\phi$ plots with 3-line caption
- Fig. 11: `c_column_raster` — complete lumped-circuit model and 2-line caption
- Fig. 12: `z_manual` — manual_clip with white-pad 12 includes full 2-line caption and $L_s$ plot
- Fig. 13: `z_manual` — manual_clip with white-pad 12 includes full 5-line caption and $S_{21}$ plot
- Fig. 14: `e_near_caption_drawing` — clean top edge below running header without header bleed
