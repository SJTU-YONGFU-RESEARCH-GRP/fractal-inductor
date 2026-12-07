# On-Chip Spiral Inductors with Patterned Ground Shields for Si-Based RF IC's

## Bibliographic information

| Field | Value |
|-------|-------|
| Authors | C. Patrick Yue, Student Member, IEEE; S. Simon Wong, Senior Member, IEEE |
| Affiliations | Center for Integrated Systems, Stanford University, Stanford, CA 94305 USA |
| Venue | IEEE Journal of Solid-State Circuits |
| Venue type | journal |
| Year | 1998 |
| Volume / issue / pages | Vol. 33, No. 5, pp. 743–752 (May 1998) |
| Paper DOI | [10.1109/4.668989](https://doi.org/10.1109/4.668989) |
| arXiv | Not applicable |
| URL | [https://doi.org/10.1109/4.668989](https://doi.org/10.1109/4.668989) |
| Keywords | Inductor, inductor model, patterned ground shield, quality factor, self-resonance, substrate loss, substrate noise coupling |
| Open access | No (IEEE copyright; Publisher Item Identifier S 0018-9200(98)02230-6) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- Standard silicon substrates degrade on-chip spiral inductor quality factor ($Q$) at gigahertz frequencies via conductive substrate ohmic losses and act as a medium for inter-inductor noise coupling.
- Inserting a **patterned ground shield (PGS)**—specifically a doped polysilicon shield patterned with narrow orthogonal slots—between the spiral and the silicon substrate terminates electric fields before they penetrate the substrate while breaking image (loop) current paths.
- Measured 8-nH (7-turn, 300 $\mu$m outer dimension) spirals on 10–20 $\Omega\cdot\text{cm}$ bulk silicon show that a polysilicon PGS increases inductor $Q$ by 10–33% over 1–2 GHz (reaching 6.76 vs. 5.08 at 2 GHz, +33%), nearly doubles the $Q_{\text{tank}}$ of a 2-GHz $LC$ tank from 6.0 to 10.2, and improves adjacent-inductor isolation ($|S_{21}|$) by up to 25 dB.
- Unlike high-resistivity silicon or post-process substrate etching, the PGS uses standard IC layers (gate/emitter polysilicon and top-metal ground strapping) with zero extra process steps, trading a higher frequency-invariant parasitic capacitance $C_p$ (and lower self-resonant frequency, 3.6 vs. 6.8 GHz) for near-elimination of substrate loss.

## Problem statement

On-chip planar spiral inductors on standard semiconducting silicon substrates suffer severe high-frequency $Q$ degradation due to electric-field penetration into the lossy substrate, which induces conduction currents and ohmic dissipation. At the same time, large spiral inductors act as both sources and receptors of substrate-coupled noise at gigahertz frequencies, and substrate dispersion makes parasitic modeling difficult. Existing mitigations either require non-standard high-resistivity substrates or post-fabrication silicon etching, both of which increase cost or degrade mechanical reliability and packaging yield.

## Motivation

The rapid growth of silicon-based RF integrated circuits (RF IC's) for wireless personal communications demands integrated passive inductors with high $Q$, predictable models, and strong isolation on low-cost standard CMOS or bipolar processes. Because an on-chip inductor occupies large die area and sits close to sensitive RF nodes, decoupling it from the silicon substrate without adding process complexity directly improves transceiver noise figure, oscillator phase noise ($LC$ tank $Q$), and multi-block integration density.

## Prior art

The paper positions its patterned ground shield against two main families of prior substrate-mitigation approaches:

1. **Substrate-open approaches (eliminating substrate conductivity):**
   - **High-resistivity silicon substrates:** Ashby *et al.* [4] used 150–200 $\Omega\cdot\text{cm}$ silicon to mimic semi-insulating GaAs substrates, which is unavailable in most standard silicon processes.
   - **Micromachined substrate etching:** Chang *et al.* [5] etched a pit under the spiral to suspend the inductor in air, removing substrate loss and capacitance, but at the expense of extra process steps, lower packaging yield, and long-term mechanical reliability concerns.
2. **Solid conductive ground shields:**
   - Rofougaran *et al.* [11] shielded metal-2 bond pads with metal-1 ground shields to improve LNA input matching in CMOS.
   - Tsukahara *et al.* [12] used polysilicon ground shields beneath MIM capacitors in a bipolar process and achieved 30 dB reduction in substrate crosstalk at 1 GHz.
   - However, placing an unpatterned solid ground shield under a spiral inductor induces opposing image (loop) currents via Lenz's law, creating negative mutual coupling that lowers inductance $L_s$ and adds reflected resistance.
3. **Physical modeling & extraction baselines:**
   - Yue *et al.* [2] established the lumped physical model of silicon spiral inductors (Fig. 1) and two-port parasitic extraction method; Greenhouse [7] provides spiral inductance formulas; Ho and Mullick [9] and Hasegawa *et al.* [10] modeled Si–$\text{SiO}_2$ substrate parasitics; Wheeler [14] treated skin-effect resistance.

## Category of work

Primary: `circuit-design`  
Secondary: `circuit-theory`  
Note: On-chip RF spiral inductor physical modeling, patterned ground shield layout guidelines, and experimental $Q$ / $LC$-tank / substrate-isolation characterization on bulk silicon.

## Method / approach

### 1. Inductor vs. $LC$ Tank Quality Factor Definitions

Starting from the fundamental definition of quality factor (Booker [6]),

$$Q = 2\pi \cdot \frac{\text{energy stored}}{\text{energy loss in one oscillation cycle}} \tag{1}$$

the authors distinguish a standalone inductor from a resonant $LC$ tank using a parallel $RLC$ prototype with peak terminal voltage $V_0$:

$$E_{\text{peak magnetic}} = \frac{V_0^2}{2\omega^2 L}, \quad E_{\text{peak electric}} = \frac{V_0^2 C}{2}, \quad E_{\text{loss in one oscillation cycle}} = \frac{2\pi}{\omega} \cdot \frac{V_0^2}{2R} \tag{2-4}$$

$$E_{\text{average magnetic}} = \frac{V_0^2}{4\omega^2 L}, \quad E_{\text{average electric}} = \frac{V_0^2 C}{4}, \quad \omega_0 = \frac{1}{\sqrt{LC}} \tag{5-7}$$

For a standalone inductor, electric energy stored in parasitic capacitance is counterproductive, so only net magnetic energy counts:

$$Q_{\text{inductor}} = 2\pi \cdot \frac{\text{peak magnetic energy} - \text{peak electric energy}}{\text{energy loss in one oscillation cycle}} = \frac{R}{\omega L} \cdot \left[1 - \left(\frac{\omega}{\omega_0}\right)^2\right] \tag{8}$$

For an $LC$ tank evaluated at $\omega = \omega_0$, parasitic capacitance is absorbed into the tank capacitance and total stored energy is constant:

$$Q_{\text{tank}} = 2\pi \cdot \left.\frac{\text{average magnetic energy} + \text{average electric energy}}{\text{energy loss in one oscillation cycle}}\right|_{\omega=\omega_0} = \frac{R}{\omega_0 L} = \omega_0 R C = \frac{R}{\sqrt{L/C}} \tag{9}$$

### 2. Lumped Physical Substrate Model and Loss Factorization

In the one-port grounded-substrate model (Fig. 1), the series branch has spiral inductance $L_s$, frequency-dependent series resistance $R_s$ (skin + eddy-current effects), and overlap feedforward capacitance $C_s$ (spiral-to-underpass overlap, neglecting nearly equipotential inter-turn fringing). The shunt branch consists of oxide capacitance $C_{\text{ox}}$, silicon substrate capacitance $C_{\text{Si}}$, and substrate resistance $R_{\text{Si}}$. Substituting the $C_{\text{ox}}$–$C_{\text{Si}}$–$R_{\text{Si}}$ network with frequency-dependent parallel elements $R_p$ and $C_p$ (Fig. 2) yields:

$$E_{\text{peak magnetic}} = \frac{V_0^2 L_s}{2 \cdot [(\omega L_s)^2 + R_s^2]} \tag{10}$$

$$E_{\text{peak electric}} = \frac{V_0^2 (C_s + C_p)}{2} \tag{11}$$

$$E_{\text{loss in one oscillation cycle}} = \frac{2\pi}{\omega} \cdot \frac{V_0^2}{2} \cdot \left[\frac{1}{R_p} + \frac{R_s}{(\omega L_s)^2 + R_s^2}\right] \tag{12}$$

where

$$R_p = \frac{1}{\omega^2 C_{\text{ox}}^2 R_{\text{Si}}} + \frac{R_{\text{Si}}(C_{\text{ox}} + C_{\text{Si}})^2}{C_{\text{ox}}^2} \tag{13}$$

$$C_p = C_{\text{ox}} \cdot \frac{1 + \omega^2(C_{\text{ox}} + C_{\text{Si}})C_{\text{Si}} R_{\text{Si}}^2}{1 + \omega^2(C_{\text{ox}} + C_{\text{Si}})^2 R_{\text{Si}}^2} \tag{14}$$

Substituting (10)–(12) into (8) factors inductor $Q$ into three interpretable terms:

$$Q = \frac{\omega L_s}{R_s} \cdot \frac{R_p}{R_p + [(\omega L_s / R_s)^2 + 1] R_s} \cdot \left[1 - \frac{R_s^2(C_s + C_p)}{L_s} - \omega^2 L_s (C_s + C_p)\right] = \frac{\omega L_s}{R_s} \cdot (\text{substrate loss factor}) \cdot (\text{self-resonance factor}) \tag{15}$$

From (13) and (15), substrate loss vanishes ($R_p \to \infty$, substrate loss factor $\to 1$) as $R_{\text{Si}} \to \infty$ (open substrate) **or** $R_{\text{Si}} \to 0$ (shorted substrate via a ground shield).

### 3. Solid Ground Shield Drawback & Transformer Model

Modeling the spiral (primary $L_1, R_1$) and a solid ground shield (secondary $L_2, R_2$) with mutual inductance $M$ (Fig. 4), the reflected impedance $\mathbf{Z}_r$ is:

$$\mathbf{Z}_r = \frac{(\omega M)^2}{R_2 + j\omega L_2}, \qquad \mathbf{Z}_{\text{in}} = R_1 + j\omega L_1 + \mathbf{Z}_r \tag{16, 17}$$

Because $\operatorname{Im}(\mathbf{Z}_r) < 0$ and $\operatorname{Re}(\mathbf{Z}_r) > 0$, a low-resistance solid shield induces opposing loop currents that decrease effective inductance and increase series loss. Increasing $R_2 \to \infty$ along the loop-current path eliminates $\mathbf{Z}_r$.

### 4. Patterned Ground Shield (PGS) Design Guidelines

To achieve large $R_2$ for loop currents while maintaining a low-impedance short to ground for vertical electric fields:

1. **Orthogonal slots:** Pattern the shield with narrow slots orthogonal to the spiral traces (Fig. 5) so loop currents are open-circuited while electric fields still terminate on the ground strips without leaking into silicon.
2. **Open outer ring:** Merge the ground strips along the four outer edges without forming a closed conductive ring around the spiral (preventing peripheral loop currents), and strap the shield to top-layer metal ground for low ground impedance.
3. **Shield sheet resistance:** Keep vertical shield resistance small relative to the oxide reactance ($1/(\omega C_{\text{ox}}) \sim 100\ \Omega$ for $C_{\text{ox}} = 0.25\text{–}1\text{ pF}$ at 1–2 GHz), so a few ohms (e.g., $\sim 12\ \Omega/\square$ doped polysilicon or silicided poly) adds negligible ohmic loss while suppressing eddy/image currents.
4. **Thickness vs. skin depth:** Keep shield thickness much smaller than the skin depth at the operating frequency (aluminum skin depth at 2 GHz is $\approx 2\ \mu\text{m}$, only 3–4$\times$ typical metal-1 thickness, explaining why an Al shield still attenuates magnetic flux slightly).

### 5. Two-Port Model Parameter Extraction

As summarized in Fig. 8, de-embedded two-port $S$-parameters are converted to transmission ($ABCD$) parameters, solved for propagation constant $\gamma$ and characteristic impedance $Z_0$ via $A = D = \cosh\gamma l$, $B = Z_0 \sinh\gamma l$, $C = Z_0^{-1}\sinh\gamma l$, and mapped to the symmetric $\pi$-model: series impedance $Z_{\text{ser}} = \gamma l Z_0$ (for $L_s, R_s, C_s$) and shunt admittance $Y_{\text{sh}} = \gamma l / (2 Z_0)$ (for $R_p, C_p$). $C_s$ is extracted from low-frequency $L_s$ and the series-branch resonance (assuming frequency-invariant $L_s$ for NGS, or holding $C_s = 18\text{ fF}$ fixed for shielded inductors), then $L_s, R_s, R_p, C_p$ are solved directly at each frequency without curve fitting.

| Symbol | Meaning |
|--------|---------|
| $L_s, R_s, C_s$ | Spiral series inductance, series metal resistance, spiral-to-underpass overlap capacitance |
| $C_{\text{ox}}, C_{\text{Si}}, R_{\text{Si}}$ | Oxide capacitance, silicon substrate capacitance, silicon substrate resistance |
| $R_p, C_p$ | Frequency-dependent parallel shunt resistance and capacitance representing $C_{\text{ox}}, C_{\text{Si}}, R_{\text{Si}}$ |
| $M, \mathbf{Z}_r$ | Mutual inductance between spiral and shield; reflected impedance into primary |
| $Q, Q_{\text{tank}}$ | Standalone inductor quality factor; $LC$-tank quality factor at $\omega_0$ |

## Experimental setup

- **Substrate:** Lightly doped bulk silicon, $10\text{–}20\ \Omega\cdot\text{cm}$ (specifically $11\ \Omega\cdot\text{cm}$ and $19\ \Omega\cdot\text{cm}$ wafers).
- **Spiral geometry:** 7-turn square spiral, $15\text{-}\mu\text{m}$ line width, $5\text{-}\mu\text{m}$ line spacing, $300\text{-}\mu\text{m}$ outer dimension (layout optimized for unshielded inductor peak $Q$ near 1.5 GHz, and reused unmodified for shielded variants).
- **Metallization and dielectrics:** $2\text{-}\mu\text{m}$-thick Al spiral ($12\ \text{m}\Omega/\square$), $1\text{-}\mu\text{m}$-thick center-tap underpass, $5.2\ \mu\text{m}$ oxide between spiral and ground shield, $0.4\ \mu\text{m}$ oxide between ground shield and silicon substrate.
- **Shield variants tested (Fig. 6):**
  - **NGS:** No ground shield (reference on $11$ and $19\ \Omega\cdot\text{cm}$ Si).
  - **SGS:** Solid ground shield.
  - **PGS:** Patterned ground shield with slot widths of $1.5$ and $2.5\ \mu\text{m}$ and pitches of $5$ and $20\ \mu\text{m}$.
  - **Shield materials:** $0.5\text{-}\mu\text{m}$ aluminum ($64\ \text{m}\Omega/\square$) and $0.5\text{-}\mu\text{m}$ doped polysilicon ($12\ \Omega/\square$).
- **LC tank test:** 8-nH inductors (NGS vs. polysilicon PGS) tuned to 2 GHz using $0.7\text{ pF}$ (NGS) and $0.5\text{ pF}$ (PGS) tuning capacitances to absorb the difference in $C_p$.
- **Crosstalk test structure (Fig. 7):** Two adjacent inductors with one port each grounded and unconnected metal ground rings, comparing NGS ($11$ and $19\ \Omega\cdot\text{cm}$) against polysilicon PGS and a "probes up" noise floor.
- **Measurement and calibration:** On-wafer probing with an HP8720B Network Analyzer and Cascade Microtech coplanar GSG probes; wafer backside grounded through chuck; shunt pad parasitics de-embedded with adjacent open calibration structures; two-port $S$-parameters measured from $\sim 0.1$ to $10\text{ GHz}$.

## Results summary

- **Aluminum shields (Figs. 9, 11):**
  - **Al SGS** suffers severe negative mutual coupling: $L_s$ drops sharply from $\sim 6\text{ nH}$ at 0.2 GHz to $<2\text{ nH}$ at 4 GHz, while $R_s$ rises from $\sim 7.5\ \Omega$ to $>15\ \Omega$, collapsing peak $Q$ below 2.
  - **Al PGS** breaks the loop current and recovers $R_s$ (matching NGS) and most of $L_s$, though $L_s$ remains slightly below NGS (gap widening with frequency) because $0.5\text{-}\mu\text{m}$ Al is still too conductive relative to skin depth ($\sim 2\ \mu\text{m}$ at 2 GHz). Peak $Q$ reaches $\sim 6.7$ near 1.8 GHz.
- **Polysilicon shields (Figs. 10, 12; Table I):**
  - **Poly SGS** has enough sheet resistance ($12\ \Omega/\square$) to suppress most image current below 1 GHz, though above 1 GHz $R_s$ increases faster than NGS; its $Q$ remains similar to NGS.
  - **Poly PGS** combines orthogonal slots with resistive polysilicon, leaving both $L_s$ and $R_s$ essentially undegraded while increasing shunt $R_p$ from $1.2\text{ k}\Omega$ (NGS, $11\ \Omega\cdot\text{cm}$) to $15.0\text{ k}\Omega$ at 2 GHz.
  - **Slot geometry insensitivity:** Across $1.5$ and $2.5\ \mu\text{m}$ slot widths and $5$ and $20\ \mu\text{m}$ pitches, no measurement variation was observed for either Al or poly PGS.
  - **Quality factor trade-off at 2 GHz (Table I):** Substrate loss factor improves from $0.52$ (NGS) to $0.94$ (poly PGS), outweighing the drop in self-resonance factor ($0.85 \to 0.66$) caused by higher frequency-invariant $C_p$ ($108.1 \to 268.2\text{ fF}$). Net $Q$ improves by **33%** at 2 GHz ($5.08 \to 6.76$) and 10–33% across 1–2 GHz, though self-resonant frequency drops from $6.8\text{ GHz}$ to $3.6\text{ GHz}$.
- **2-GHz $LC$ tank performance (Fig. 13):** When inductor $C_p$ is absorbed into the tank capacitance, $Q_{\text{tank}}$ nearly doubles from **6.0** (unshielded) to **10.2** (polysilicon PGS), and exceeds standalone inductor $Q$ in both cases.
- **Substrate noise isolation (Fig. 14):** Unshielded coupling $|S_{21}|$ peaks around $-50\text{ dB}$ ($11\ \Omega\cdot\text{cm}$) and $-57\text{ dB}$ ($19\ \Omega\cdot\text{cm}$) near 0.9–1 GHz as electric fields penetrate into silicon. Polysilicon PGS suppresses $|S_{21}|$ near the $-75\text{ to }-80\text{ dB}$ "probes up" floor around 1 GHz, delivering **up to 25 dB** better isolation at gigahertz frequencies.

## Contributions

- Proposed a patterned ground shield (PGS) compatible with standard silicon IC processing (no extra masks or substrate etching) to decouple on-chip spiral inductors from lossy silicon substrates.
- Formulated the distinction between standalone inductor $Q$ and $LC$-tank $Q$, and derived an analytic $Q$ factorization into $\omega L_s / R_s$, a substrate loss factor, and a self-resonance factor (Eq. (15)).
- Derived design guidelines for PGS slot orientation, non-closed outer ring merging, ground strapping, sheet resistance (relative to $1/(\omega C_{\text{ox}})$), and shield thickness relative to skin depth.
- Demonstrated experimentally on 10–20 $\Omega\cdot\text{cm}$ silicon that a doped polysilicon PGS improves inductor $Q$ by 10–33% at 1–2 GHz, nearly doubles 2-GHz $LC$-tank $Q$ ($6.0 \to 10.2$), and reduces adjacent-inductor substrate crosstalk by up to 25 dB.

## Innovations

- **Orthogonally slotted resistive PGS topology:** Breaks induced image-current loops via perpendicular slots and a high-resistance (12 $\Omega/\square$ polysilicon) conductive plane while keeping vertical $R_{\text{shield}} \ll 1/(\omega C_{\text{ox}})$ to short the electric field.
- **Analytic three-factor $Q$ decomposition:** Explicitly separates conductor loss ($\omega L_s/R_s$), substrate dissipation ($R_p$-dependent substrate loss factor), and electric-energy storage (self-resonance factor) to explain why trading higher lossless $C_p$ for near-infinite $R_p$ increases $Q$ below self-resonance.
- *Analysis:* **Resonant-tank vs. standalone-$Q$ insight:** Demonstrated quantitatively (Fig. 13, Table I) that the main penalty of PGS (higher $C_p$, lower $f_{\text{SR}}$) disappears in tuned $LC$ tanks where $C_p$ is absorbed into the tuning capacitance, enabling nearly $2\times$ $Q_{\text{tank}}$ gain even without spiral re-optimization.

## Limitations and future work

- **Lightly doped substrates only:** All measurements were performed on lightly doped ($10\text{–}20\ \Omega\cdot\text{cm}$) bulk silicon; heavily doped ($10\text{–}20\ \text{m}\Omega\cdot\text{cm}$) CMOS epi substrates were left for future investigation (authors note studies are underway).
- **Reduced self-resonant frequency ($f_{\text{SR}}$):** Adding the ground shield increases $C_p$ ($108.1 \to 268.2\text{ fF}$), causing steeper $Q$ roll-off above the peak-$Q$ frequency and lowering $f_{\text{SR}}$ from $6.8\text{ GHz}$ to $3.6\text{ GHz}$ for the unoptimized 8-nH spiral.
- **No spiral layout re-optimization for PGS:** The spiral geometry was optimized for the unshielded 1.5-GHz peak $Q$ and reused unchanged; authors note re-optimizing spiral turns/width/spacing with PGS parasitics could yield further $Q$ and $f_{\text{SR}}$ gains.
- **Ground-connection area trade-off:** As with guard rings, PGS isolation effectiveness depends strongly on low-impedance ground return integrity, requiring designers to trade isolation level against ground-bus/strapping chip area.

## Research opportunity

1. **Gap from prior art:** High-resistivity substrates [4] and backside MEMS etching [5] reduce substrate loss by making $R_{\text{Si}} \to \infty$ at high process/reliability cost, while solid ground shields [11], [12] suffer severe magnetic image-current degradation when placed under spiral inductors.
2. **Gap from this paper:** The measurements cover only a single unoptimized 8-nH spiral geometry on lightly doped ($11$ and $19\ \Omega\cdot\text{cm}$) substrates, leave heavily doped ($10\text{–}20\ \text{m}\Omega\cdot\text{cm}$) CMOS substrates unverified, show a nearly $2\times$ drop in $f_{\text{SR}}$ ($6.8 \to 3.6\text{ GHz}$), and do not model finite ground-return impedance ($L_{\text{gnd}}, R_{\text{gnd}}$) in crosstalk above 3 GHz (where Fig. 14 shows PGS $|S_{21}|$ rising toward NGS).
3. **Concrete opportunities:**
   - *Analysis:* **Co-optimization of spiral geometry with PGS parasitics (Table I, Section III-A):** Use the higher lossless $C_p$ and near-unity substrate loss factor ($0.94$) to shrink trace width or turn count/outer diameter, trading excess $C_p$ back into higher $f_{\text{SR}}$ and higher peak $Q$ at 2.4–5 GHz.
   - *Analysis:* **Extension to heavily doped CMOS epi substrates (Section IV):** Quantify whether polysilicon PGS remains effective over $10\text{–}20\ \text{m}\Omega\cdot\text{cm}$ substrates where magnetic eddy currents flow directly inside the $p^+$ bulk beneath the shield (which electric-field shielding alone cannot block).
   - *Analysis:* **Differential / symmetric spiral + differential PGS grounding (Figs. 7, 14):** Evaluate whether center-tapped differential spirals with differential or segmented PGS ground returns mitigate the common-mode ground-impedance roll-off observed above 2 GHz in Fig. 14.
   - *Analysis:* **Multi-layer / multi-metal PGS and floating patterned shields (Section II-D, Fig. 9):** Compare silicided poly PGS vs. thin lower-metal PGS vs. patterned floating shields at 5–60 GHz where $C_{\text{ox}}$ reactance drops below $10\ \Omega$ and Al skin depth shrinks below $1\ \mu\text{m}$.

## Pros and cons

### Pros

- Directly verifiable, fabrication-backed comparison across NGS ($11$ and $19\ \Omega\cdot\text{cm}$), Al SGS/PGS, and poly SGS/PGS on the exact same 7-turn spiral test vehicle with open-pad de-embedding.
- Clear physical insight connecting two-port extracted lumped elements ($L_s, R_s, C_p, R_p$) to a clean 3-term $Q$ factorization (Eq. (15)) and $LC$-tank vs. standalone-$Q$ behavior (Eqs. (8)–(9), Fig. 13).
- Practical, foundry-compatible guidelines (orthogonal slots, open outer ring, top-metal strapping, sheet resistance vs. $1/(\omega C_{\text{ox}})$) requiring zero extra masks.
- Demonstrates system-level value beyond single-inductor $Q$: nearly $2\times$ $Q_{\text{tank}}$ improvement (6.0 to 10.2) and up to 25 dB substrate crosstalk reduction.

### Cons

- *Analysis:* **Large $f_{\text{SR}}$ penalty for standalone/wideband inductors:** $C_p$ more than doubles ($108.1 \to 268.2\text{ fF}$) and $f_{\text{SR}}$ falls by 47% ($6.8 \to 3.6\text{ GHz}$ in Table I), limiting high-frequency or wideband usage unless the spiral or oxide stack is redesigned.
- *Analysis:* **Single inductance geometry and lightly doped substrate scope:** Only one 7-turn, 8-nH, $300\ \mu\text{m}$ geometry on $11/19\ \Omega\cdot\text{cm}$ Si is characterized; results cannot be extrapolated directly to sub-nH $>5\text{ GHz}$ spirals or heavily doped CMOS epi substrates.
- *Analysis:* **High-frequency isolation degradation:** In Fig. 14, PGS crosstalk isolation degrades rapidly above 2 GHz and converges toward unshielded $|S_{21}|$ around 6–10 GHz, likely due to inductive ground-return impedance and direct magnetic coupling not captured in the 1-port model.
- *Analysis:* **Fixed $C_s = 18\text{ fF}$ assumption during extraction:** Shielded $L_s$ extraction (Section III-C) assumes $C_s$ is unchanged from NGS and notes $L_s$ extraction is more difficult when shield flux attenuation occurs.

## Benchmarks and tables

### Table I: Comparison of Measured Inductor Parameters for the NGS (11 $\Omega\cdot\text{cm}$) and Polysilicon PGS Cases at 2 GHz

Source page 9.  
Data: Transcribed from [table_i.png](./tables/table_i.png) (image-only table in source PDF; no CSV generated). Compares measured two-port extracted parameters, loss factors, $Q$, and self-resonant frequency between unshielded (NGS) and polysilicon patterned ground shield (PGS) 8-nH inductors at 2 GHz.

| Parameter | NGS | Polysilicon PGS |
|-----------|-----|-----------------|
| $L_s$ (nH) | 7.5 | 7.4 |
| $R_s$ ($\Omega$) | 8.2 | 8.5 |
| $C_s$ (fF) | 18.0 | 18.0 |
| $C_p$ (fF) | 108.1 | 268.2 |
| $R_p$ (k$\Omega$) | 1.2 | 15.0 |
| $\omega L_s / R_s$ | 11.5 | 10.9 |
| *Substrate Loss Factor* | 0.52 | 0.94 |
| *Self-resonance factor* | 0.85 | 0.66 |
| $Q$ | 5.08 | 6.76 |
| Self-resonant Frequency (GHz) | 6.8 | 3.6 |

## Figures

### Figure 1: Lumped physical model of a spiral inductor on silicon.

![Figure 1](./figures/figure_01.png)

*Page 2. Interpretation: One-port grounded-substrate lumped $\pi$-branch circuit model separating series spiral elements ($L_s, R_s, C_s$) from shunt oxide and silicon substrate parasitics ($C_{\text{ox}}, C_{\text{Si}}, R_{\text{Si}}$).*

### Figure 2: Equivalent model with the combined impedance of $C_{\text{ox}}$, $C_{\text{Si}}$, and $R_{\text{Si}}$ in Fig. 1 substituted by $R_p$ and $C_p$.

![Figure 2](./figures/figure_02.png)

*Page 3. Interpretation: Frequency-dependent parallel $R_p \parallel C_p$ shunt reduction of Fig. 1 used to derive the three-factor $Q$ formula (Eq. (15)) and extract parasitics from two-port $S$-parameters.*

### Figure 3: Typical frequency behavior of (a) $Q$ and (b) the degradation factors.

![Figure 3](./figures/figure_03.png)

*Page 3. Interpretation: Measured $Q$ vs. ideal $\omega L_s/R_s$ (a) and substrate loss vs. self-resonance degradation factors (b) for an 8.2-nH inductor, showing 10–30% $Q$ loss from substrate dissipation at 1–2 GHz.*

### Figure 4: Circuit model for illustrating the effects of negative mutual coupling between a spiral inductor and a solid ground shield.

![Figure 4](./figures/figure_04.png)

*Page 4. Interpretation: Two-winding transformer model ($L_1, R_1$ spiral coupled via $M$ to $L_2, R_2$ shield) demonstrating how induced loop current $I_2$ reflects negative reactance and positive resistance into $Z_{\text{in}}$.*

### Figure 5: Close-up photo of the patterned ground shield.

![Figure 5](./figures/figure_05.png)

*Page 4. Interpretation: Micrograph of the patterned ground shield showing orthogonal ground strips and narrow inter-strip slots that cut the induced loop current path while terminating vertical electric fields.*

### Figure 6: Die photos of ground–signal–ground (GSG) test structure and the inductors: (a) spiral inductor with no ground shield (NGS), (b) solid ground shield (SGS) shown without spiral, and (c) patterned ground shield shown without and with spiral.

![Figure 6](./figures/figure_06.png)

*Page 5. Interpretation: Fabricated GSG two-port test structures for the 7-turn, 300-$\mu$m spiral inductor comparing NGS, SGS with via ground straps, and PGS alone and beneath the spiral.*

### Figure 7: Two-port test structure for measuring crosstalk via substrate between two adjacent inductors (shown with unshielded inductors).

![Figure 7](./figures/figure_07.png)

*Page 5. Interpretation: Die photo of two neighboring 7-turn spiral inductors with one port each grounded and disconnected metal ground rings for measuring substrate-coupled $|S_{21}|$.*

### Figure 8: Parameter extraction procedure for the lumped elements in the inductor model shown in Fig. 2 ($l$ is the overall length of a spiral inductor).

![Figure 8](./figures/figure_08.png)

*Page 6. Interpretation: Step-by-step non-fitting extraction flow converting de-embedded two-port $S$-parameters to $ABCD$, $(\gamma, Z_0)$, and symmetric $\pi$-network series/shunt elements.*

### Figure 9: Effect of aluminum ground shields on: (a) spiral inductance ($L_s$), (b) series resistance ($R_s$), (c) parasitic capacitance ($C_p$), and (d) parasitic resistance ($R_p$).

![Figure 9](./figures/figure_09.png)

*Page 7. Interpretation: Measured 0.5-$\mu$m Al shield results showing that Al SGS severely degrades $L_s$ and $R_s$ via image currents, whereas Al PGS recovers $R_s$ and most of $L_s$ while raising $R_p$ above $10\text{ k}\Omega$.*

### Figure 10: Effect of polysilicon ground shields on: (a) spiral inductance ($L_s$), (b) series resistance ($R_s$), (c) parasitic capacitance ($C_p$), and (d) parasitic resistance ($R_p$).

![Figure 10](./figures/figure_10.png)

*Page 8. Interpretation: Measured 0.5-$\mu$m doped polysilicon ($12\ \Omega/\square$) shield results showing poly PGS preserves $L_s$ and $R_s$ completely while maintaining high $R_p$ ($15\text{ k}\Omega$ at 2 GHz) and nearly constant $C_p \approx 268\text{ fF}$.*

### Figure 11: Effect of aluminum ground shields on $Q$.

![Figure 11](./figures/figure_11.png)

*Page 8. Interpretation: Measured $Q$ vs. frequency for Al shields: Al SGS collapses $Q$ below 2, while Al PGS increases peak $Q$ above NGS (11 and 19 $\Omega\cdot\text{cm}$) near 1.8 GHz with faster roll-off above peak $Q$.*

### Figure 12: Effect of polysilicon ground shields on $Q$.

![Figure 12](./figures/figure_12.png)

*Page 8. Interpretation: Measured $Q$ vs. frequency for polysilicon shields: poly SGS matches NGS $Q$ due to high sheet resistance, while poly PGS yields the highest $Q$ improvement (10–33% at 1–2 GHz).*

### Figure 13: Effect of polysilicon patterned ground shield on $Q$ of a 2-GHz $LC$ tank.

![Figure 13](./figures/figure_13.png)

*Page 9. Interpretation: Measured 2-GHz $LC$-tank impedance magnitude showing $Q_{\text{tank}} = f_0 / BW$ nearly doubling from 6.0 (NGS, $C_{\text{tune}} = 0.7\text{ pF}$) to 10.2 (poly PGS, $C_{\text{tune}} = 0.5\text{ pF}$).*

### Figure 14: Effect of polysilicon patterned ground shield on substrate coupling between two adjacent inductors.

![Figure 14](./figures/figure_14.png)

*Page 9. Interpretation: Measured two-port isolation $|S_{21}|$ showing polysilicon PGS suppresses the $\sim 1\text{ GHz}$ substrate coupling peak by up to 25 dB down to the "probes up" floor.*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported (analytical equations (1)–(17) and two-port $ABCD$ extraction equations are fully given in paper) |
| Data | Not reported (measured plots Figs. 9–14 and 2-GHz summary in Table I provided in paper) |
| Supplement | Not reported |
| Process / test setup | Reported in Section III-A/B (7-turn 15/5 $\mu$m spiral, 300 $\mu$m OD, 2 $\mu$m Al / 0.5 $\mu$m poly or Al shield, 5.2/0.4 $\mu$m oxide, 11 & 19 $\Omega\cdot\text{cm}$ Si, HP8720B + Cascade GSG open de-embedding) |

## References

1. P. R. Gray and R. G. Meyer, "Future directions in silicon IC's for RF personal communications," in *Proc. IEEE 1995 Custom Integrated Circuits Conf.*, May 1995, pp. 83–90 DOI: not found `[error]`
2. C. P. Yue, C. Ryu, J. Lau, T. H. Lee, and S. S. Wong, "A physical model for planar spiral inductors on silicon," in *Int. Electron Devices Meet. Tech. Dig.*, Dec. 1996, pp. 155–158 DOI: not found `[error]`
3. M. Pfost, H.-M. Rein, and T. Holzwarth, "Modeling substrate effects in the design of high speed Si-bipolar IC's," *IEEE J. Solid-State Circuits*, vol. 31, pp. 1493–1501, Oct. 1996 DOI: not found `[error]`
4. K. B. Ashby, I. A. Koullias, W. C. Finley, J. J. Bastek, and S. Moinian, "High Q inductors for wireless applications in a complementary silicon bipolar process," *IEEE J. Solid-State Circuits*, vol. 31, pp. 4–9, Jan. 1996 DOI: not found `[error]`
5. J. Y.-C. Chang, A. A. Abidi, and M. Gaitan, "Large suspended inductors on silicon and their use in a 2-mm CMOS RF amplifier," *IEEE Electron Device Lett.*, vol. 14, pp. 246–248, May 1993 DOI: not found `[error]`
6. H. G. Booker, *Energy in Electromagnetism*. London/New York: Peter Peregrinus (on behalf of the IEE), 1982 DOI: not found `[error]`
7. H. M. Greenhouse, "Design of planar rectangular microelectronic inductors," *IEEE Trans. Parts, Hybrids, Packaging*, vol. PHP-10, pp. 101–109, June 1974 DOI: not found `[error]`
8. L. Wiemer and R. H. Jansen, "Determination of coupling capacitance of underpasses, air bridges and crossings in MIC's and MMIC's," *Electron. Lett.*, vol. 23, pp. 344–346, Mar. 1987 DOI: not found `[error]`
9. I. T. Ho and S. K. Mullick, "Analysis of transmission lines on integrated-circuit chips," *IEEE J. Solid-State Circuits*, vol. SC-2, pp. 201–208, Dec. 1967 DOI: not found `[error]`
10. H. Hasegawa, M. Furukawa, and H. Yanai, "Properties of microstrip line on Si–SiO2 system," *IEEE Trans. Microwave Theory Tech.*, vol. MTT-19, pp. 869–881, Nov. 1971 DOI: [10.1109/tmtt.1971.1127658](https://doi.org/10.1109/tmtt.1971.1127658) `[resolved]`
11. A. Rofougaran, J. Y.-C. Chang, M. Rofougaran, and A. A. Abidi, "A 1 GHz CMOS RF front-end IC for a direct-conversion wireless receiver," *IEEE J. Solid-State Circuits*, vol. 31, pp. 880–889, July 1996 DOI: [10.1109/4.508199](https://doi.org/10.1109/4.508199) `[resolved]`
12. T. Tsukahara and M. Ishikawa, "A 2 GHz 60 dB dynamic-range Si logarithmic/limiting amplifier with low-phase deviations," in *Int. Solid-State Circuits Conf. Dig. Tech. Papers*, Feb. 1997, pp. 82–83 DOI: not found `[error]`
13. P. H. Young, *Electronic Communication Techniques*. New Jersey: Macmillan, 1994 DOI: not found `[error]`
14. H. A. Wheeler, "Formulas for the skin effect," *Proc. IRE*, vol. 30, pp. 412–424, Sept. 1942 DOI: not found `[error]`
## Extraction notes

- Pass 0: scaffold; extract figures/tables; `audit_manifest.json` generated (10 pages, 14 figures, 1 table).
- Pass 0.5: `verify_caption_crops.py` initially flagged Fig. 11 for flush top edge and slight overlap with Fig. 10's `(Rp).` caption tail; fixed via `render_pdf_clip.py --page 8 --rect 36.02 433.0 283.76 623.30 --white-pad 12` saved as `figures/candidates/figure_11_z_manual.png` and selected via `select_figure.py`. Re-ran `verify_caption_crops.py` -> exit 0.
- Pass 1: initial draft written in UTF-8; equations, text symbols, and image-only Table I verified directly from `audit_pages/page01_render.png`–`page10_render.png` because PDF text extraction omitted math/symbol glyphs (e.g., $Q$, $LC$, $\Omega$, $\mu\text{m}$, Eqs. (1)–(17)).

### Pass 2 audit log:

- Page 1: fig_caps=[], table_caps=[], raster_imgs=0; Pass 2 — captured title, authors, affiliations, IEEE JSSC Vol. 33 No. 5 pp. 743–752 (May 1998), DOI `10.1109/4.668989`, Abstract, Index Terms, Section I prior art ([1]–[5]), and Eq. (1) for $Q$.
- Page 2: fig_caps=[1], table_caps=[], raster_imgs=1; Pass 2 — captured Eqs. (2)–(9) distinguishing $Q_{\text{inductor}}$ vs. $Q_{\text{tank}}$, Section II-B physical model description ([2], [7]–[10]), and added `### Figure 1:` embed.
- Page 3: fig_caps=[2, 3], table_caps=[], raster_imgs=3; Pass 2 — captured Eqs. (10)–(15) ($R_p$, $C_p$, 3-factor $Q$ decomposition), 1-GHz numerical example ($8.2\text{ nH}, 13.4\ \Omega, 26\text{ fF}, 102.7\text{ fF}, 1.7\text{ k}\Omega$), 10–30% substrate loss at 1–2 GHz, and added `### Figure 2:` and `### Figure 3:` embeds.
- Page 4: fig_caps=[4, 5], table_caps=[], raster_imgs=2; Pass 2 — captured Section II-C solid-shield prior art ([11], [12]) and transformer model Eqs. (16)–(17) ([13]), Section II-D PGS layout/resistance design guidelines, and added `### Figure 4:` and `### Figure 5:` embeds.
- Page 5: fig_caps=[6, 7], table_caps=[], raster_imgs=4; Pass 2 — captured PGS thickness vs. Al skin depth ($\approx 2\ \mu\text{m}$ at 2 GHz, [14]), full Section III-A experimental geometry/process/material parameters, crosstalk test setup, Section III-B VNA/GSG/open de-embedding setup, and added `### Figure 6:` and `### Figure 7:` embeds.
- Page 6: fig_caps=[8], table_caps=[], raster_imgs=1; Pass 2 — captured two-port $S$-to-$ABCD$-to-$(\gamma, Z_0)$ extraction assumptions ($C_s = 18\text{ fF}$), Section III-C aluminum shield results ($L_s, R_s, C_p, R_p$), and added `### Figure 8:` embed.
- Page 7: fig_caps=[9], table_caps=[], raster_imgs=2; Pass 2 — captured polysilicon shield results (slot width/pitch insensitivity), 10–33% $Q$ improvement (33% at 2 GHz), 2-GHz $LC$-tank tuning capacitances ($0.5\text{ pF}$ vs. $0.7\text{ pF}$), and added `### Figure 9:` embed.
- Page 8: fig_caps=[10, 11, 12], table_caps=[], raster_imgs=4; Pass 2 — captured $Q_{\text{tank}}$ improvement ($6.0 \to 10.2$), substrate crosstalk $|S_{21}|$ reduction (up to 25 dB), and added `### Figure 10:`, `### Figure 11:`, and `### Figure 12:` embeds.
- Page 9: fig_caps=[13, 14], table_caps=[I], raster_imgs=3; Pass 2 — transcribed image-only Table I (`### Table I:`), captured Section III-C ground-integrity area trade-off, Section IV conclusions and heavily doped substrate future work, all 14 references, and added `### Figure 13:` and `### Figure 14:` embeds.
- Page 10: fig_caps=[], table_caps=[], raster_imgs=2; Pass 2 — checked author biographies (C. Patrick Yue, S. Simon Wong) and confirmed no additional technical claims, figures, tables, or references.

### Pass 3 accuracy audit:

- Verified: Author names, IEEE memberships, Stanford CIS affiliation, and bibliographic metadata (`IEEE J. Solid-State Circuits`, vol. 33, no. 5, pp. 743–752, May 1998, DOI `10.1109/4.668989`) against `page01_render.png` and PDF metadata.
- Verified: All equations (1)–(17) and units ($\Omega\cdot\text{cm}$, $\text{m}\Omega/\square$, $\Omega/\square$, $\mu\text{m}$, nH, fF, pF, k$\Omega$, GHz, dB) visually against `page01_render.png`–`page09_render.png`, correcting glyphs missing from raw PDF text extraction.
- Verified: All 10 rows and 20 numeric cells of Table I (`Ls`, `Rs`, `Cs`, `Cp`, `Rp`, `wLs/Rs`, `Substrate Loss Factor`, `Self-resonance factor`, `Q`, `Self-resonant Frequency`) cell-by-cell against `tables/table_i.png`; `verify_table_extraction.py` reported `Table I: skipped (0/0 cells)` because the table is rasterized (`extraction_method: image_only`, `needs_manual_review: true`), so manual transcription from `table_i.png` was used.
- Verified: All 14 figure captions and canonical PNGs (`figure_01.png`–`figure_14.png`) visually against `page02_render.png`–`page09_render.png` and confirmed clean caption-inclusive framing with `verify_caption_crops.py` (exit 0).
- Corrected: Fixed Fig. 11 initial flush-top / Fig. 10 caption bleed via `figure_11_z_manual.png` (`--white-pad 12`) and updated `figures_manifest.json` via `select_figure.py` for all 14 figures.

### Pass 3: Figure selection

All 14 figures were visually inspected against `figures/candidates/` and confirmed via `select_figure.py`:

- Fig. 1: `c_column_raster` — clean single-column circuit schematic with full caption.
- Fig. 2: `c_column_raster` — clean single-column equivalent model schematic with full caption.
- Fig. 3: `c_column_raster` — clean single-column two-panel plot (a) and (b) with full caption.
- Fig. 4: `c_column_raster` — clean single-column transformer coupling circuit model with full caption.
- Fig. 5: `c_column_raster` — clean single-column close-up die photo with labels and full caption.
- Fig. 6: `c_column_raster` — clean single-column three-part die photos (a)–(c) with full caption.
- Fig. 7: `c_column_raster` — clean single-column crosstalk test structure die photo with full caption.
- Fig. 8: `c_column_raster` — clean single-column extraction flowchart with full caption.
- Fig. 9: `f_near_caption_full_drawing` — clean full-width 2x2 plot (a)–(d) with full caption.
- Fig. 10: `f_near_caption_full_drawing` — clean full-width 2x2 plot (a)–(d) with full caption.
- Fig. 11: `z_manual` — manual clip (`y0=433`, `--white-pad 12`) excluding Fig. 10 caption `(Rp).` bleed and clearing flush-top check.
- Fig. 12: `c_column_raster` — clean single-column $Q$ vs. frequency plot with full caption.
- Fig. 13: `c_column_raster` — clean single-column 2-GHz $LC$-tank impedance plot with full caption.
- Fig. 14: `e_near_caption_drawing` — tight near-caption single-column $|S_{21}|$ crosstalk plot with full caption.
