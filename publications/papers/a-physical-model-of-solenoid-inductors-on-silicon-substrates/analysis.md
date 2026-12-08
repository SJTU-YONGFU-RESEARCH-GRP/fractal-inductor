# A Physical Model of Solenoid Inductors on Silicon Substrates

## Bibliographic information

| Field | Value |
|-------|-------|
| Authors | Chih-Ming Tai and Chien-Neng Liao |
| Affiliations | Department of Materials Science and Engineering, National Tsing-Hua University, Hsinchu 30013, Taiwan, R.O.C. |
| Venue | IEEE Transactions on Microwave Theory and Techniques (IEEE TMTT) |
| Venue type | journal |
| Year | 2007 |
| Volume / issue / pages | Vol. 55, No. 12, pp. 2579–2585 |
| Paper DOI | [10.1109/TMTT.2007.910069](https://doi.org/10.1109/TMTT.2007.910069) |
| arXiv | Not applicable |
| URL | https://ieeexplore.ieee.org/document/4385094 |
| Keywords | Inductor model, quality factor, self-resonance, silicon, solenoid inductor, substrate loss, surface micromachining |
| Open access | No (IEEE Xplore subscription) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- Presents a closed-form physical lumped-element model (single-$\pi$ equivalent circuit) for 3-D surface-micromachined solenoid inductors on standard low-resistivity ($1\ \Omega\cdot\text{cm}$) silicon substrates, computing every circuit element directly from geometric dimensions and material properties.
- Extends planar-spiral physical modeling to 3-D solenoids by incorporating via-segment inductance/resistance/capacitance and asymmetric upper-conductor ($C_{d1}$) versus bottom-conductor ($C_{d2}$) capacitive coupling to the silicon substrate.
- Validates the model against fabricated Cu-on-polyimide solenoid inductors across five aspect ratios ($\text{AR} = 0.10\text{–}0.50$) from $0.2$ to $40\ \text{GHz}$, showing close agreement on quality factor $Q$ (peaking above $30$ at $\text{AR}=0.50$) and inductance $L$ below self-resonance.
- Demonstrates via both the physical model and 2.5-D EM (Sonnet) simulations that increasing aspect ratio ($\text{AR} = 10$ vs. $\text{AR} = 0.1$ at fixed $L_s$ and $R_s$) improves peak $Q$ by $25\%$ by reducing substrate coupling ($R_p$ increases, $C_p$ decreases).

## Problem statement

On-chip inductors fabricated on standard low-resistivity silicon substrates suffer severe quality factor ($Q$) degradation and reduced self-resonance frequency ($f_{\text{SR}}$) at multigigahertz frequencies due to capacitive coupling into the substrate and ohmic substrate loss. While 3-D solenoid inductors offer lower substrate coupling and avoid inner-turn current crowding compared to planar spiral inductors, existing modeling approaches rely either on time-consuming full-wave electromagnetic (EM) simulations or on empirical equivalent-circuit parameter extraction (e.g., via IC-CAP), neither of which directly links physical geometry and material parameters to RF performance.

## Motivation

Compact mobile RF transceivers (bandpass filters, VCOs, LNA/PA matching networks) require high-$Q$, area-efficient on-chip inductors compatible with standard CMOS back-end-of-line thermal budgets ($\le 350^\circ\text{C}$) without exotic substrate etching or high-cost processes. A predictive physical model enables RFIC designers to optimize solenoid geometry—especially aspect ratio ($\text{AR} = H/W$)—directly for $Q$ and inductance density prior to fabrication or lengthy EM sweeps.

## Prior art

Prior approaches to mitigating silicon substrate loss in on-chip inductors include patterned ground shields (Yue and Wong [6]), low-$k$ benzocyclobutene (BCB) inter-layer dielectrics (Huo et al. [7]), and bulk-micromachined suspended cavities (Jiang et al. [8]), which add process complexity or non-standard CMOS steps. Planar spiral inductors [9], [10] suffer from high substrate capacitance and magnetic-field-induced current crowding in inner turns. Surface-micromachined and CMOS-compatible air-gap solenoid inductors [11]–[13] reduce substrate contact area. For modeling, nine-element single-$\pi$ circuits [14], [15] and empirical IC-CAP extraction [16] lack geometric insight, whereas Yue et al. [5] established a physical model for planar spirals that this work adapts and extends to 3-D solenoid geometries with vertical vias and two-level conductors.

## Category of work

Primary: `circuit-theory`  
Secondary: `circuit-design`  
Note: Closed-form physical lumped-element modeling of 3-D surface-micromachined solenoid inductors on silicon substrates, validated with Cu-electroplated prototypes up to 40 GHz.

## Method / approach

The solenoid inductor is modeled by a nine-element single-$\pi$ equivalent circuit (Fig. 3) consisting of series inductance $L_s$, frequency-dependent series resistance $R_s$, interwinding capacitance $C_s$, upper-conductor-to-substrate capacitance $C_{d1}$, bottom-conductor-to-substrate capacitance $C_{d2}$, substrate resistance $R_{\text{Si}}$, and substrate capacitance $C_{\text{Si}}$ (with $C_d = C_{d1} + C_{d2}$). All elements are computed from geometric parameters ($n$, $l_u$, $l_b$, $p$, $w_{\text{Cu}}$, $t_{\text{Cu}}$, $w_{\text{via}}$, $s_{\text{via}}$, $t_{\text{via}}$, $t_p$, $t_{\text{Si}}$, $\phi$) and material properties ($\sigma_{\text{Cu}}$, $\rho_{\text{Si}}$, $\varepsilon_p$, $\varepsilon_{\text{Si}}$) using the formulas in Table I:

- **Series inductance ($L_s$):** Computed via adapted Greenhouse and Grover algorithms [18]–[20] as $L_s = L_0 + L_{M1} + L_{M2}$, summing self-inductance $L_0$, parallel-segment mutual inductance $L_{M1}$, and non-parallel upper/bottom-segment mutual inductance $L_{M2}$ at angle $\phi$.
- **Series resistance ($R_s$):** Accounts for skin-depth and proximity effects in both horizontal wires and vertical vias:
  $$R_s = k \frac{(n + 0.5)(\ell_u + \ell_b)}{2\sigma_{\text{Cu}}\delta(w_{\text{Cu}} + t_{\text{Cu}})} + k \frac{(2n + 1)(t_{\text{via}} + t_{\text{Cu}})}{2\sigma_{\text{Cu}}\delta(2w_{\text{via}})}, \quad \delta = \sqrt{\frac{1}{\pi\mu\sigma_{\text{Cu}} f}}$$
  where $k$ is a fitting parameter near unity ($k = 1$ best fits low-frequency measurements).
- **Parasitic capacitances & substrate network:** $C_s$ sums interwinding capacitances across horizontal segments and vias; $C_{d1}$ models series air-gap + polyimide capacitance for upper wires; $C_{d2}$ models polyimide capacitance for bottom wires and vias; $R_{\text{Si}}$ and $C_{\text{Si}}$ model the silicon substrate beneath the bottom conductor footprint.
- **Reduced shunt network ($R_p$, $C_p$) and RF metrics ($Q$, $L$):**
  $$R_p = \frac{1}{\omega^2 C_d^2 R_{\text{Si}}} + \frac{R_{\text{Si}}(C_d + C_{\text{Si}})^2}{C_d^2}, \quad C_p = C_d \times \frac{1 + \omega^2(C_d + C_{\text{Si}})C_{\text{Si}} R_{\text{Si}}^2}{1 + \omega^2(C_d + C_{\text{Si}})^2 R_{\text{Si}}^2}$$
  $$Q = \frac{\omega L_s}{R_s} \times \frac{R_p}{R_p + [(\omega L_s / R_s)^2 + 1] \cdot R_s} \times \left[1 - \frac{R_s^2(C_s + C_p)}{L_s} - \omega^2 L_s(C_s + C_p)\right]$$
  $$L = \frac{\left[L_s - R_s^2\left(1 + \frac{\omega^2 L_s^2}{R_s^2}\right)(C_p + C_s)\right]\left(1 + \frac{\omega^2 L_s^2}{R_s^2}\right)}{\left[1 + \frac{R_s}{R_p}\left(1 + \frac{\omega^2 L_s^2}{R_s^2}\right)\right]^2 + \left(\frac{\omega}{R_s}\right)^2\left[L_s - R_s^2\left(1 + \frac{\omega^2 L_s^2}{R_s^2}\right)(C_p + C_s)\right]^2}$$
  Aspect ratio is approximated as $\text{AR} = H/W \approx (t_{\text{via}} + 2 \times (t_{\text{Cu}}/2)) / (l_b + 2 \times (w_{\text{via}}/2))$.

## Experimental setup

- **Fabrication:** Surface-micromachined 3-D Cu solenoid inductors on standard 4-in p-type $1\ \Omega\cdot\text{cm}$ (100) Si wafers ($t_{\text{Si}} = 525\ \mu\text{m}$, $\varepsilon_{\text{Si}} = 11.9$). Spin-coated $15\ \mu\text{m}$ polyimide ($\varepsilon_p = 3.3$, cured at $350^\circ\text{C}$ for 1 h), sputtered $100\ \text{nm}$ Cu seed layer, three sequential photolithography + Cu electroplating steps ($10\ \mu\text{m}$ bottom wire, $40\ \mu\text{m}$ via, $10\ \mu\text{m}$ top wire), followed by photoresist stripping and seed-layer etch ($\le 350^\circ\text{C}$, CMOS-compatible).
- **Geometries tested:** Five aspect ratios ($\text{AR} = 0.10, 0.13, 0.17, 0.25, 0.50$) with fixed pitch $p = 90\ \mu\text{m}$, $t_{\text{Cu}} = 10\ \mu\text{m}$, $w_{\text{Cu}} = 20\ \mu\text{m}$, $w_{\text{via}} = 50\ \mu\text{m}$, $s_{\text{via}} = 40\ \mu\text{m}$, $t_{\text{via}} = 40\ \mu\text{m}$, varying $l_u$ ($472\text{–}66\ \mu\text{m}$) and $l_b$ ($453\text{–}54\ \mu\text{m}$).
- **Measurement:** $0.2\text{–}40\ \text{GHz}$ two-port S-parameters using an HP 8510C VNA with coplanar probes, SOLT calibration to probe tips, and open-pad deembedding. Extracted $L = \text{Im}(1/Y_{11}) / (2\pi f)$ and $Q = -\text{Im}(Y_{11}) / \text{Re}(Y_{11})$.
- **EM comparison:** 2.5-D EM solver (Sonnet) comparing $\text{AR} = 0.1$ vs. $\text{AR} = 10$ at matched $L_s$ and $R_s$.

## Results summary

- **Model vs. measurement ($\text{AR} = 0.10\text{–}0.50$):** Modeled $Q$ and $L$ closely match measured data from $0.2$ to $40\ \text{GHz}$ (Fig. 4). Peak $Q$ increases from $\sim 17$ ($\text{AR}=0.10$, $L_s=2.41\ \text{nH}$) to $>32$ ($\text{AR}=0.50$, $L_s=0.7\ \text{nH}$) while $f_{\text{SR}}$ shifts from $\sim 10\ \text{GHz}$ to $>35\ \text{GHz}$. Near self-resonance, measured inductance exhibits slightly sharper peaking than modeled for $\text{AR}=0.25$ and $0.50$, attributed to neglected substrate eddy-current effects and slightly lower actual substrate loss.
- **Factor decomposition:** As $\text{AR}$ increases from $0.1$ to $0.5$, the bottom-conductor footprint shrinks, enlarging $R_{\text{Si}}$ ($113.8\ \Omega \to 246.9\ \Omega$) and reducing $C_d$ ($95.1\ \text{fF} \to 42.2\ \text{fF}$) and $C_{\text{Si}}$ ($9.2\ \text{fF} \to 4.3\ \text{fF}$), which increases $R_p$ and decreases $C_p$ (Fig. 5).
- **Isolated AR effect ($\text{AR} = 10$ vs. $0.1$):** With $L_s$ and $R_s$ held equal, the high-$\text{AR}$ ($\text{AR}=10$) inductor achieves a $25\%$ higher peak $Q$ than $\text{AR}=0.1$ in the physical model (Fig. 6(a)), confirmed in trend by Sonnet 2.5-D EM simulations (Fig. 6(b)), due to slower roll-off of both substrate loss factor and self-resonance factor (Fig. 7).
- **Encapsulation feasibility:** Spin-on low-$k$ dielectric encapsulation primarily increases $C_s$ (affecting self-resonance factor rather than the dominant substrate loss factor), causing minimal $Q$ degradation in the multigigahertz band.

## Contributions

- Develops a closed-form physical equivalent-circuit model for 3-D solenoid inductors on standard silicon substrates, directly linking all nine single-$\pi$ circuit elements to geometric dimensions and material properties.
- Fabricates and characterizes CMOS-compatible ($\le 350^\circ\text{C}$) surface-micromachined Cu solenoid inductors across five aspect ratios from $0.2$ to $40\ \text{GHz}$ to validate the physical model.
- Quantifies the isolated impact of solenoid aspect ratio ($\text{AR}$) on substrate loss factor, self-resonance factor, and peak $Q$ using both the physical model and 2.5-D EM simulations.
- Evaluates the mechanical-support encapsulation trade-off, showing that low-$k$ dielectric encapsulation preserves high-$Q$ multigigahertz performance.

## Innovations

- Extends Yue et al.'s [5] planar-spiral physical model to 3-D solenoid topologies by explicitly formulating via-segment inductance/resistance/capacitance ($w_{\text{via}}$, $s_{\text{via}}$, $t_{\text{via}}$) and dual-level conductor-to-substrate capacitive coupling ($C_{d1}$ through air + polyimide vs. $C_{d2}$ through polyimide alone).
- Analysis: Isolates the pure geometric effect of aspect ratio ($\text{AR} = 10$ vs. $0.1$) at constant $L_s$ and $R_s$, decoupling substrate-coupling reduction from inductance scaling—a confounding factor in raw $\text{AR} = 0.10\text{–}0.50$ sweeps.

## Limitations and future work

- **Eddy-current omission:** The inductance model accounts only for wire self- and mutual-inductance and neglects silicon substrate eddy currents, causing slight overestimation of modeled $L$ near self-resonance for high-$\text{AR}$ devices.
- **High-AR fabrication & mechanical fragility:** $\text{AR} = 10$ was evaluated only via the physical model and 2.5-D EM simulation due to lack of fabricated high-AR samples; tall air-suspended solenoid structures require mechanical support/protection (e.g., spin-on low-$k$ polyimide or BCB encapsulation), which remains to be experimentally validated on these solenoids.
- **EM vs. model offset:** Sonnet 2.5-D EM simulations yield slightly lower peak $Q$ than the physical model (Fig. 6), indicating residual high-frequency loss mechanisms not fully captured by the lumped single-$\pi$ approximation.

## Research opportunity

- **Gap from prior art:** Planar spiral physical models [5] cannot capture vertical via segments or two-tier conductor heights, while prior solenoid studies [11]–[13], [16] relied on empirical IC-CAP fitting or EM sweeps without closed-form geometric design rules.
- **Gap from this paper:** The high-AR regime ($\text{AR} > 0.5$, up to $\text{AR} = 10$) and low-$k$ dielectric encapsulation were not experimentally fabricated/measured, substrate eddy-current inductance reduction was omitted, and the resistance proximity factor $k$ was empirically fixed to $1$.
- **Concrete opportunities:**
  - Analysis: Incorporate a frequency-dependent substrate eddy-current mutual-inductance/resistance term into Table I's $L_s$ and $R_p$ formulas to eliminate the near-resonance inductance discrepancy observed in Fig. 4(b) for $\text{AR}=0.25$ and $0.50$.
  - Analysis: Fabricate and measure encapsulated high-AR ($\text{AR} \ge 2$) Cu solenoid inductors using spin-on BCB or polyimide to experimentally verify both mechanical robustness and the predicted $<5\%$ $Q$ penalty from increased $C_s$.
  - Analysis: Extend the single-$\pi$ physical model to multi-turn differential solenoid transformers/baluns for millimeter-wave CMOS VCOs and PAs, using the closed-form equations as an analytical surrogate inside automated sizing/optimization loops.

## Pros and cons

### Pros

- Provides complete, transparent closed-form equations (Table I) with zero black-box fitting except $k=1$, enabling rapid geometry-to-$Q$ exploration without full-wave EM runs.
- Strong experimental validation across five fabricated geometries over a wide $0.2\text{–}40\ \text{GHz}$ bandwidth on standard lossy $1\ \Omega\cdot\text{cm}$ silicon.
- Cleanly separates substrate loss factor from self-resonance factor to explain *why* high-AR solenoids outperform low-AR ones even at identical $L_s$ and $R_s$.

### Cons

- Analysis: The empirical proximity/skin-effect factor $k = 1$ in $R_s$ is tuned to low-frequency data and does not capture frequency-dependent current crowding in closely spaced vias or bends.
- Analysis: No experimental silicon data is provided for $\text{AR} > 0.5$ or for encapsulated structures; the headline $+25\%$ peak-$Q$ claim at $\text{AR}=10$ rests on the physical model and 2.5-D EM simulation rather than hardware measurement.
- Analysis: Number of turns $n$ is not explicitly listed in Table II's dimension header (only $l_u, l_b$ vary across AR), making exact numerical reproduction of Table II require inferring $n$ from Fig. 1/Fig. 2.

## Benchmarks and tables

### Table I: CALCULATION FORMULAS OF THE INDUCTIVE, RESISTIVE, AND CAPACITIVE COMPONENTS IN THE EQUIVALENT CIRCUIT OF AN ON-CHIP SOLENOID INDUCTOR

Source page 2.  
Asset: [table_i.png](./tables/table_i.png) (image-only table in PDF; transcribed below).

| Element | Description | Formula |
|---------|-------------|---------|
| $L_s$ | Series inductance | $L_s = L_0 + L_{M1} + L_{M2}$ |
| $L_0$ | Self-inductance | $L_0 = \sum_i 2 l_i \left\{ \ln\left(\frac{2 l_i}{w_i + t_i}\right) + 0.50049 + \left(\frac{w_i + t_i}{3 l_i}\right) \right\}$ |
| $L_{M1}$ | Mutual inductance (parallel) | $L_{M1} = \sum_i 2 l_i \left\{ \ln\left[\frac{l_i}{G} + \left(1 + \frac{l_i^2}{G^2}\right)^{0.5}\right] - \left[1 + \frac{G^2}{l_i^2}\right]^{0.5} + \frac{G}{l_i} \right\}$, $\ln G = \ln p - \left\{ \left[\frac{1}{12(p/w_{\text{Cu}})^2}\right] + \left[\frac{1}{60(p/w_{\text{Cu}})^4}\right] + \left[\frac{1}{168(p/w_{\text{Cu}})^6}\right] + \dots \right\}$ |
| $L_{M2}$ | Mutual inductance (angled) | $L_{M2} = 2 \cos\varphi \left[ M_{\ell_u, \ell_b} - \frac{\Omega(t_{\text{via}} + t_{\text{Cu}})}{\sin\varphi} \right]$, $M_{\ell_u, \ell_b} = 2\cos\varphi \left[ \ell_u \tanh^{-1}\left(\frac{\ell_b}{\ell_u + p}\right) + \ell_b \tanh^{-1}\left(\frac{\ell_u}{\ell_b + p}\right) \right]$, $\Omega = \frac{\pi}{2} + \tan^{-1}\left[\frac{(t_{\text{via}} + t_{\text{Cu}})^2\cos\varphi + \ell_u \ell_b \sin^2\varphi}{(t_{\text{via}} + t_{\text{Cu}})R_{\ell_u}\sin\varphi}\right] - \tan^{-1}\left[\frac{(t_{\text{via}} + t_{\text{Cu}})\cos\varphi}{\ell_u\sin\varphi}\right] - \tan^{-1}\left[\frac{(t_{\text{via}} + t_{\text{Cu}})\cos\varphi}{\ell_b\sin\varphi}\right]$ |
| $R_s$ | Series resistance | $R_s = k\frac{(n+0.5)(\ell_u + \ell_b)}{2\sigma_{\text{Cu}}\delta(w_{\text{Cu}} + t_{\text{Cu}})} + k\frac{(2n+1)(t_{\text{via}} + t_{\text{Cu}})}{2\sigma_{\text{Cu}}\delta(2w_{\text{via}})}$, $\delta = \sqrt{\frac{1}{\pi\mu\sigma_{\text{Cu}}f}}$ |
| $C_s$ | Interwinding capacitance | $C_s = \varepsilon_0 \frac{(2n-1)(\ell_u + \ell_b)t_{\text{Cu}}}{(p - w_{\text{Cu}})} + \varepsilon_0 \frac{(n+0.5)\ell_u w_{\text{Cu}}}{(t_{\text{via}}^2 + (0.5p)^2)^{0.5}} + \varepsilon_0 \frac{(n+0.5)(w_{\text{via}}(2t_{\text{Cu}} + t_{\text{via}}) - 2 w_{\text{Cu}} t_{\text{Cu}})}{\ell_b} + \varepsilon_0 \frac{(2n-1)w_{\text{via}}(2t_{\text{Cu}} + t_{\text{via}})}{S_{\text{via}}}$ |
| $C_{d1}$ | Capacitance between upper conductor and Si substrate | $C_{d1} = \frac{1}{2}\left[\frac{(t_{\text{via}} + t_{\text{Cu}})}{\varepsilon_0(n+0.5)\cdot w_{\text{Cu}}\cdot l_u} + \frac{t_p}{\varepsilon_0 \varepsilon_p (n+0.5)\cdot w_{\text{Cu}}\cdot l_u}\right]^{-1}$ |
| $C_{d2}$ | Capacitance between bottom conductor and silicon substrate | $C_{d2} = \frac{1}{2}\varepsilon_0\varepsilon_p \frac{((n+0.5)\cdot w_{\text{Cu}}\cdot l_b + (2n+1)\cdot w_{\text{via}}^2)}{t_p}$ |
| $R_{\text{Si}}$ | Substrate resistance | $R_{\text{Si}} = 2\rho_{\text{Si}} \frac{t_{\text{Si}}}{((n+0.5)\cdot w_{\text{Cu}}\cdot l_b + (2n+1)\cdot w_{\text{via}}^2)}$ |
| $C_{\text{Si}}$ | Substrate capacitance | $C_{\text{Si}} = \frac{1}{2}\varepsilon_0\varepsilon_{\text{Si}} \frac{((n+0.5)\cdot w_{\text{Cu}}\cdot l_b + (2n+1)\cdot w_{\text{via}}^2)}{t_{\text{Si}}}$ |

Note: $n$ = number of turns, $\sigma$ = conductivity, $\rho$ = resistivity, $\delta$ = skin depth, $f$ = frequency, $\mu$ = permeability, $\varepsilon_0$ = permittivity.

### Table II: NUMERICAL RESULTS OF THE CALCULATED CIRCUIT COMPONENTS IN A SOLENOID INDUCTOR AND THE MATERIAL PROPERTIES AND PHYSICAL DIMENSIONS EMPLOYED

Source page 3.  
Asset: [table_ii.png](./tables/table_ii.png) (image-only table in PDF; transcribed below).

**Material properties:** $\sigma_{\text{Cu}} = 4.17\times 10^5\ \Omega^{-1}\cdot\text{cm}^{-1}$, $\rho_{\text{Si}} = 1\ \Omega\cdot\text{cm}$, $\varepsilon_p = 3.3$, $\varepsilon_{\text{Si}} = 11.9$.  
**Dimensions:** $p = 90\ \mu\text{m}$, $t_{\text{Cu}} = 10\ \mu\text{m}$, $w_{\text{Cu}} = 20\ \mu\text{m}$, $w_{\text{via}} = 50\ \mu\text{m}$, $s_{\text{via}} = 40\ \mu\text{m}$, $t_{\text{via}} = 40\ \mu\text{m}$, $t_p = 15\ \mu\text{m}$, $t_{\text{Si}} = 525\ \mu\text{m}$.

| AR | $l_u$ | $l_b$ | $L_s$ | $R_s$ @2GHz | $C_s$ | $C_d$ | $R_{\text{Si}}$ | $C_{\text{Si}}$ |
|----|-------|-------|-------|-------------|-------|-------|---------------|-----------------|
| 0.10 | $472\ \mu\text{m}$ | $453\ \mu\text{m}$ | $2.41\ \text{nH}$ | $1.59\ \Omega$ | $25.8\ \text{fF}$ | $95.1\ \text{fF}$ | $113.8\ \Omega$ | $9.2\ \text{fF}$ |
| 0.13 | $368\ \mu\text{m}$ | $351\ \mu\text{m}$ | $1.9\ \text{nH}$ | $1.23\ \Omega$ | $21.8\ \text{fF}$ | $81.1\ \text{fF}$ | $133.1\ \Omega$ | $7.9\ \text{fF}$ |
| 0.17 | $263\ \mu\text{m}$ | $250\ \mu\text{m}$ | $1.45\ \text{nH}$ | $0.84\ \Omega$ | $17.9\ \text{fF}$ | $67.6\ \text{fF}$ | $158.3\ \Omega$ | $6.7\ \text{fF}$ |
| 0.25 | $159\ \mu\text{m}$ | $152\ \mu\text{m}$ | $1.05\ \text{nH}$ | $0.66\ \Omega$ | $14.1\ \text{fF}$ | $54.2\ \text{fF}$ | $195.5\ \Omega$ | $5.4\ \text{fF}$ |
| 0.50 | $66\ \mu\text{m}$ | $54\ \mu\text{m}$ | $0.7\ \text{nH}$ | $0.35\ \Omega$ | $10.3\ \text{fF}$ | $42.2\ \text{fF}$ | $246.9\ \Omega$ | $4.3\ \text{fF}$ |

## Figures

### Figure 1: (a) Scanning electron microscope micrograph. (b) Process sequences of the solenoid inductors on silicon substrates.

![Figure 1](./figures/figure_01.png)

*Page 1. Interpretation: (a) SEM micrograph of the fabricated air-suspended 3-D Cu solenoid inductor with coplanar test pads ($500\ \mu\text{m}$ scale bar). (b) Five-step surface-micromachining process flow (A–E) using polyimide isolation, Cu seed layer, three photoresist molds, and electroplated Cu bottom wires, vias, and top wires, defining width $W$ and height $H$.*

### Figure 2: Schematic diagram of an on-chip solenoid inductor.

![Figure 2](./figures/figure_02.png)

*Page 1. Interpretation: 3-D geometric and parasitic circuit schematic showing upper/bottom wire lengths ($\ell_u$, $\ell_b$), pitch $p$, wire width/thickness ($w_{\text{Cu}}$, $t_{\text{Cu}}$), via dimensions ($w_{\text{via}}$, $s_{\text{via}}$, $t_{\text{via}}$), skew angle $\varphi$, polyimide/silicon thicknesses ($t_p$, $t_{\text{Si}}$), and lumped elements ($L_s$, $R_s$, $C_s$, $C_{d1}$, $C_{d2}$, $R_{\text{Si}}$, $C_{\text{Si}}$).*

### Figure 3: Single-$\pi$ equivalent circuit for the solenoid inductor on silicon substrate.

![Figure 3](./figures/figure_03.png)

*Page 2. Interpretation: Full nine-element single-$\pi$ equivalent circuit (left) with $C_{d1}$, $C_{d2}$, $R_{\text{Si}}$, and $C_{\text{Si}}$, and its reduced parallel-$R_p, C_p$ shunt representation (right) used to derive closed-form $Q$ and $L$.*

### Figure 4: Plots of: (a) quality factor and (b) inductance with respect to frequency for the solenoid inductors with different AR values.

![Figure 4](./figures/figure_04.png)

*Page 4. Interpretation: Measured (symbols) vs. modeled (solid lines) $Q$ and $L$ from $0.2$ to $40\ \text{GHz}$ for $\text{AR} = 0.10, 0.13, 0.17, 0.25, 0.50$. Peak $Q$ rises from $\sim 17$ to $>32$ and $f_{\text{SR}}$ increases with AR; modeled $L$ slightly exceeds measurement near self-resonance for higher AR.*

### Figure 5: Plots of: (a) substrate loss factor and self-resonance factor and (b) distributed components $R_p$ and $C_p$ with respect to frequency for the solenoid inductors with increasing AR values from 0.1 to 0.5.

![Figure 5](./figures/figure_05.png)

*Page 5. Interpretation: (a) Substrate loss factor rolls off faster with frequency than self-resonance factor, and both improve as AR increases from $0.1$ to $0.5$. (b) Higher AR increases $R_p$ and decreases $C_p$ across $0\text{–}40\ \text{GHz}$.*

### Figure 6: Plots of the modeled quality factors of the $\text{AR} = 0.1$ and $\text{AR} = 10$ solenoid inductors with respect to frequency. (a) Physical model. (b) EM simulations.

![Figure 6](./figures/figure_06.png)

*Page 5. Interpretation: Comparison of $\text{AR}=10$ (solid) vs. $\text{AR}=0.1$ (dashed) at matched $L_s$ and $R_s$. The physical model predicts a $25\%$ higher peak $Q$ for $\text{AR}=10$; Sonnet 2.5-D EM simulations show slightly lower absolute $Q$ but confirm the same trend.*

### Figure 7: Plots of the substrate loss factor and self-resonance factor with respect to frequency for the inductors with $\text{AR} = 0.1$ and $10$.

![Figure 7](./figures/figure_07.png)

*Page 6. Interpretation: At equal $L_s$ and $R_s$, $\text{AR}=10$ maintains substantially higher substrate loss factor and self-resonance factor than $\text{AR}=0.1$ across $0\text{–}20\ \text{GHz}$ due to reduced substrate coupling.*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported |
| Data | Not reported |
| Supplement | Not reported |

## References

1. M. J. Yu, H. H. Wu, and Y. J. Chan, "900 MHz/1.8 GHz thin-film microwave bandpass filter," in *Proc. Asia–Pacific Microw. Conf.*, Dec. 1999, pp. 686–689 DOI: not found `[error]`
2. E. C. Park, S. H. Baek, T. S. Song, J. B. Yoon, and E. Yoon, "Performance comparison of 5 GHz VCOs integrated by CMOS compatible high Q MEMS inductors," in *IEEE MTT-S Int. Microw. Symp. Dig.*, Jun. 2003, pp. 721–724 DOI: [10.1109/mwsym.2003.1212473](https://doi.org/10.1109/mwsym.2003.1212473) `[resolved]`
3. Y. E. Chen, Y. K. Yoon, J. Laskar, and M. Allen, "A 2.4 GHz integrated CMOS power amplifier with micromachined inductors," in *IEEE MTT-S Int. Microw. Symp. Dig.*, May 2001, pp. 523–526 DOI: not found `[error]`
4. J. W. M. Rogers, V. Levenets, C. A. Pawlowicz, N. G. Tarr, T. J. Smy, and C. Plett, "Post-processed Cu inductors with application to a completely integrated 2-GHz VCO," *IEEE Trans. Electron Devices*, vol. 48, no. 6, pp. 1284–1287, Jun. 2001 DOI: not found `[error]`
5. C. P. Yue, C. Ryu, J. Lau, T. H. Lee, and S. S. Wong, "A physical model for planar spiral inductors on silicon," in *Int. Electron Devices Meeting Tech. Dig.*, Dec. 1996, pp. 155–158 DOI: not found `[error]`
6. C. P. Yue and S. S. Wong, "On-chip spiral inductors with patterned ground shields for Si-based RF ICs," *IEEE J. Solid-State Circuits*, vol. 33, no. 5, pp. 743–752, May 1998 DOI: not found `[error]`
7. X. Huo, K. J. Chen, and P. C. H. Chan, "Silicon-based high-Q inductors incorporating electroplated copper and low-K BCB dielectric," *IEEE Electron Device Lett.*, vol. 23, no. 6, pp. 520–522, Sep. 2002 DOI: not found `[error]`
8. H. Jiang, Y. Wang, J. L. A. Yeh, and N. C. Tien, "On chip spiral inductors suspended over deep copper-lined cavities," *IEEE Trans. Microw. Theory Tech.*, vol. 48, no. 12, pp. 2415–2423, Dec. 2000 DOI: not found `[error]`
9. C. B. Sia, B. H. Ong, K. W. Chan, K. S. Yeo, J. G. Ma, and M. A. Do, "Physical layout design optimization of integrated spiral inductors for silicon-based RFIC applications," *IEEE Trans. Electron Devices*, vol. 52, no. 12, pp. 2559–2567, Dec. 2005 DOI: [10.1109/ted.2005.859638](https://doi.org/10.1109/ted.2005.859638) `[resolved]`
10. W. B. Kuhn and N. M. Ibrahim, "Analysis of current crowding effects in multiturn spiral inductors," *IEEE Trans. Microw. Theory Tech.*, vol. 49, no. 1, pp. 31–39, Jan. 2001 DOI: [10.1109/22.899959](https://doi.org/10.1109/22.899959) `[resolved]`
11. J. B. Yoon, B. K. Kim, C. H. Han, E. Yoon, and C. K. Kim, "Surface micromachined solenoid on-Si and on-glass inductors for RF applications," *IEEE Electron Device Lett.*, vol. 20, no. 9, pp. 487–489, Sep. 1999 DOI: not found `[error]`
12. C. S. Lin, Y. K. Fang, S. F. Chen, C. Y. Lin, M. C. Hsieh, C. M. Lai, T. H. Chou, and C. H. Chen, "A deep submicrometer CMOS process compatible high-Q air-gap solenoid inductor with laterally laid structure," *IEEE Electron Device Lett.*, vol. 26, no. 3, pp. 160–162, Mar. 2005 DOI: not found `[error]`
13. C. H. Chen, Y. K. Fang, C. W. Yang, and C. S. Tang, "A deep submicron CMOS process compatible suspending high-Q inductor," *IEEE Electron Device Lett.*, vol. 22, no. 11, pp. 522–523, Nov. 2001 DOI: [10.1109/55.962650](https://doi.org/10.1109/55.962650) `[resolved]`
14. H. Ronkainen, H. Kattelus, E. Tarvainen, T. Riihisaari, M. Andersson, and P. Kuivalainen, "IC compatible planar inductors on silicon," *Proc. Inst. Elect. Eng.—Circuits, Devices, Syst.*, vol. 144, no. 1, pp. 29–35, Feb. 1997 DOI: [10.1049/ip-cds:19970748](https://doi.org/10.1049/ip-cds:19970748) `[resolved]`
15. A. C. Watson, D. Melendy, P. Francis, K. Hwang, and A. Weisshaar, "A comprehensive compact-modeling methodology for spiral inductors in silicon-based RFICs," *IEEE Trans. Microw. Theory Tech.*, vol. 52, no. 3, pp. 849–857, Mar. 2004 DOI: [10.1109/tmtt.2004.823594](https://doi.org/10.1109/tmtt.2004.823594) `[resolved]`
16. C. M. Tai and C. N. Liao, "High-quality solenoid inductors on silicon wafers," in *Proc. Int. Commun., Circuits, Syst. Conf.*, Jun. 2006, pp. 866–869 DOI: not found `[error]`
17. J. B. Yoon, Y. S. Choi, B. I. Kim, Y. Eo, and E. Yoon, "CMOS-compatible surface-micromachined suspended-spiral inductors for multigigahertz silicon RF ICs," *IEEE Electron Device Lett.*, vol. 23, no. 10, pp. 591–593, Oct. 2002 DOI: [10.1109/led.2002.803767](https://doi.org/10.1109/led.2002.803767) `[resolved]`
18. H. M. Greenhouse, "Design of planar rectangular microelectronic inductors," *IEEE Trans. Parts, Hybrids, Packag.*, vol. PHP-10, no. 2, pp. 101–109, Jun. 1974 DOI: [10.1109/tphp.1974.1134841](https://doi.org/10.1109/tphp.1974.1134841) `[resolved]`
19. Y. K. Koutsoyannopoulos and Y. Papananos, "Systematic analysis and modeling of integrated inductors and transformers in RF IC design," *IEEE Trans. Circuits Syst. II, Analog Digit. Signal Process.*, vol. 47, no. 8, pp. 699–713, Aug. 2000 DOI: not found `[error]`
20. F. W. Grover, *Inductance Calculations*. New York: Van Nostrand, 1946 DOI: not found `[error]`
21. Y. S. Choi and J. B. Yoon, "Experimental analysis of the effect of metal thickness on the quality factor in integrated spiral inductors for RF ICs," *IEEE Electron Device Lett.*, vol. 25, no. 2, pp. 76–79, Feb. 2004 DOI: not found `[error]`
22. R. F. Dana and Y. L. Chow, "The current distribution and AC resistance of a microstrip structure," *IEEE Trans. Microw. Theory Tech.*, vol. 38, no. 9, pp. 1268–1277, Sep. 1990 DOI: not found `[error]`
23. Y. S. Choi, E. Yoon, and J. B. Yoon, "Encapsulation of the micromachined air-suspended inductors," in *IEEE MTT-S Int. Microw. Symp. Dig.*, Jun. 2003, pp. 1637–1640 DOI: [10.1109/mwsym.2003.1210452](https://doi.org/10.1109/mwsym.2003.1210452) `[resolved]`
## Extraction notes

- Pass 0: scaffold; extract figures/tables; `audit_manifest.json` generated
- Pass 0.5: `verify_caption_crops.py` passed (exit 0)
- Pass 1: initial draft (UTF-8)

### Pass 2 audit log:

- Page 1: Verified bibliographic info (Title, Authors Chih-Ming Tai and Chien-Neng Liao, National Tsing-Hua University, IEEE TMTT Vol. 55 No. 12 Dec. 2007 pp. 2579–2585, DOI 10.1109/TMTT.2007.910069), Abstract, Keywords, Introduction prior art [1]–[10], and Figs. 1–2 captions and embeds.
- Page 2: Verified remaining Introduction [11]–[16], Table I caption and image-only formulas, and Fig. 3 (single-$\pi$ equivalent circuit) caption and embed.
- Page 3: Verified Table II caption and all numerical/material/dimension cells, Section II Experiment (p-type $1\ \Omega\cdot\text{cm}$ Si, $15\ \mu\text{m}$ polyimide $\varepsilon_p=3.3$, $10/40/10\ \mu\text{m}$ Cu, HP 8510C VNA $0.2\text{–}40\ \text{GHz}$, Eqs. (1)–(2)), and Section III Modeling start ($L_s$, $R_s$ formula).
- Page 4: Verified $k=1$ fitting note, $C_s/C_{d1}/C_{d2}/R_{\text{Si}}/C_{\text{Si}}$ descriptions, Eqs. (3)–(6), Section IV Results and Discussion start, and Fig. 4 ($Q$ and $L$ vs. frequency for AR = 0.10–0.50) caption and embed.
- Page 5: Verified substrate loss factor $\omega$-dependence discussion, $R_p/C_p$ trends (Fig. 5), isolated $\text{AR}=0.1$ vs. $\text{AR}=10$ comparison via physical model and Sonnet 2.5-D EM (Fig. 6), and both Fig. 5 and Fig. 6 captions and embeds.
- Page 6: Verified Fig. 7 caption and embed, encapsulation discussion (low-$k$ polyimide / BCB [23]), Section V Conclusion ($+25\%$ peak $Q$ for $\text{AR}=10$ vs. $0.1$), and References [1]–[19].
- Page 7: Verified References [20]–[23] (23 total) and author biographies.

### Pass 3 accuracy audit:

- Verified: Author names/order, affiliations, venue, year, vol/issue/pages, and DOI (`10.1109/TMTT.2007.910069`) match PDF page 1 exactly.
- Verified: All 7 figure captions and PNGs visually inspected against PDF pages; every PNG includes its `Fig. N.` caption and complete artwork with no header or neighbor bleed.
- Verified: All formulas in Table I and Eqs. (1)–(6) checked against rendered PDF pages 2–4; all numeric cells in Table II (material properties, 8 physical dimensions, 5 AR rows $\times$ 8 columns) checked cell-by-cell against `tables/table_ii.png`.
- Verified: `resolve_dois.py --write-md` executed; all 23 references have Crossref-resolved DOI links or explicit `DOI: not found [unresolved]` (`references_enriched.json` written).
- Corrected: None needed after Pass 1 transcription from rendered page images.

### Pass 3: Figure selection

Review `figures/candidates/` for each figure; confirm or update via `select_figure.py`.

- Fig. 1: `c_column_raster` — complete SEM micrograph, 5-step process flow A–E, legend, and full 2-line caption; no header bleed.
- Fig. 2: `c_column_raster` — complete 3D solenoid schematic with all geometric/circuit labels and caption.
- Fig. 3: `c_column_raster` — complete single-$\pi$ equivalent circuit (9-element and reduced $R_p/C_p$) and caption.
- Fig. 4: `c_column_raster` — complete $Q$ and $L$ vs. frequency plots (a, b) with legend and caption.
- Fig. 5: `z_manual` — manual clip covering full 3-line caption and both subplots without header bleed.
- Fig. 6: `e_near_caption_drawing` — excludes running header while keeping full physical model and EM plots and caption.
- Fig. 7: `c_column_raster` — complete substrate loss and self-resonance factor plot for AR=0.1 and 10 with caption.

### Pass 3: Table extraction

- `verify_table_extraction.py` reported Table I and Table II as `skipped (0/0 cells, ratio=0)` because both tables are embedded as raster images (`extraction_method: image_only`, `needs_manual_review: true`). Both tables were manually transcribed and verified cell-by-cell against `tables/table_i.png` and `tables/table_ii.png`.
