# Parameters Extraction and Modeling for Planar Spiral Inductor on Si–SiO2 Substrates by DDM for Conformal Modules

## Bibliographic information

| Field | Value |
|-------|-------|
| Title | Parameters Extraction and Modeling for Planar Spiral Inductor on Si–SiO2 Substrates by DDM for Conformal Modules |
| Authors | Ji-Xiang Zhao, Jun-Fa Mao (Senior Member, IEEE) |
| Affiliations | Department of Electronic Engineering, Shanghai Jiao Tong University, Shanghai 200030, China (J.-X. Zhao also Associate Professor at Taiyuan University of Technology, Taiyuan, Shanxi, China) |
| Venue | IEEE Transactions on Microwave Theory and Techniques |
| Venue type | journal |
| Year | 2003 |
| Volume / issue / pages | Vol. 51, No. 6, pp. 1763–1766 (June 2003) |
| Paper DOI | [10.1109/TMTT.2003.812581](https://doi.org/10.1109/TMTT.2003.812581) |
| arXiv | Not applicable |
| URL | https://doi.org/10.1109/TMTT.2003.812581 |
| Keywords | Conformal module, domain decomposition method (DDM), planar spiral inductors, quality factor |
| Open access | No (IEEE Xplore subscription; authorized licensed copy downloaded Dec 7, 2026) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- **Problem:** Existing numerical, empirical, and physical models for planar spiral inductors on lossy $\text{Si–SiO}_2$ substrates lack simple closed-form formulas suitable for rapid RF design and optimization.
- **Method:** Decompose square and circular spiral conductors into elementary quadrilateral subdomains (trapeziums and half-circular annuli), sum their analytical conformal modules via the domain decomposition method (DDM) to map the spiral onto an equivalent uniform microstrip of length $l$ and width $w_{\text{eq}} = l/m(Q)$, and evaluate a two-port transmission-line quality factor $Q_f$.
- **Main result:** Closed-form DDM expressions achieve 1.9%–3.8% average relative error in $Q$ against measured square spiral inductors ($t_m = 1, 2, 3\ \mu\text{m}$, ~10% peak deviation) and 2.8%–5.1% average relative error against measured 0.6-$\mu\text{m}$ CMOS circular spiral inductors, while DDM truncation error itself is bounded below 0.01% ($E = 0.0262$ on $m(Q) \approx 315.8$).
- **Significance:** Eliminates explicit mutual-inductance/capacitance summation across turns and provides an analytical, geometry-parameterized $Q$ model extendable to arbitrary planar spirals whose subdomains admit conformal modules.

## Problem statement

Monolithic planar spiral inductors on $\text{Si–SiO}_2$ substrates are critical passive components in integrated RF transceivers, where accurate modeling of both conductor losses and lossy silicon substrate effects is essential for maximizing quality factor $Q$. Existing modeling approaches—full-wave or quasi-static numerical solvers, empirical curve-fitting formulas, and lumped physical equivalent-circuit models—either require heavy computation (including complex mutual coupling across turns) or lack simple, accurate closed-form expressions relating layout geometry and stackup parameters to $Q$.

## Motivation

For rapid design-space exploration and circuit optimization of RF front-ends, designers need closed-form analytical expressions that capture metal thickness $t_m$, trace width $w$, spacing $s$, number of turns $N$, oxide thickness $t_{\text{ox}}$, silicon thickness $t_{\text{Si}}$, and substrate resistivity $\rho$ without invoking full-wave EM simulation or intricate Schwarz–Christoffel conformal mapping of multi-turn spirals. Transforming the multi-turn spiral into an equivalent straight microstrip line via DDM conformal modules offers a tractable analytical path to compute series impedance, shunt substrate admittance, and frequency-dependent $Q$.

## Prior art

The paper builds on and contrasts with four threads of prior work:

- **Inductor physical/empirical/eddy-current models ([1]–[4]):** Tang and Chow [1] derived square-spiral inductance formulas via duality and synthetic asymptotes; Yue and Wong [2] developed physical lumped-element models for silicon spiral inductors (providing the square-inductor measurements reused here); Pieters et al. [3] modeled high-$Q$ inductors in thin-film multilayer technologies; Niknejad and Meyer [4] analyzed eddy-current substrate losses in monolithic inductors and transformers. Aguilera et al. [13] provided the 0.6-$\mu\text{m}$ CMOS circular-inductor measurements used for comparison.
- **Domain decomposition for conformal modules ([5]–[8]):** Papamichael and Stylianopoulos [5], [6] established the DDM additivity theorem and exponential error bounds for conformal modules of elongated quadrilaterals; Bowman [7] gave elliptic-function/conformal-module expressions for elementary shapes; Howell and Trefethen [8] introduced modified Schwarz–Christoffel parameter extraction for elongated regions.
- **Microstrip on $\text{Si–SiO}_2$ transmission-line formulas ([9]–[12]):** Ymeri et al. [9] supplied the closed-form frequency-dependent series impedance $Z$ on conductive silicon substrates; Hasegawa et al. [10] provided slow-wave/microstrip characteristic impedance $Z_0$ on $\text{Si–SiO}_2$; Wheeler [11] and Gupta et al. [12] provided effective dielectric constant and finite-thickness strip width ($w_e$) corrections.

## Category of work

Primary: `circuit-theory`  
Secondary: `modeling-algorithm`  
Note: Analytical conformal-module domain decomposition and transmission-line modeling for passive on-chip spiral inductors (`modeling-algorithm` is a kebab-case `{topic}-algorithm` tag added for passive electromagnetic/circuit parameter extraction).

## Method / approach

The modeling flow maps a planar spiral conductor of width $w$, spacing $s$, thickness $t_m$, and total length $l$ over a horizontally infinite $\text{SiO}_2$ ($t_{\text{ox}}$) and lossy Si ($t_{\text{Si}}$, conductivity $\sigma$) stackup to an equivalent straight microstrip line:

1. **Conformal module and DDM decomposition:** A Jordan quadrilateral $Q := \{\Omega; z_1, z_2, z_3, z_4\}$ has conformal module $m(Q)$ equal to the aspect ratio $h$ of the conformally equivalent rectangle $R_h = (0,1) \times (0,h)$. Partitioning $Q$ into $n$ subdomains $Q_1, \dots, Q_n$ at cross-cuts gives the DDM approximation:
   $$m(Q) = \sum_{i=1}^{n} m(Q_i) \tag{1}$$
2. **Elementary subdomain modules:** For a right-trapezium $T_l$ with $\pi/4$ mitered end and a half-circular annulus $A$ with inner/outer radii $r, R$:
   $$m(T_l) = \frac{2l - w}{2w} - \frac{1}{\pi}\log 2 \quad (l \gg w), \qquad m(A) = \frac{\pi}{\log R - \log r} \tag{2, 3}$$
   Applying (1) and (2) to an $N$-turn square spiral with $Q_2$–$Q_{n-1}$ symmetric trapeziums yields:
   $$m^s(Q) = \frac{4N(d_{\text{out}} - w)}{w} + \frac{(1 + 2N - 8N^2)(s + w)}{2w} - \frac{8N}{\pi}\log 2 \tag{4}$$
   $$d_{\text{out}} = d_{\text{in}} + (2N - 1)(s + w) \tag{5}$$
   For an $N$-turn circular spiral:
   $$m^c(Q) = \pi \sum_{i=0}^{2N-1} \frac{1}{\ln\left(1 + \frac{2w}{d_{\text{in}} + i(w + s)}\right)} \tag{6}$$
   with DDM error bound [6]:
   $$E = 4.41\left[\exp(-2\pi m(Q_1)) + \sum_{j=3}^{n} \exp(-2\pi m(Q_j))\right] \tag{7}$$
3. **Equivalent microstrip impedance and substrate model:** Mapping the spiral to a straight microstrip of length $l$ and equivalent width $w_{\text{eq}} = l/m(Q)$ (assuming $t_{\text{Si}} \gg w, t_m, t_{\text{ox}}$ and $l \gg l/m(Q)$), the per-unit-length series impedance $Z$ and substrate skin depth $\delta$ are [9]:
   $$Z = \frac{1}{\sigma_m w_{\text{eq}} t_m} + \frac{j\omega\mu}{2\pi}\ln\left(\frac{2t_{\text{eq}} + (1 - j)\delta}{r_{\text{eq}}}\right), \qquad \delta = \frac{1}{\sqrt{\pi \mu f \sigma}} \tag{8, 9}$$
   where $r_{\text{eq}} = (l/m(Q) + t_m)/4$, $t_{\text{eq}} = t_{\text{ox}} + (t_m - l/m(Q))/4$, and $\sigma_m$ is the conductor conductivity.
4. **Characteristic impedance and finite-thickness corrections:** From [10]–[12]:
   $$Z_0 = Z_{0\infty}\left(1 + \frac{j\sigma}{4\pi f \varepsilon_0 \varepsilon_{\text{Si}}}\right), \qquad Z_{0\infty} = \frac{120\pi}{\sqrt{\varepsilon_{\text{so}}^+}}\frac{(t_{\text{ox}} + t_{\text{Si}})^+}{w_e} \tag{10, 11}$$
   with effective mixed dielectric $\varepsilon_{\text{so}}^+ = \varepsilon_{\text{SiO}}^+ \frac{(t_{\text{ox}} + t_{\text{Si}})^+}{t_{\text{ox}}^+}$, $\varepsilon_{\text{SiO}}^+ = \frac{1+\varepsilon_{\text{SiO}}}{2} - \frac{1-\varepsilon_{\text{SiO}}}{2}\left(1 + 10\frac{t_{\text{ox}}}{w_e}\right)^{-1/2}$ (Eqs. 12–13), $t^+/w_e$ piecewise in (14), and finite-thickness width $w_e$ in (15) (note: printed Eq. (15) writes $w_{\text{eq}} - \sigma_m$ in the paper, likely a typographical artifact; see Extraction notes).
5. **Two-port network and quality factor:** Modeling the unit section as a $\Gamma$-network (Fig. 3) with shunt admittance $Y = Z/Z_0^2$ (Eq. 16) gives the two-port admittance matrix:
   $$[Ym] = \frac{1}{Z}\begin{bmatrix} ZY + 1 & -1 \\ -1 & 1 \end{bmatrix}, \qquad Q_f = \frac{\text{Im}\left(\frac{1}{Ym_{11}}\right)}{\text{Re}\left(\frac{1}{Ym_{11}}\right)} \tag{17, 18}$$

## Experimental setup

The paper performs analytical model evaluation against two previously published measured inductor datasets rather than fabricating new silicon:

- **Square spiral inductor benchmark (vs. Yue & Wong [2]):** Aluminum spiral, $N = 7$ turns, width $w = 13\ \mu\text{m}$, spacing $s = 13\ \mu\text{m}$, outer dimension $d_{\text{out}} = 300\ \mu\text{m}$, three metal thicknesses $t_m = 1, 2, 3\ \mu\text{m}$; $\text{SiO}_2$ thickness $t_{\text{ox}} = 4.5\ \mu\text{m}$; Si substrate thickness $t_{\text{Si}} = 150\ \mu\text{m}$ with resistivity $\rho = 10\ \Omega\cdot\text{cm}$; DDM decomposition into $n = 29$ subdomains; evaluated over $0$–$10\ \text{GHz}$ (measurements up to $5\ \text{GHz}$).
- **Circular spiral inductor benchmark (vs. Aguilera et al. [13]):** Aluminum spirals in a conventional $0.6\text{-}\mu\text{m}$ three-metal-layer CMOS process on $\text{Si–SiO}_2$ substrate with resistivity $\rho = 1 \sim 10\ \Omega\cdot\text{cm}$; three geometries ($e_1$: $d_{\text{in}} = 2 \times 75\ \mu\text{m}$, $w = 12\ \mu\text{m}$, $s = 1.5\ \mu\text{m}$, $N = 3$; $e_2$: $d_{\text{in}} = 2 \times 89\ \mu\text{m}$, $w = 12\ \mu\text{m}$, $s = 1.5\ \mu\text{m}$, $N = 4$; $e_3$: $d_{\text{in}} = 2 \times 90\ \mu\text{m}$, $w = 12\ \mu\text{m}$, $s = 1.5\ \mu\text{m}$, $N = 4$); evaluated at $1.272, 1.575, 1.86, 2.4\ \text{GHz}$ and $Q_{\max}$.
- **Metrics:** Quality factor $Q$ versus frequency, peak quality factor $Q_{\max}$ and its frequency, average relative error (%), and theoretical DDM conformal-module error $E$.

## Results summary

- **Square spiral inductor ($N=7$, $t_m = 1, 2, 3\ \mu\text{m}$):** Computed $Q_f$ closely tracks measurements from [2] across rising ($<2\ \text{GHz}$) and substrate-loss-dominated roll-off ($2$–$5\ \text{GHz}$) regions, with average relative errors of **1.9%** ($t_m = 1\ \mu\text{m}$), **3.4%** ($t_m = 2\ \mu\text{m}$), and **3.8%** ($t_m = 3\ \mu\text{m}$). Peak $Q_f$ deviates from measurement by roughly **10%** (model overpredicts $Q_{\max}$ for $t_m = 1, 2, 3\ \mu\text{m}$ in Fig. 4).
- **Circular spiral inductors ($e_1, e_2, e_3$):** Average relative error between DDM simulations and measurements from [13] is **4%** ($e_1$), **2.8%** ($e_2$), and **5.1%** ($e_3$). Simulated $Q_{\max}$ is consistently $5.4$–$5.6$ vs. measured $5.3$–$5.9$ at $1.9$–$3\ \text{GHz}$.
- **Error attribution:** For the $n=29$ square spiral, Eq. (19) gives $E = 0.0262$ with $315.7721 \le m(Q) \le 315.8245$, proving DDM conformal-module error contributes $< 0.01\%$ to $Q_f$. The authors conclude the dominant error arises from the quasi-static conformal-mapping approximation and the infinitely-long equivalent microstrip assumption, and prove that placing crosscuts solely at spiral corners minimizes DDM error (finer subdivision worsens or does not help accuracy).

## Contributions

- Applied the domain decomposition method (DDM) for conformal modules to transform planar square and circular spiral inductors on $\text{Si–SiO}_2$ substrates directly into an equivalent straight microstrip line, avoiding complex Schwarz–Christoffel mapping.
- Derived closed-form analytical expressions for the total conformal module of square ($m^s(Q)$, Eq. 4) and circular ($m^c(Q)$, Eq. 6) spiral inductors and combined them with $\text{Si–SiO}_2$ microstrip series impedance and characteristic impedance formulas to obtain a closed-form two-port transmission-line quality factor $Q_f$ (Eq. 18).
- Quantified DDM decomposition error rigorously ($E = 0.0262$, $<0.01\%$ impact on $Q_f$) and established the optimal corner-only crosscut rule.
- Validated the model against published experimental square and circular CMOS spiral inductor measurements [2], [13], achieving 1.9%–5.1% average relative error.

## Innovations

- **Conformal-module spiral-to-strip reduction:** Replaces turn-by-turn partial self/mutual inductance and inter-turn capacitance matrices with a single scalar conformal module $m(Q)$ summed over elementary trapeziums and half-annuli, collapsing the 2D spiral layout into an equivalent width $w_{\text{eq}} = l/m(Q)$.
- *Analysis:* Unlike empirical monomials or numerical PEEC/EM solvers, this formulation preserves an analytical error bound (Eq. 7) inherited from Papamichael–Stylianopoulos DDM theory, separating geometric approximation error ($<0.01\%$) from electromagnetic quasi-static modeling error (~10% at $Q_{\max}$).
- *Analysis:* Because Eq. (1) is modular over arbitrary non-overlapping subdomains with known $m(Q_i)$, the framework generalizes directly to octagonal, differential, or tapped spirals if analytical corner modules are available.

## Limitations and future work

- **Quasi-static approximation:** Conformal mapping is limited to quasi-static field analysis, which the authors identify as the primary source of the ~10% peak $Q$ discrepancy and high-frequency deviations.
- **Infinitely long line assumption:** Treating the equivalent microstrip of length $l$ as infinitely long neglects end/port discontinuities and finite-length reflections.
- **Subdomain limitation:** Extending to arbitrary spiral shapes requires known analytical conformal modules for each subdomain geometry.
- *Analysis:* The collapsed 1D transmission-line model yields $Q_f$ from $Ym_{11}$ but does not explicitly verify full two-port $S$-parameters, effective inductance $L_{\text{eff}}(f)$, self-resonant frequency (SRF) accuracy, or inter-turn capacitive/magnetic proximity coupling when $s \ll w$ (where $w_{\text{eq}} = l/m(Q)$ averages out non-uniform inner-turn current crowding and inter-turn fringe capacitance).
- *Analysis:* The paper assumes a uniform ground plane beneath a thick Si substrate ($t_{\text{Si}} \gg w, t_m, t_{\text{ox}}$) and omits patterned ground shields (PGS), multi-layer metal stacks, and underpass vias.

## Research opportunity

<!-- Agent synthesis: gaps from prior art, gaps from this paper, concrete follow-on ideas for our lab -->

1. **Gap from prior art:** Numerical EM and multi-turn PEEC/Yue–Wong [2] models accurately capture mutual inductance and substrate eddy currents [4] at the cost of large parameter counts or simulation runtime, while simplified formulas [1] focus primarily on inductance rather than coupled conductor+substrate $Q(f)$.
2. **Gap from this paper:** The DDM model collapses the entire spiral into a single uniform microstrip with scalar $m(Q)$ and verifies only $Q_f$ (not $L_{\text{eff}}$, $R_{\text{eff}}$, or 2-port $S_{21}/S_{12}$) on single-layer square ($N=7$) and circular ($N=3,4$) coils up to $5\ \text{GHz}$, relies on quasi-static microstrip formulas [9]–[12], and contains typographical ambiguities in Eq. (12) and Eq. (15) ($w_{\text{eq}} - \sigma_m$) that impede blind re-implementation.
3. **Concrete opportunities:**
   - *Analysis:* **Extend DDM conformal modules to octagonal, differential, and tapped/transformer topologies:** Derive closed-form $m(Q_i)$ for $\pi/8$ octagonal mitered corners and coupled parallel strips so `inductor_pcell` can analytically pre-screen non-pixelated 1–2 layer inductor and transformer motifs before openEMS 3D FDTD runs.
   - *Analysis:* **Audit and benchmark $L(f)$, $R(f)$, and SRF alongside $Q(f)$:** Re-implement Eqs. (1)–(18) (resolving the Eq. 15 $w_{\text{eq}} - \sigma_m$ typo via [11], [12]) and benchmark extracted $L_{\text{eff}}$ and $f_{\text{SRF}}$ against openEMS 3D FDTD across tight-spacing ($s/w < 0.25$) and wide-trace regimes to map where inter-turn capacitance and eddy-current crowding break the uniform-strip equivalence.
   - *Analysis:* **Finite-length & multi-turn port-to-port 2-port extension:** Replace the infinite-line $\Gamma$-section (Fig. 3, Eq. 17) with a distributed cascade (or $ABCD$ chain) per subdomain $Q_i$ and include inter-turn coupling $C_{\text{turn}}$ and underpass parasitics to model asymmetric 2-port behavior and SRF accurately above $5\ \text{GHz}$.
   - *Analysis:* **Multi-layer / PGS substrate correction:** Couple the DDM $m(Q)$ geometric mapping with multilayer Green's function or patterned-ground-shield effective-permittivity models for modern BEOL IC stackups (e.g., IHP SG13G2).

## Pros and cons

<!-- Agent assessment — not author claims. Distinct from Contributions and Limitations. -->

### Pros

- **High analytical compactness:** Reduces an $N$-turn 2D planar spiral on $\text{Si–SiO}_2$ to closed-form expressions (Eqs. 4–6, 8–18) with zero matrix inversion or numerical meshing.
- **Rigorous geometric error bound:** Uses Papamichael–Stylianopoulos DDM theory (Eq. 7, Eq. 19) to prove the domain-decomposition error on $m(Q)$ is $< 0.01\%$, isolating physics approximations from geometric splitting error.
- **Reasonable accuracy across two topologies:** Achieves 1.9%–5.1% average relative error on $Q(f)$ across both square ($t_m = 1$–$3\ \mu\text{m}$) and circular ($N=3,4$) CMOS spirals using experimental data from independent groups [2], [13].
- **Clear design-insight rule:** Demonstrates mathematically why corner-only crosscuts maximize accuracy and why excessive subdomain splitting hurts DDM convergence.

### Cons

- **Peak-$Q$ and roll-off mismatch (~10% at $Q_{\max}$):** In Fig. 4, the model consistently overestimates $Q_{\max}$ for $t_m = 2, 3\ \mu\text{m}$ and underpredicts high-frequency $Q$ at $4$–$5\ \text{GHz}$ for $t_m = 1\ \mu\text{m}$, and in Table I overpredicts $Q$ at $2.4\ \text{GHz}$ for $e_2$ ($5.4$ vs. $5$) and $e_3$ ($5.2$ vs. $4.5$).
- **Analysis:** **Missing $L$, $R$, and SRF validation:** Only $Q_f$ is compared against measurements; effective inductance $L(f)$, series resistance, and self-resonant frequency are never tabulated or plotted, leaving users unable to judge whether $L$ accuracy matches $Q$ accuracy.
- **Analysis:** **Equations contain typographical ambiguities and unspecified inputs:** Eq. (15) prints $w_{\text{eq}} - \sigma_m$ (dimensionally mixing length and conductivity, likely a typo from [11]/[12]), Eq. (12) omits the definition of $(t_{\text{ox}} + t_{\text{Si}})^+$ vs. $t_{\text{ox}}^+$ (referenced via Eq. 14's generic $t^+/w_e$), and exact $\sigma_m$, $\varepsilon_{\text{SiO}}$, $\varepsilon_{\text{Si}}$ values used in Section III are not listed, reducing direct reproducibility.
- **Analysis:** **Limited applicability to modern multi-layer / differential coils:** The single-strip transformation cannot distinguish differential excitation, center taps, underpasses, or metal-stack thickness variations without substantial extension.

## Benchmarks and tables

### Table I: MEASURED AND SIMULATED RESULTS FOR THE CIRCULAR INDUCTOR

Source page 4.  
Image clip: [table_i.png](./tables/table_i.png) (image-only table in source PDF; transcribed and verified cell-by-cell from PNG).

| Ref. | 1.272 GHz Meas. | 1.272 GHz Sims. | 1.575 GHz Meas. | 1.575 GHz Sims. | 1.86 GHz Meas. | 1.86 GHz Sims. | 2.4 GHz Meas. | 2.4 GHz Sims. | $Q_{\max}$ Freq. [GHz] | $Q_{\max}$ Meas. | $Q_{\max}$ Sims. | Average relative error [%] |
|------|-----------------|-----------------|-----------------|-----------------|----------------|----------------|---------------|---------------|------------------------|------------------|------------------|----------------------------|
| $e_1$ | 4 | 4.2 | 4.4 | 4.6 | 5 | 4.9 | 5.6 | 5.4 | 3 | 5.9 | 5.6 | 4 |
| $e_2$ | 4.6 | 4.8 | 5.2 | 5.2 | 5.4 | 5.4 | 5 | 5.4 | 2 | 5.5 | 5.4 | 2.8 |
| $e_3$ | 4.9 | 4.8 | 5.1 | 5.2 | 5.2 | 5.4 | 4.5 | 5.2 | 1.9 | 5.3 | 5.4 | 5.1 |

*Geometries from Table I footnote:*
- $e_1$: $d_{\text{in}} = 2 \times 75\ \mu\text{m}$, $w = 12\ \mu\text{m}$, $s = 1.5\ \mu\text{m}$, $N = 3$
- $e_2$: $d_{\text{in}} = 2 \times 89\ \mu\text{m}$, $w = 12\ \mu\text{m}$, $s = 1.5\ \mu\text{m}$, $N = 4$
- $e_3$: $d_{\text{in}} = 2 \times 90\ \mu\text{m}$, $w = 12\ \mu\text{m}$, $s = 1.5\ \mu\text{m}$, $N = 4$

*Description:* Comparison of measured [13] and DDM-simulated quality factor $Q$ at four frequencies ($1.272$–$2.4\ \text{GHz}$), $Q_{\max}$ magnitude and frequency, and average relative error across three $0.6\text{-}\mu\text{m}$ CMOS circular spiral inductors.

## Figures

### Figure 1: On-chip inductor and its transformation by the DDM for conformal modules. (a) Square spiral inductor on $\text{Si–SiO}_2$ substrate. (b) Circular spiral inductor on $\text{Si–SiO}_2$ substrate. (c) Microstrip structure obtained from (a) and (b) by DDM for conformal modules.

![Figure 1](./figures/figure_01.png)

*Page 2. Interpretation: Illustrates how $n$-subdomain DDM decompositions of square ($\Omega_1 \dots \Omega_n$, width $w$, spacing $s$, $d_{\text{in}}, d_{\text{out}}$) and circular planar spirals on a $\text{SiO}_2$ ($t_{\text{ox}}$) / Si ($t_{\text{Si}}$) substrate map to a single straight microstrip line of length $l$, width $l/m$, and thickness $t_m$.*

### Figure 2: (a) Trapezium sub-domain. (b) Half-circular annulus sub-domain.

![Figure 2](./figures/figure_02.png)

*Page 2. Interpretation: Defines the two canonical building-block subdomains used in Eqs. (2)–(6): a $\pi/4$-angle trapezium of width $w$ and length $l$, and a half-circular annulus of width $w$ between inner radius $r$ and outer radius $R$.*

### Figure 3: Transmission-line model.

![Figure 3](./figures/figure_03.png)

*Page 3. Interpretation: Two-port $\Gamma$-section equivalent circuit with per-unit-length series impedance $Z$ and shunt admittance $Y = Z/Z_0^2$ used to compute the admittance matrix $[Ym]$ (Eq. 17) and quality factor $Q_f$ (Eq. 18).*

### Figure 4: Quality factor of the square inductor with difference metal thickness versus frequency.

![Figure 4](./figures/figure_04.png)

*Page 3. Interpretation: Compares DDM-simulated $Q_f$ curves against measured data from [2] over $0$–$10\ \text{GHz}$ for a 7-turn square Al spiral ($t_m = 1, 2, 3\ \mu\text{m}$), showing close agreement below $2\ \text{GHz}$ and ~10% peak-$Q$ deviation (caption preserves verbatim PDF typo "difference").*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported |
| Data | Previously published measurements from [2] and [13]; no raw S-parameter files provided |
| Supplement | Not reported |

## References

1. W. C. Tang and Y. L. Chow, "Inductance formula of a square spiral inductor on grounded substrate by duality and synthetic asymptote," in *IEEE MTT-S Int. Microwave Symp. Dig.*, 2002, pp. 2069–2072 DOI: [10.1109/mwsym.2002.1012276](https://doi.org/10.1109/mwsym.2002.1012276) `[resolved]`
2. C. P. Yue and S. S. Wong, "Physical modeling of spiral inductors on silicon," *IEEE Trans. Electron Devices*, vol. 47, pp. 560–568, Mar. 2000 DOI: [10.1109/16.824729](https://doi.org/10.1109/16.824729) `[resolved]`
3. P. Pieters et al., "Accurate modeling of high-Q spiral inductors in thin film multiplayer technology for wireless telecommunication applications," *IEEE Trans. Microwave Theory Tech.*, vol. 49, pp. 589–599, Apr. 2001 DOI: [10.1109/22.915431](https://doi.org/10.1109/22.915431) `[resolved]`
4. A. M. Niknejad and R. G. Meyer, "Analysis of eddy-current losses over conductive substrates with applications to monolithic inductors and transformers," *IEEE Trans. Microwave Theory Tech.*, vol. 49, pp. 166–176, Jan. 2001 DOI: [10.1109/22.900004](https://doi.org/10.1109/22.900004) `[resolved]`
5. N. Papamichael and N. S. Stylianopoulos, "On the theory and application of a domain decomposition method for computing conformal modules," *J. Comput. Appl. Math.*, vol. 50, pp. 33–50, 1994 DOI: [10.1016/0377-0427(94)90288-7](https://doi.org/10.1016/0377-0427(94)90288-7) `[resolved]`
6. N. Papamichael and N. S. Stylianopoulos, "The asymptotic behavior of conformal modules of quadrilaterals with applications to the estimation of resistance values," *Constr. Approx.*, vol. 15, pp. 109–134, 1999 DOI: [10.1007/s003659900100](https://doi.org/10.1007/s003659900100) `[resolved]`
7. F. Bowman, *Introduction to Elliptic Functions*. London, U.K.: English Univ. Press, 1953 DOI: not found `[unresolved]`
8. L. H. Howell and L. N. Trefethen, "A modified Schwarz–Christoffel transformation for elongated regions," *SIAM J. Sci. Stat. Comput.*, vol. 11, no. 5, pp. 928–949, Sept. 1990 DOI: [10.1137/0911054](https://doi.org/10.1137/0911054) `[resolved]`
9. H. Ymeri et al., "Accurate analytic expressions for frequency-dependent inductance and resistance of single on-chip interconnects on conductive silicon substrate," *Phys. Lett. A*, vol. 293, pp. 195–198, 2002 DOI: [10.1016/s0375-9601(01)00820-9](https://doi.org/10.1016/s0375-9601(01)00820-9) `[resolved]`
10. H. Hasegawa, M. Furukawa, and H. Yanai, "Properties of microstrip line on Si–SiO2 system," *IEEE Trans. Microwave Theory Tech.*, vol. MTT-19, pp. 869–881, Nov. 1971 DOI: [10.1109/tmtt.1971.1127658](https://doi.org/10.1109/tmtt.1971.1127658) `[resolved]`
11. H. A. Wheeler, "Transmission-line properties of strip on a dielectric sheet on a plane," *IEEE Trans. Microwave Theory Tech.*, vol. MTT-25, pp. 631–647, Aug. 1977 DOI: [10.1109/tmtt.1977.1129179](https://doi.org/10.1109/tmtt.1977.1129179) `[resolved]`
12. K. C. Gupta, R. Garg, and I. J. Bahl, *Microstrip Lines and Slot-Lines*, 2nd ed. Dedham, MA: Artech House, 1996 DOI: not found `[unresolved]`
13. J. Aguilera, J. de Nó, A. García-Alonso, F. Oehler, H. Hein, and J. Sauerer, "A guide for on-chip inductor design in a conventional CMOS process for RF applications," [Online]. Available: http://www.amwireless.com/archives 2001/v13n10/v13n10 pg56.pdf DOI: not found `[unresolved]`
## Extraction notes

- Pass 0: scaffold; extract figures/tables; `audit_manifest.json` generated (4 pages, 4 figure captions, 1 table caption).
- Pass 0.5: `verify_caption_crops.py` initially flagged flush edges on Fig. 1, Fig. 2, and Table I; resolved using `render_pdf_clip.py --white-pad 12` (`figure_01_z_manual.png`, `figure_02_z_manual.png`, `table_i.png`), separating Fig. 1's 2-line caption from Fig. 2 and including Table I's 2-line footnote, plus updating `caption_bbox_pt` for Fig. 1 where the embedded `SiO2` subscript raster truncated automated caption bounds. Re-ran `verify_caption_crops.py` -> OK (exit 0).
- Pass 1: initial draft (UTF-8); note custom `{topic}-algorithm` category tag `modeling-algorithm` added as secondary tag.
- Note on source equations: PDF text extraction dropped mathematical symbols (rendered as embedded equation glyphs/images); all equations (1)–(19) were transcribed directly from full-page renders (`audit_pages/page01_render.png`–`page04_render.png`). Also note Eq. (15) in the original PDF prints `w_eq - \sigma_m` (likely a typesetting error for `t_m` or similar in [11]/[12]), and Ref. [3] prints "multiplayer" instead of "multilayer" in the original PDF.

### Pass 2 audit log:

- Page 1: fig_caps=[] table_caps=[] raster_imgs=[1]; Pass 2 — Verified title, authors (Ji-Xiang Zhao, Jun-Fa Mao), SJTU affiliation, IEEE TMTT Vol. 51 No. 6 (June 2003, p. 1763), DOI `10.1109/TMTT.2003.812581`, grant footnotes, abstract, Index Terms, Section I motivation/prior art [1]–[4], and Section II DDM equations (1)–(3) and first part of (4) against `page01_render.png`.
- Page 2: fig_caps=[1, 2] table_caps=[] raster_imgs=[11]; Pass 2 — Verified `### Figure 1:` and `### Figure 2:` captions and embeds, tail of Eq. (4), Eqs. (5)–(11), microstrip transformation definitions ($w_{\text{eq}}, r_{\text{eq}}, t_{\text{eq}}, \delta$), and assumptions ($t_{\text{Si}} \gg w, t_m, t_{\text{ox}}$, $l \gg l/m(Q)$) against `page02_render.png`.
- Page 3: fig_caps=[3, 4] table_caps=[] raster_imgs=[7]; Pass 2 — Verified `### Figure 3:` and `### Figure 4:` captions and embeds, Eqs. (12)–(19), square inductor parameters ($N=7, w=s=13\ \mu\text{m}, d_{\text{out}}=300\ \mu\text{m}, t_m=1,2,3\ \mu\text{m}, \rho=10\ \Omega\cdot\text{cm}, t_{\text{Si}}=150\ \mu\text{m}, t_{\text{ox}}=4.5\ \mu\text{m}, n=29$), circular inductor substrate $\rho=1\sim 10\ \Omega\cdot\text{cm}$, error percentages (1.9%, 3.4%, 3.8%, ~10% peak; 4%, 2.8%, 5.1%; $E=0.0262$, $315.7721 \le m(Q) \le 315.8245$), and three error sources against `page03_render.png`.
- Page 4: fig_caps=[] table_caps=[I] raster_imgs=[3]; Pass 2 — Verified `### Table I:` caption, all 3 data rows ($e_1, e_2, e_3$) and 2-line footnote, corner-crosscut conclusion, Section IV Conclusion, all 13 References [1]–[13], and author biographies (confirming J.-X. Zhao's Taiyuan University of Technology appointment) against `page04_render.png`.

### Pass 3 accuracy audit:

- Verified: Bibliographic fields (title, authors, affiliations, IEEE TMTT Vol. 51 No. 6 pp. 1763–1766 June 2003, DOI `10.1109/TMTT.2003.812581`), all 19 equations from page renders, all numeric geometry/error figures (square $1.9\%, 3.4\%, 3.8\%$; circular $4\%, 2.8\%, 5.1\%$; $E = 0.0262$ and $315.7721 \le m(Q) \le 315.8245$), and every cell of Table I (`4, 4.2, 4.4, 4.6, 5, 4.9, 5.6, 5.4, 3, 5.9, 5.6, 4` for $e_1$; `4.6, 4.8, 5.2, 5.2, 5.4, 5.4, 5, 5.4, 2, 5.5, 5.4, 2.8` for $e_2$; `4.9, 4.8, 5.1, 5.2, 5.2, 5.4, 4.5, 5.2, 1.9, 5.3, 5.4, 5.1` for $e_3$) plus Table I footnote dimensions against `tables/table_i.png`.
- Corrected: Re-clipped `figure_01.png`, `figure_02.png`, and `table_i.png` with 12 px white padding to eliminate flush edges, Fig. 1 caption truncation, Fig. 1 caption bleed into Fig. 2, and Table I footnote truncation; expanded Ref. [6] author placeholder `——` to `N. Papamichael and N. S. Stylianopoulos` for DOI resolution; preserved verbatim PDF typos in Fig. 4 caption ("difference") and Ref. [3] ("multiplayer") while noting Eq. (15) typographical anomaly ($w_{\text{eq}} - \sigma_m$).

### Pass 3: Figure selection

- Fig. 1: `z_manual` — manual clip (`[35, 46, 560, 368]` + 12 px white pad) captures all three subfigures (a)–(c) and the complete 2-line caption without bottom truncation (`f_near_caption_full_drawing` clipped the right side and line 2; `b_full_width_vector` had flush bottom ink).
- Fig. 2: `z_manual` — manual clip (`[35, 370, 288, 531]` + 12 px white pad) captures both sub-domains (a)–(b) and the full caption while excluding Fig. 1's caption line at the top (`a_column_vector` and `c_column_raster` both bled into Fig. 1's caption).
- Fig. 3: `e_near_caption_drawing` — tight left-column transmission-line schematic + full caption with clean white margins.
- Fig. 4: `c_column_raster` — complete right-column $Q$-vs-frequency plot with legend and full 2-line caption, clean margins and no neighbor bleed.

### Pass 3: Table extraction

- Table I: `extraction_method: image_only`, `needs_manual_review: true` (`table_i.png` was rendered as a raster grid in the PDF). Re-clipped `table_i.png` with 12 px white pad (`[105, 56, 488, 268]`) so both footnote lines ($e_1, e_2, e_3$) are completely visible, and transcribed/verified every header and numeric cell manually from `tables/table_i.png`.
