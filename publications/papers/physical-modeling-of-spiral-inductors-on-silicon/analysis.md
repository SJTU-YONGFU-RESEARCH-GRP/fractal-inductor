# Physical Modeling of Spiral Inductors on Silicon

## Bibliographic information

| Field | Value |
|-------|-------|
| Authors | C. Patrick Yue, S. Simon Wong |
| Affiliations | Center for Integrated Systems, Stanford University, Stanford, CA 94305 USA (C. P. Yue is now with T-Span Systems Corporation, Palo Alto, CA 94304 USA) |
| Venue | IEEE Transactions on Electron Devices |
| Venue type | journal |
| Year | 2000 |
| Volume / issue / pages | Vol. 47, No. 3, pp. 560–568 (March 2000) |
| Paper DOI | [10.1109/16.824729](https://doi.org/10.1109/16.824729) |
| arXiv | Not applicable |
| URL | https://doi.org/10.1109/16.824729 |
| Keywords | Eddy currents, inductor model, on-chip inductors, quality factor, self resonance, substrate loss |
| Open access | No (IEEE Xplore licensed) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- Presents a compact, scalable 9-element physical $\pi$-equivalent circuit model ($L_s$, $R_s$, $C_s$, and two shunt $C_{\text{ox}}$–$(R_{\text{Si}} \parallel C_{\text{Si}})$ branches) for planar spiral inductors on silicon.
- Derives closed-form/algorithmic parameter expressions from layout geometry and process parameters, incorporating Greenhouse mutual-inductance summation, exponential skin-depth effective thickness $t_{\text{eff}}$ for $R_s$, spiral–underpass overlap capacitance $C_s$, and MOS-microstrip silicon substrate parasitics.
- Demonstrates through 2-D FEM simulations (1 GHz) that lateral proximity effect between coplanar turns is $<1\%$ while stacked-metal proximity effect increases resistance by $50\%$, explaining why connecting three $1\text{-}\mu\text{m}$ Al layers in parallel yields the same $Q$ as a single $3\text{-}\mu\text{m}$ Al layer.
- Validates model scalability across Cu vs. Al metallization, $1\text{–}3\,\mu\text{m}$ thickness, $2.5\text{–}6.0\,\mu\text{m}$ oxide thickness, $6\text{–}10\,\Omega\text{-cm}$ silicon substrates, outer dimensions ($300\text{–}550\,\mu\text{m}$), and 15 published gold-on-high-resistivity-Si inductors ($200\,\Omega\text{-cm}$, Ashby et al. [7]), and applies constant-$Q$ contour plots to optimize layout under area constraints.

## Problem statement

Silicon-based RF integrated circuits (RF ICs) increasingly rely on monolithic planar spiral inductors, yet conventional IC process design kits lack standard, scalable equivalent circuit models for on-chip inductors comparable to those available for transistors, resistors, and capacitors. Existing modeling approaches—based on full-wave numerical EM solvers, empirical curve fitting, or closed-form inductance approximations—are either too computationally expensive for iterative circuit optimization or lack physical scalability across wide ranges of layout dimensions and semiconductor process parameters.

Specifically, physical modeling of silicon spiral inductors is difficult because high-frequency performance—especially quality factor $Q$ and self-resonant frequency—is governed by interacting distributed phenomena: self and mutual magnetic inductance across multi-turn segments, frequency-dependent eddy currents (skin and proximity effects) in finite-thickness conductors, capacitive feedthrough at spiral–underpass crossovers, oxide isolation capacitance, and conductive/capacitive loss in the semiconducting silicon substrate.

## Motivation

Rapid growth in silicon RF IC applications (wireless transceivers, LNAs, VCOs, matching networks) demands predictive inductor design and co-optimization within strict die-area budgets. Without a physical, geometry- and process-scalable circuit model, designers cannot systematically evaluate trade-offs between series ohmic loss (which dominates at low frequencies and favors larger footprints with wider traces) and silicon substrate loss / self-resonance (which dominate at GHz frequencies and penalize large inductor area), nor can they quantify the payoff of process modifications such as copper metallization, thicker metals, multi-level parallel spirals, or thicker field oxides.

## Prior art

The paper situates its contribution relative to three lines of prior work:

- **Experimental silicon inductor demonstrations and empirical/numerical models ([1]–[12]):** Prior demonstrations in Si, BiCMOS, SiGe, and CMOS ([1]–[5]) established viability of on-chip inductors, while modeling efforts ([6]–[12]) primarily relied on numerical EM extraction, curve fitting, or narrow empirical formulas that lack broad geometric/process scalability. Notably, Ashby et al. [7] reported high-$Q$ gold inductors on $200\,\Omega\text{-cm}$ silicon; Crols et al. [8] and Long and Copeland [9] developed analytical/monolithic inductor models; Niknejad and Meyer [10] addressed inductor/transformer analysis; Lutz et al. [11] and Lescot et al. [12] studied lossy and epi substrate effects.
- **Inductance formulas ([14]–[18]):** Grover [14] compiled wire self/mutual inductance tables; Greenhouse [15] formulated the segment-by-segment rectangular spiral summation algorithm adopted here; Terman [16], Li [17], and Lee [18] provided simpler empirical closed-form inductance expressions that sacrifice accuracy relative to Greenhouse [15].
- **Skin/proximity effects and substrate microstrip modeling ([19]–[32]):** Wheeler [19] and Tegopoulos and Kriezis [20] established skin/eddy current theory, and Pucel et al. [22], Faraji-Dana and Chow [23], and Eo and Eisenstadt [24] modeled microstrip current crowding toward the ground plane. Crossover capacitance draws on Jansen et al. [25] and Wiemer and Jansen [26]. Silicon substrate MOS-microstrip modeling builds on Ho and Mullick [27], Hasegawa et al. [28], Hughes and White [29], and Yuan et al. [30], while substrate eddy currents and patterned ground shields were examined by Yue and Wong in [31] and [32]. This journal paper expands on the authors' earlier 1996 IEDM conference paper [13].

## Category of work

Primary: `circuit-theory`  
Secondary: `circuit-design`  
Note: Compact physical lumped-element modeling, electromagnetic/substrate loss analysis, and $Q$-contour layout optimization methodology for planar silicon spiral inductors.

## Method / approach

The paper models a planar spiral inductor on silicon using a symmetric $\pi$-topology lumped physical equivalent circuit (**Fig. 1(c)**) comprising:

1. **Series branch:** Series inductance $L_s$ in series with frequency-dependent series resistance $R_s$, shunted by feedthrough series capacitance $C_s$.
2. **Two identical shunt substrate branches** (split equally between the two ports): oxide capacitance $C_{\text{ox}}$ in series with the parallel combination of silicon substrate resistance $R_{\text{Si}}$ and substrate capacitance $C_{\text{Si}}$.

### Series Inductance ($L_s$)
Using Grover's formulas [14] and the Greenhouse algorithm [15], total spiral inductance sums the self-inductance of every straight segment and the positive/negative mutual inductances between all parallel segment pairs (orthogonal segments have zero mutual inductance). For an $N$-turn square spiral, there are $4N$ self-inductance terms, $2N(N-1)$ positive mutual-inductance terms, and $2N^2$ negative mutual-inductance terms:

$$L_{\text{self}} = 2l \left(\ln \frac{2l}{w + t} + 0.5 + \frac{w + t}{3l}\right) \tag{1}$$

where $L_{\text{self}}$ is in $\text{nH}$ and wire length $l$, width $w$, and thickness $t$ are in $\text{cm}$ (invalid when cross-section $w+t \gtrsim 2l$). Mutual inductance between two parallel wires of length $l$ ($\text{cm}$) is:

$$M = 2lQ \tag{2}$$

$$Q = \ln\left[\frac{l}{\text{GMD}} + \sqrt{1 + \left(\frac{l}{\text{GMD}}\right)^2}\right] - \sqrt{1 + \left(\frac{\text{GMD}}{l}\right)^2} + \frac{\text{GMD}}{l} \tag{3}$$

where the geometric mean distance $\text{GMD}$ between wires of width $w$ and pitch $d$ (in $\text{cm}$) is approximated as:

$$\ln \text{GMD} = \ln d - \frac{w^2}{12d^2} - \frac{w^4}{60d^4} - \frac{w^6}{168d^6} - \frac{w^8}{360d^8} - \frac{w^{10}}{660d^{10}} - \cdots \tag{4}$$

and $M = k\sqrt{L_1 L_2}$ (Eq. 5). When turn-to-turn pitch $d$ is fixed, $M$ is nearly independent of wire width $w$, making total inductance insensitive to metal etch variation.

### Series Resistance ($R_s$)
At RF, eddy currents (skin effect and proximity effect) constrict current toward the conductor bottom surface above the ground plane. Skin depth is:

$$\delta = \sqrt{\frac{\rho}{\pi \mu f}} \tag{6}$$

Using 2-D FEM simulations (Maxwell 2D [21]) at $1\,\text{GHz}$ for three $20\,\mu\text{m}\times 1\,\mu\text{m}$ wires:
- **Side-by-side ($2\,\mu\text{m}$ spacing, Fig. 4(a)):** Mutual coupling is $k=0.76$ (adjacent) and $k=0.65$ (outer); mutual resistances in Eq. (8) are $15\,\Omega/\text{m}$ vs. $1961\text{–}2012\,\Omega/\text{m}$ self resistance ($<1\%$ proximity contribution), so coplanar proximity effect is neglected at $1\,\text{GHz}$.
- **Stacked ($1\,\mu\text{m}$ vertical separation, Fig. 4(b)):** Mutual coupling is $k > 0.97$; mutual resistances in Eq. (10) are $489\text{–}498\,\Omega/\text{m}$ vs. $2004\text{–}2012\,\Omega/\text{m}$ self resistance, raising total wire resistance to $\sim 3000\,\Omega/\text{m}$ ($50\%$ higher than self resistance). Thus stacked proximity effect cannot be ignored.

Treating spiral segments as microstrip lines with exponentially decaying current density $J = J_0 e^{-x/\delta}$ from the bottom surface (Eq. 11) and integrating over wire thickness $t$ yields effective thickness $t_{\text{eff}}$ (Eqs. 12–13) and series resistance (Eq. 14):

$$t_{\text{eff}} = \delta \cdot \left(1 - e^{-t/\delta}\right), \qquad R = \frac{\rho \cdot l}{w \cdot t_{\text{eff}}} \tag{13–14}$$

where $l$ is the total length of all spiral segments.

### Series Capacitance ($C_s$)
Adjacent turns are nearly equipotential, so inter-turn crosstalk capacitance is negligible compared to the overlap capacitance between the spiral and the center-tap underpass (except possibly for very thick or multi-layer spirals). Modeling the $n$ crossovers of width $w$ separated by inter-metal oxide thickness $t_{\text{oxM1-M2}}$:

$$C_s = n \cdot w^2 \cdot \frac{\epsilon_{\text{ox}}}{t_{\text{oxM1-M2}}} \tag{15}$$

### Substrate Parasitics ($C_{\text{ox}}$, $C_{\text{Si}}$, $R_{\text{Si}}$)
For spiral lateral dimensions (hundreds of $\mu\text{m}$) much larger than oxide thickness and comparable to silicon thickness, the MOS microstrip model distributes parasitics equally to the two ends (factor of $2$ in Eqs. 16–18) proportional to total spiral metal area $l \cdot w$:

$$C_{\text{ox}} = \frac{1}{2} \cdot l \cdot w \cdot \frac{\epsilon_{\text{ox}}}{t_{\text{ox}}}, \qquad C_{\text{Si}} = \frac{1}{2} \cdot l \cdot w \cdot C_{\text{sub}}, \qquad R_{\text{Si}} = \frac{2}{l \cdot w \cdot G_{\text{sub}}} \tag{16–18}$$

where $C_{\text{sub}}$ and $G_{\text{sub}}$ are technology-dependent substrate capacitance and conductance per unit area extracted from measurement (valid for uniformly doped substrates; non-uniform profiles require cascaded $RC$ networks [30], and heavily doped epi substrates neglect substrate eddy currents below $\sim 3\,\text{GHz}$ [31]).

## Experimental setup

- **EM simulation tool:** Ansoft Maxwell 2D Parameter Extractor [21] (FEM) at $1\,\text{GHz}$ with an ideal infinite-conductivity ground plane placed $500\,\mu\text{m}$ below three wires ($w=20\,\mu\text{m}$, $t=1\,\mu\text{m}$, $s=2\,\mu\text{m}$ side-by-side or $1\,\mu\text{m}$ vertical separation).
- **Circuit simulation & extraction:** Two-port $S$-parameters of the 9-element physical model generated in SPICE and compared directly against de-embedded measurements from $150\,\text{MHz}$ to $3\text{–}10\,\text{GHz}$ using an HP8720B vector network analyzer and coplanar probes ([13], [32]).
- **Fabricated test structures (Stanford Nanofabrication Facility):**
  - Baseline ($S$-parameter verification, Fig. 5): 7 turns, $w=13\,\mu\text{m}$, $s=7\,\mu\text{m}$, $od=300\,\mu\text{m}$, $1\text{-}\mu\text{m}$ metal ($R_{\square}=30\,\text{m}\Omega/\square$), $4.5\text{-}\mu\text{m}$ oxide, $10\text{-}\Omega\text{-cm}$ Si.
  - Metal material sweep (Fig. 6): $1\text{-}\mu\text{m}$ Cu ($20\,\text{m}\Omega/\square$) vs. $1\text{-}\mu\text{m}$ Al ($30\,\text{m}\Omega/\square$), identical layout.
  - Metal thickness & scheme sweep (Fig. 7): $1\,\mu\text{m}$, $2\,\mu\text{m}$, $3\,\mu\text{m}$ Al, and 3 levels of $1\text{-}\mu\text{m}$ Al connected in parallel at the two ends.
  - Oxide thickness sweep (Fig. 8): $2.5\,\mu\text{m}$, $4.5\,\mu\text{m}$, and $6.0\,\mu\text{m}$ oxide.
  - Substrate resistivity sweep (Fig. 9): $10\,\Omega\text{-cm}$ Si ($C_{\text{sub}} = 1.6\times 10^{-3}\,\text{fF}/\mu\text{m}^2$, $G_{\text{sub}} = 4.0\times 10^{-8}\,\text{S}/\mu\text{m}^2$) vs. $6\,\Omega\text{-cm}$ Si ($C_{\text{sub}} = 6.0\times 10^{-3}\,\text{fF}/\mu\text{m}^2$, $G_{\text{sub}} = 1.6\times 10^{-7}\,\text{S}/\mu\text{m}^2$).
  - Layout dimension sweep at fixed $L=8\,\text{nH}$ (Fig. 10): $(od, w) = (550\,\mu\text{m}, 41\,\mu\text{m})$, $(400\,\mu\text{m}, 24\,\mu\text{m})$, and $(300\,\mu\text{m}, 13\,\mu\text{m})$.
  - Literature benchmark (Fig. 11): 15 inductors from Ashby et al. [7] fabricated with $4.5\,\mu\text{m}$ Au on $\sim 200\,\Omega\text{-cm}$ silicon ($w = 5, 9, 14, 19, 24\,\mu\text{m}$).
  - Design methodology case study (Fig. 12): $8\text{-nH}$ $\{N=7, w=13\,\mu\text{m}, s=7\,\mu\text{m}, od=300\,\mu\text{m}\}$ and $2\text{-nH}$ $\{N=3, w=13\,\mu\text{m}, s=7\,\mu\text{m}, od=150\,\mu\text{m}\}$ evaluated at $0.6, 1.0, 1.6,$ and $3.0\,\text{GHz}$ within a $400\,\mu\text{m}\times 400\,\mu\text{m}$ area limit.

## Results summary

- **Broadband two-port accuracy:** Modeled $S_{11}$ and $S_{21}$ match de-embedded measurements across $150\,\text{MHz}\text{–}3\,\text{GHz}$ (Fig. 5), accurately capturing both inductive impedance and parasitic roll-off.
- **Metallization & skin/proximity effects:** Switching from Al ($30\,\text{m}\Omega/\square$) to Cu ($20\,\text{m}\Omega/\square$) boosts low-frequency $Q$, while high-frequency $Q$ curves converge to the same self-resonant frequency because substrate loss dominates independent of metal (Fig. 6). Thickening Al from $1\,\mu\text{m}$ to $2\,\mu\text{m}$ and $3\,\mu\text{m}$ improves $1\text{-GHz}$ $Q$ by $57\%$ and $81\%$, respectively, showing diminishing returns as skin depth ($\delta_{\text{Al}} = 2.8\,\mu\text{m}$ at $1\,\text{GHz}$) limits $t_{\text{eff}}$ to $0.84, 1.43,$ and $1.83\,\mu\text{m}$ (Fig. 7). Paralleling three $1\text{-}\mu\text{m}$ Al layers gives the same $Q$ as a single $3\text{-}\mu\text{m}$ Al layer due to strong inter-layer proximity effect ($k > 0.97$).
- **Oxide & substrate scaling:** Increasing oxide thickness ($2.5 \to 6.0\,\mu\text{m}$) raises peak $Q$ by reducing substrate coupling at intermediate frequencies, though $Q$ merges near self-resonance as $C_{\text{ox}}$ shorts out (Fig. 8). Lowering substrate resistivity ($10 \to 6\,\Omega\text{-cm}$) increases $C_{\text{sub}}$ ($1.6\times 10^{-3} \to 6.0\times 10^{-3}\,\text{fF}/\mu\text{m}^2$) and $G_{\text{sub}}$ ($4.0\times 10^{-8} \to 1.6\times 10^{-7}\,\text{S}/\mu\text{m}^2$), causing earlier $Q$ roll-off and lower $f_{\text{SR}}$ (Fig. 9).
- **Area vs. frequency trade-off & $Q$-contour design:** For fixed $8\,\text{nH}$, larger inductors ($550\,\mu\text{m}$) win below $\sim 0.7\,\text{GHz}$ (lower $R_s$), medium ($400\,\mu\text{m}$) peaks around $1\,\text{GHz}$, and smaller ($300\,\mu\text{m}$) dominates above $1.2\,\text{GHz}$ (lower substrate parasitics, Fig. 10). On $Q$-contour plots (Fig. 12), an $8\text{-nH}$ inductor at $1.6\,\text{GHz}$ achieves maximum $Q \approx 5.5$ at $od = 300\,\mu\text{m}$ (measured $5.2$) rather than at the $400\text{-}\mu\text{m}$ area limit; at $3.0\,\text{GHz}$, optimal $od$ shrinks to $220\,\mu\text{m}$ ($Q > 5$, whereas $od=300\,\mu\text{m}$ drops to measured $4.0$).
- **External benchmark & failure mode:** Across 15 inductors from Ashby et al. [7], model predictions agree closely for $w \le 14\,\mu\text{m}$ but overestimate $Q_{\text{peak}}$ by $\sim 20\%$ for wide lines ($w = 19, 24\,\mu\text{m}$) because lateral proximity effects become non-negligible when $w \gtrsim 20\,\mu\text{m}$ (Fig. 11).

## Contributions

- Formulates a 9-element lumped physical equivalent circuit model for planar spiral inductors on silicon ($L_s$, $R_s$, $C_s$, $C_{\text{ox}}$, $C_{\text{Si}}$, $R_{\text{Si}}$) whose element values are computed directly from layout geometry and process parameters without empirical curve fitting per inductor.
- Quantifies the relative roles of lateral vs. vertical proximity effects using 2-D FEM simulations and incorporates skin-depth current crowding via an analytical effective metal thickness $t_{\text{eff}}$ in $R_s$.
- Demonstrates physical scalability across metal material, thickness, multi-level parallel spirals, oxide thickness, substrate resistivity, and layout geometry, as well as independent verification against published high-$Q$ gold-on-silicon data [7].
- Introduces constant-$Q$ contour plots in the $(od, L)$ plane to enable systematic layout optimization of spiral inductors under inductance, frequency, and die-area constraints.

## Innovations

- **Analytical decoupling of lateral vs. vertical eddy-current proximity regimes:** Quantifies via 2-D FEM matrices (Eqs. 7–10) that coplanar proximity resistance is $<1\%$ at $1\,\text{GHz}$ for typical widths ($\le 20\,\mu\text{m}$), justifying a simple 1-D exponential skin-depth effective thickness $t_{\text{eff}}$ (Eq. 13) for single-layer spirals while rigorously explaining why stacked multi-layer parallel spirals ($k > 0.97$, $+50\%$ resistance) fail to outperform a single thick metal layer.
- **Process-invariant substrate extraction parameterization:** Expresses $C_{\text{ox}}$, $C_{\text{Si}}$, and $R_{\text{Si}}$ strictly in terms of total spiral area $l\cdot w$ and two technology-specific area densities ($C_{\text{sub}}, G_{\text{sub}}$), enabling a single substrate calibration to scale across arbitrary spiral layouts in the same process.
- **Analysis: Topology-level $Q$-contour design methodology:** Bridges compact modeling to RFIC synthesis by mapping the discrete layout space $\{N, w, s, od\}$ onto $(od, L)$ quality-factor contours per frequency, explicitly revealing non-monotonic optimal outer dimensions where using the maximum allowed chip area degrades both $Q$ and area efficiency.

## Limitations and future work

- **Lateral proximity effect for wide traces ($w \gtrsim 20\,\mu\text{m}$):** The model ignores coplanar proximity resistance, causing $\sim 20\%$ overestimation of $Q_{\text{peak}}$ for $19\text{–}24\,\mu\text{m}$ line widths in Ashby et al. [7]; the authors note the model must be improved to account for proximity effects when $w > 20\,\mu\text{m}$.
- **Inter-turn fringing capacitance in thick/multi-layer metals:** Eq. (15) considers only spiral–underpass overlap capacitance; the authors note that for thicker or multi-layer spirals, inter-turn fringing crosstalk capacitance becomes significant and should be included in $C_s$ (unless turn spacing is increased).
- **Uniformly doped substrate & no substrate eddy currents:** Eqs. (16–18) assume a uniformly doped silicon substrate and neglect magnetically induced substrate eddy currents. Non-uniform doping profiles require cascading additional parallel $RC$ networks [30], and heavily doped epitaxial substrates may exhibit eddy-current losses above $\sim 3\,\text{GHz}$ [31].
- **Single-layer square spiral scope:** The explicit term counts ($4N, 2N(N-1), 2N^2$) and contour study focus on planar rectangular/square spirals with a single underpass rather than octagonal, differential, or stacked-transformer geometries.

## Research opportunity

<!-- Agent synthesis: gaps from prior art, gaps from this paper, concrete follow-on ideas for our lab -->

- **Gap from prior art:** Earlier analytical models ([8], [9], [16]–[18]) either omitted skin/substrate loss coupling or relied on simplified inductance formulas, while full-wave EM simulations ([21]) were too slow for layout exploration. This work bridged physical accuracy and compact SPICE simulation up to $\sim 3\text{–}6\,\text{GHz}$.
- **Gap from this paper:** Several physical mechanisms were deliberately omitted or empirically parameterized: (1) lateral proximity effect for $w > 20\,\mu\text{m}$ (Fig. 11, $+20\%$ $Q$ error), (2) inter-turn fringing capacitance for thick/multi-layer metals, (3) closed-form physics for $C_{\text{sub}}$ and $G_{\text{sub}}$ (still empirically extracted per technology rather than derived from doping/thickness), (4) substrate eddy-current loop coupling on heavily doped/epi substrates $> 3\,\text{GHz}$, and (5) extension beyond square single-ended spirals to octagonal, symmetric differential, and patterned-ground-shield (PGS) topologies.
- **Concrete opportunities for our lab:**
  - *Analysis:* Incorporate a frequency-dependent lateral proximity factor into $R_s$ (e.g., via closed-form 2-D current-crowding approximations or fast PEEC fitting) to eliminate the $\sim 20\%$ $Q_{\text{peak}}$ overestimation observed at $w \ge 19\,\mu\text{m}$ in Fig. 11, which is directly relevant to thick-metal RF/mmWave inductors.
  - *Analysis:* Extend the $\pi$-model and Greenhouse inductance engine in `inductor_pcell` to handle octagonal/circular segments, symmetric differential center-tapped spirals, and patterned ground shields (building on [32]) with automatic $Q$-contour generation vs. openEMS 3-D FDTD ground truth.
  - *Analysis:* Replace empirical per-technology extraction of $(C_{\text{sub}}, G_{\text{sub}})$ with closed-form multi-layer Green's-function or conformal-mapping expressions parameterized by epi/bulk substrate resistivity and thickness, and add a transformer-coupled $R_{\text{eddy}}\text{–}L_{\text{eddy}}$ branch for frequencies above $3\,\text{GHz}$.
  - *Analysis:* Add inter-turn fringing capacitance terms to $C_s$ calibrated against openEMS/FEM for thick top-metal IC stackups ($t > 2\,\mu\text{m}$) and multi-layer stacked windings.

## Pros and cons

<!-- Agent assessment — not author claims. Distinct from Contributions and Limitations. -->

### Pros

- **High physical interpretability with zero per-device fitting:** Once $C_{\text{sub}}$ and $G_{\text{sub}}$ are extracted for a given silicon technology, every circuit element scales purely from geometry ($N, w, s, od$) and material constants ($\rho, t, t_{\text{ox}}, \epsilon_{\text{ox}}$), accurately predicting $S$-parameters and $Q(f)$ across wide process and layout sweeps (Figs. 5–10).
- **Insightful experimental falsification of multi-layer parallel spirals:** Fig. 7 and Eqs. (9)–(10) cleanly resolve a common RFIC layout misconception by proving—both by FEM resistance matrices and measured silicon—that paralleling three $1\text{-}\mu\text{m}$ Al layers cannot beat a single $3\text{-}\mu\text{m}$ Al layer due to $k > 0.97$ vertical proximity coupling.
- **Independent external validation:** Testing against 15 third-party gold-on-silicon inductors from Ashby et al. [7] (Fig. 11) provides strong out-of-sample credibility and transparently exposes the $w > 20\,\mu\text{m}$ modeling boundary.
- **Directly actionable design framework:** The $Q$-contour methodology (Fig. 12) translates the physical model into immediate layout selection rules, demonstrating quantitatively why shrinking $od$ at higher frequencies ($300\,\mu\text{m}$ at $1.6\,\text{GHz}$ vs. $220\,\mu\text{m}$ at $3.0\,\text{GHz}$) maximizes $Q$.

### Cons

- **Empirical substrate extraction required:** *Analysis:* Despite being termed a "physical model," $C_{\text{sub}}$ and $G_{\text{sub}}$ are not computed from substrate doping and wafer thickness; they must be extracted from test measurements for each technology (Fig. 9), limiting pure pre-silicon prediction when process PDKs change substrate doping profiles.
- **Unmodeled lateral proximity and high-frequency substrate eddy currents:** *Analysis:* Neglecting lateral proximity resistance causes $\sim 20\%$ error at $w = 19\text{–}24\,\mu\text{m}$ (Fig. 11), and omitting substrate eddy-current coupling limits accuracy on modern low-resistivity/epi CMOS substrates above $\sim 3\,\text{GHz}$ or for modern mmWave inductors.
- **Limited validation of $L(f)$ and $S$-parameter phase across sweeps:** *Analysis:* While Fig. 5 shows full broadband $S_{11}$/$S_{21}$ on a Smith chart for one $300\text{-}\mu\text{m}$ device, Figs. 6–10 validate only scalar $Q(f)$ without separately reporting modeled vs. measured inductance $L(f)$ or self-resonant frequency error percentages across all 14+ fabricated variants.
- **Typographical inconsistencies in source matrices:** *Analysis:* Eq. (9) prints $L_{21} = 0.21\,\mu\text{H/m}$ (inconsistent with symmetric $L_{12} = 1.23\,\mu\text{H/m}$ and $L_{31} = 1.21\,\mu\text{H/m}$), requiring careful cross-checking when reproducing the FEM numerical benchmark.

## Benchmarks and tables

This paper contains **no formal numbered tables** (`table_caption_count: 0` in `audit_manifest.json`). Quantitative benchmarks are reported in text equations (Eqs. 7–10) and plotted across Figs. 5–12, summarized below for reference:

- **3-wire $1\text{-GHz}$ FEM resistance benchmark (Eqs. 7–10, $w=20\,\mu\text{m}$, $t=1\,\mu\text{m}$):**
  - *Side-by-side ($2\,\mu\text{m}$ spacing, Fig. 4(a)):* $k_{\text{adj}} = 0.76$, $k_{13} = 0.65$; $R_{11}=R_{33}=1961\,\Omega/\text{m}$, $R_{22}=2012\,\Omega/\text{m}$, mutual $R_{12}=R_{23}=15\,\Omega/\text{m}$, $R_{13}=0$; total wire resistance $2042\,\Omega/\text{m}$ (wire 2) and $1976\,\Omega/\text{m}$ (wires 1, 3) ($<1\%$ proximity effect).
  - *Stacked ($1\,\mu\text{m}$ vertical gap, Fig. 4(b)):* $k > 0.97$; $R_{11}=R_{33}=2004\,\Omega/\text{m}$, $R_{22}=2012\,\Omega/\text{m}$, mutual $R_{12}=R_{23}=498\,\Omega/\text{m}$, $R_{13}=489\,\Omega/\text{m}$; total wire resistance $\approx 3000\,\Omega/\text{m}$ ($+50\%$ over self resistance).
- **Technology & layout parameter summary (Figs. 5–12):**
  - *1 GHz skin depth & $t_{\text{eff}}$ ($t=3\,\mu\text{m}$):* $\delta_{\text{Al}} = 2.8\,\mu\text{m}$ ($t_{\text{eff}} = 1.83\,\mu\text{m}$ reported as $1.8\,\mu\text{m}$ on p. 563 and $1.83\,\mu\text{m}$ on p. 564), $\delta_{\text{Cu}} = 2.5\,\mu\text{m}$ ($t_{\text{eff}} = 1.7\,\mu\text{m}$); for $1, 2, 3\,\mu\text{m}$ Al at $1\,\text{GHz}$, $t_{\text{eff}} = 0.84, 1.43, 1.83\,\mu\text{m}$ with $Q$ gains of $+57\%$ ($1\to 2\,\mu\text{m}$) and $+81\%$ ($1\to 3\,\mu\text{m}$).
  - *Substrate parameters (Fig. 9):* $10\,\Omega\text{-cm}$ Si ($C_{\text{sub}} = 1.6\times 10^{-3}\,\text{fF}/\mu\text{m}^2$, $G_{\text{sub}} = 4.0\times 10^{-8}\,\text{S}/\mu\text{m}^2$) vs. $6\,\Omega\text{-cm}$ Si ($C_{\text{sub}} = 6.0\times 10^{-3}\,\text{fF}/\mu\text{m}^2$, $G_{\text{sub}} = 1.6\times 10^{-7}\,\text{S}/\mu\text{m}^2$).
  - *$Q$-contour test inductors (Fig. 12):* $2\text{-nH}$ $\{N=3, w=13\,\mu\text{m}, s=7\,\mu\text{m}, od=150\,\mu\text{m}\}$ measured $Q = 1.7, 2.9, 4.0, 6.1$ at $0.6, 1.0, 1.6, 3.0\,\text{GHz}$; $8\text{-nH}$ $\{N=7, w=13\,\mu\text{m}, s=7\,\mu\text{m}, od=300\,\mu\text{m}\}$ measured $Q = 3.4, 4.6, 5.2, 4.0$ at $0.6, 1.0, 1.6, 3.0\,\text{GHz}$.

## Figures

### Figure 1: Top(die photo); Middle, 3-D view; Bottom, the lumped physical model of a spiral inductor on silicon.

![Figure 1](./figures/figure_01.png)

*Page 1 (p. 560). Interpretation: Connects the physical planar spiral layout ($w, s, od$) and 3-D silicon/oxide cross-section to the symmetric 9-element $\pi$-equivalent circuit model ($L_s, R_s, C_s, C_{\text{ox}}, C_{\text{Si}}, R_{\text{Si}}$).*

### Figure 2: Dependency of self inductance on the wire cross-section dimensions for different wire lengths.

![Figure 2](./figures/figure_02.png)

*Page 2 (p. 561). Interpretation: Shows that wire self-inductance $L_{\text{self}}$ scales slightly superlinearly with length $l$ and varies only weakly (logarithmically) with cross-section $w+t$, while highlighting the breakdown of Eq. (1) when $w+t \gtrsim 2l$.*

### Figure 3: Mutual inductance and coupling coefficient between two wires as a function of (a) line-to-line spacing, s, and (b) line pitch, d.

![Figure 3](./figures/figure_03.png)

*Page 2 (p. 561). Interpretation: Demonstrates that mutual inductance $M$ decreases with edge-to-edge spacing $s$ for a given width $w$, yet collapses onto a single curve independent of wire width $w$ when plotted against center-to-center pitch $d$.*

### Figure 4: Proximity effect on series resistance for (a) side-by-side and (b) stacked wires.

![Figure 4](./figures/figure_04.png)

*Page 3 (p. 562). Interpretation: Illustrates the multi-conductor magnetic-flux linkage configurations simulated via 2-D FEM to contrast weak coplanar proximity coupling ($<1\%$) against strong stacked vertical proximity coupling ($+50\%$ resistance).*

### Figure 5: Measured and modeled values of $S_{11}$ and $S_{21}$ from 150 MHz to 3 GHz plotted on a Smith chart.

![Figure 5](./figures/figure_05.png)

*Page 5 (p. 564). Interpretation: Confirms tight broadband agreement between SPICE-simulated two-port $S$-parameters of the physical model and de-embedded VNA measurements for a 7-turn, $300\text{-}\mu\text{m}$ spiral inductor.*

### Figure 6: Effect of metal material on Q.

![Figure 6](./figures/figure_06.png)

*Page 5 (p. 564). Interpretation: Shows that replacing $1\text{-}\mu\text{m}$ Al ($30\,\text{m}\Omega/\square$) with $1\text{-}\mu\text{m}$ Cu ($20\,\text{m}\Omega/\square$) increases low-frequency $Q$ while converging to the same high-frequency substrate-limited roll-off and self-resonant frequency.*

### Figure 7: Effect of metal scheme on Q.

![Figure 7](./figures/figure_07.png)

*Page 6 (p. 565). Interpretation: Demonstrates diminishing $Q$ gains from $1\,\mu\text{m}$ to $3\,\mu\text{m}$ Al due to skin depth and proves that three paralleled $1\text{-}\mu\text{m}$ Al layers yield the same $Q$ as a single $3\text{-}\mu\text{m}$ layer because of inter-layer proximity effects.*

### Figure 8: Effect of oxide thickness on Q.

![Figure 8](./figures/figure_08.png)

*Page 6 (p. 565). Interpretation: Shows that thicker field oxide ($2.5 \to 6.0\,\mu\text{m}$) increases peak $Q$ by reducing substrate coupling at mid-band frequencies, while all curves converge near self-resonance as $C_{\text{ox}}$ shorts out.*

### Figure 9: Effect of substrate resistivity on Q.

![Figure 9](./figures/figure_09.png)

*Page 6 (p. 565). Interpretation: Illustrates that reducing substrate resistivity ($10 \to 6\,\Omega\text{-cm}$) increases $C_{\text{sub}}$ and $G_{\text{sub}}$, causing earlier high-frequency $Q$ roll-off and lower self-resonant frequency.*

### Figure 10: Effect of layout dimensions on Q.

![Figure 10](./figures/figure_10.png)

*Page 6 (p. 565). Interpretation: Compares three $8\text{-nH}$ spirals ($od = 550, 400, 300\,\mu\text{m}$), showing the crossover from resistance-limited $Q$ at low frequencies (favoring large area) to substrate-limited $Q$ at high frequencies (favoring compact area).*

### Figure 11: Verification of the physical model using published data.

![Figure 11](./figures/figure_11.png)

*Page 7 (p. 566, printed with caption typo "Vertification"). Interpretation: Benchmarks predicted $Q_{\text{peak}}$ against 15 measured gold-on-silicon inductors from Ashby et al. [7], showing close match for $w \le 14\,\mu\text{m}$ and $\sim 20\%$ overestimation for $w = 19\text{–}24\,\mu\text{m}$ due to unmodeled lateral proximity effects.*

### Figure 12: Contour plots of Q as a function of the inductance and outer dimension of square spiral inductors at (a) 0.6 GHz, (b) 1.0 GHz, (c) 1.6 GHz, and (d) 3.0 GHz.

![Figure 12](./figures/figure_12.png)

*Page 7 (p. 566). Interpretation: Maps constant-$Q$ contours across $(od, L)$ at four frequencies alongside measured $2\text{-nH}$ and $8\text{-nH}$ devices, demonstrating how the optimal outer dimension for maximum $Q$ shrinks as operating frequency increases.*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported (SPICE circuit model with equations (1)–(18) fully specified in paper) |
| Data | Not reported (substrate parameters $C_{\text{sub}}, G_{\text{sub}}$ for two Si resistivities given in Fig. 9; layout parameters for test inductors given in Sec. III–IV) |
| Supplement | Not reported |

## References

1. B.-K. Kim et al., "Monolithic planar RF inductor and waveguide structures on silicon with performance comparable to those in GaAs MMIC," in *IEDM Tech. Dig.*, Dec. 1995, pp. 717–720 DOI: [10.1109/iedm.1995.499319](https://doi.org/10.1109/iedm.1995.499319) `[resolved]`
2. R. B. Merrill et al., "Optimization of high Q integrated inductors in multi-level metal CMOS," in *IEDM Tech. Dig.*, Dec. 1995, pp. 983–986 DOI: [10.1109/iedm.1995.499381](https://doi.org/10.1109/iedm.1995.499381) `[resolved]`
3. J. N. Burghartz, M. Soyuer, and K. A. Jenkins, "Integrated RF and microwave components in BiCMOS technology," *IEEE Trans. Electron Devices*, vol. 43, pp. 1559–1570, Sept. 1996 DOI: [10.1109/16.535350](https://doi.org/10.1109/16.535350) `[resolved]`
4. R. Groves, D. L. Harame, and D. Jadus, "Temperature dependence of Q and inductance in spiral inductors fabricated in a silicon-germanium/BiCMOS technology," *IEEE J. Solid-State Circuits*, vol. 32, pp. 1455–1459, Sept. 1997 DOI: [10.1109/4.628763](https://doi.org/10.1109/4.628763) `[resolved]`
5. M. Park et al., "High Q microwave inductors in CMOS double-metal technology," in *IEDM Tech. Dig.*, Dec. 1997, pp. 59–62 DOI: not found `[unresolved]`
6. D. Lovelace, N. Camilleri, and G. Kannell, "Silicon MMIC inductor modeling for high volume, low cost applications," *Microw. J.*, pp. 60–71, Aug. 1994 DOI: not found `[unresolved]`
7. K. B. Ashby et al., "High Q inductors for wireless applications in a complementary silicon bipolar process," *IEEE J. Solid-State Circuits*, vol. 31, pp. 4–9, Jan. 1996 DOI: [10.1109/4.485838](https://doi.org/10.1109/4.485838) `[resolved]`
8. J. Crols, P. Kinget, J. Craninckx, and M. S. J. Steyaert, "An analytical model of planar inductors on lowly doped silicon substrates for high frequency analog design up to 3 GHz," in *1996 Symp. VLSI Circuits Dig. Tech. Papers*, June 1996, pp. 28–29 DOI: [10.1109/vlsic.1996.507703](https://doi.org/10.1109/vlsic.1996.507703) `[resolved]`
9. J. R. Long and M. A. Copeland, "The modeling, characterization, and design of monolithic inductors for silicon RFIC's," *J. Solid-State Circuits*, vol. 32, pp. 357–369, Mar. 1997 DOI: [10.1109/4.557634](https://doi.org/10.1109/4.557634) `[resolved]`
10. A. M. Niknejad and R. G. Meyer, "Analysis and optimization of monolithic inductors and transformers for RF ICs," in *Proc. IEEE 1997 Custom Integrated Circuits Conf.*, May 1997, pp. 375–378 DOI: [10.1109/cicc.1997.606650](https://doi.org/10.1109/cicc.1997.606650) `[resolved]`
11. R. D. Lutz et al., "Modeling of spiral inductors on lossy substrates for RFIC applications," in *Proc. 1998 Radio Frequency Integrated Circuits Symp.*, June 1998, pp. 313–316 DOI: [10.1109/rfic.1998.682341](https://doi.org/10.1109/rfic.1998.682341) `[resolved]`
12. J. Lescot, J. Haidar, and F. Ndagijimana, "Accurate and fast modeling of planar inductors in CMOS technologies," in *Proc. 29th Eur. Solid State Device Research Conf.*, Sept. 1999 DOI: not found `[unresolved]`
13. C. P. Yue et al., "A physical model for planar spiral inductors on silicon," in *IEDM Tech. Dig.*, Dec. 1996, pp. 155–158 DOI: not found `[unresolved]`
14. F. W. Grover, *Inductance Calculations*. New York, NY: Van Nostrand, 1962 DOI: not found `[unresolved]`
15. H. M. Greenhouse, "Design of planar rectangular microelectronic inductors," *IEEE Trans. Parts, Hybrids, Pack.*, vol. PHP-10, pp. 101–109, June 1974 DOI: [10.1109/tphp.1974.1134841](https://doi.org/10.1109/tphp.1974.1134841) `[resolved]`
16. F. E. Terman, *Radio Engineering Handbook*. New York: McGraw-Hill, 1943 DOI: not found `[unresolved]`
17. P. Li, "PA new closed form formula for inductance calculation in microstrip line spiral inductor design," in *Electrical Performance of Electronic Packaging Conf. Dig.*, Dec. 1996, pp. 58–60 DOI: [10.1109/epep.1996.564778](https://doi.org/10.1109/epep.1996.564778) `[resolved]`
18. T. H. Lee, *The Design of CMOS Radio-Frequency Integrated Circuits*. Cambridge, U.K.: Cambridge Univ. Press, 1998 DOI: not found `[unresolved]`
19. H. A. Wheeler, "Formulas for the skin effect," in *Proc. I. R. E.*, vol. 30, Sept. 1942, pp. 412–424 DOI: [10.1109/jrproc.1942.232015](https://doi.org/10.1109/jrproc.1942.232015) `[resolved]`
20. J. A. Tegopoulos and E. E. Kriezis, *Eddy Currents in Linear Conducting Media*. New York, NY: Elsevier, 1985 DOI: not found `[unresolved]`
21. *Maxwell 2D Parameter Extractor User's Reference*: Ansoft Corp., 1997 DOI: not found `[unresolved]`
22. R. A. Pucel, D. J. Massé, and C. P. Hartwig, "Losses in microstrip," *IEEE Trans. Microwave Theory Tech.*, vol. 16, pp. 342–350, June 1968 DOI: [10.1109/tmtt.1968.1126691](https://doi.org/10.1109/tmtt.1968.1126691) `[resolved]`
23. R. Faraji-Dana and Y. L. Chow, "The current distribution and ac resistance of a microstrip structure," *IEEE Trans. Microwave Theory Tech.*, vol. 38, pp. 1268–1277, Sept. 1990 DOI: [10.1109/22.58653](https://doi.org/10.1109/22.58653) `[resolved]`
24. Y. Eo and W. R. Eisenstadt, "High-speed VLSI interconnect modeling based on S-parameter measurements," *IEEE Trans. Comp., Hybrids, Manufact. Technol.*, vol. 16, pp. 555–562, Aug. 1993 DOI: [10.1109/33.239889](https://doi.org/10.1109/33.239889) `[resolved]`
25. R. H. Jansen et al., "Theoretical and experimental broadband characterization of multiturn square spiral inductors in sandwich type GaAs MMIC," in *Proc. 15th Eur. Microwave Conf.*, 1985, pp. 946–951 DOI: [10.1109/euma.1985.333600](https://doi.org/10.1109/euma.1985.333600) `[resolved]`
26. L. Wiemer and R. H. Jansen, "Determination of coupling capacitance of underpasses, air bridges and crossings in MICs and MMICs," *Electron. Lett.*, vol. 23, pp. 344–346, Mar. 1987 DOI: [10.1049/el:19870254](https://doi.org/10.1049/el:19870254) `[resolved]`
27. I. T. Ho and S. K. Mullick, "Analysis of transmission lines on integrated-circuit chips," *IEEE J. Solid-State Circuits*, vol. SC-2, pp. 201–208, Dec. 1967 DOI: [10.1109/jssc.1967.1049819](https://doi.org/10.1109/jssc.1967.1049819) `[resolved]`
28. H. Hasegawa, M. Furukawa, and H. Yanai, "Properties of microstrip line on Si-SiO2 system," *IEEE Trans. Microwave Theory Tech.*, vol. MTT-19, pp. 869–881, Nov. 1971 DOI: [10.1109/tmtt.1971.1127658](https://doi.org/10.1109/tmtt.1971.1127658) `[resolved]`
29. G. W. Hughes and R. M. White, "Microwave properties of nonlinear MIS and Schottky-barrier microstrip," *IEEE Trans. Electron Devices*, vol. ED-22, pp. 945–955, Oct. 1975 DOI: [10.1109/t-ed.1975.18246](https://doi.org/10.1109/t-ed.1975.18246) `[resolved]`
30. J.-S. Yuan, W. R. Eisenstadt, and J. J. Liou, "A novel lossy and dispersive interconnect model for integrated circuit simulation," *IEEE Trans. Comp., Hybrids, Manufact. Technol.*, vol. 13, pp. 275–280, June 1990 DOI: [10.1109/33.56157](https://doi.org/10.1109/33.56157) `[resolved]`
31. C. P. Yue and S. S. Wong, "A study on substrate effects of silicon-based RF passive components," in *1999 IEEE MTT-S Int. Microwave Symp. Dig.*, June 1999, pp. 1625–1628 DOI: [10.1109/mwsym.1999.780281](https://doi.org/10.1109/mwsym.1999.780281) `[resolved]`
32. C. P. Yue and S. S. Wong, "On-chip spiral inductors with patterned ground shields for Si-based RF IC's," *IEEE J. Solid-State Circuits*, vol. 33, pp. 743–752, May 1998 DOI: [10.1109/4.668989](https://doi.org/10.1109/4.668989) `[resolved]`
## Extraction notes

- Pass 0: scaffold; extracted 12 figures and 0 tables; `audit_manifest.json` generated (9 pages, native text with embedded math glyphs).
- Pass 0.5: `verify_caption_crops.py` initially failed on Fig. 5 (bottom ink flush, second caption line `"plotted on a Smith chart."` clipped at y=334.46 due to `S_11` subscript splitting the caption parser); fixed via `render_pdf_clip.py --page 5 --rect 35 55 296 344 --white-pad 12` saved as `candidates/figure_05_z_manual.png` and selected via `select_figure.py`; re-ran `verify_caption_crops.py` (exit 0).
- Pass 1: drafted `analysis.md` in UTF-8 by reading all 9 rendered PDF pages (`audit_pages/page01_render.png`–`page09_render.png`) so embedded math symbols and equations were captured accurately; ran `resolve_dois.py --write-md` to populate `references_enriched.json` and DOI annotations.

### Pass 2 audit log:

- Page 1: Checked title, author names (`C. Patrick Yue, Member, IEEE, and S. Simon Wong, Fellow, IEEE`), Stanford/T-Span affiliations, receipt/revision dates (March 4, 1999; revised August 10, 1999), PII `S 0018-9383(00)02034-7`, Abstract, Index Terms, Section I (Introduction, refs [1]–[13]), Section II intro (9-element model elements $L_s, R_s, C_s, C_{\text{ox}}, C_{\text{Si}}, R_{\text{Si}}$), Section II-A intro, and Fig. 1 caption (`Top(die photo); Middle, 3-D view; Bottom, the lumped physical model of a spiral inductor on silicon.`). All captured.
- Page 2: Checked Section II-A equations (1)–(5), Grover [14], GMD series expansion, unit conventions ($\text{nH}$, $\text{cm}$), validity limit ($w+t \lesssim 2l$), pitch-invariance insight, Fig. 2 (dependency of $L_{\text{self}}$ on $w+t$ and $l$), and Fig. 3 (mutual inductance vs. spacing $s$ and pitch $d$). All equations and figures captured.
- Page 3: Checked Greenhouse algorithm [15] term counts ($4N$, $2N(N-1)$, $2N^2$), empirical inductance refs [16]–[18], Section II-B skin depth Eq. (6) ($\delta = \sqrt{\rho/(\pi\mu f)}$), 2-D FEM setup (Maxwell 2D [21], $1\,\text{GHz}$, $w=20\,\mu\text{m}$, $t=1\,\mu\text{m}$, $s=2\,\mu\text{m}$, ground $500\,\mu\text{m}$ below), side-by-side $L$ and $R$ matrices Eqs. (7)–(8) ($k=0.76, 0.65$), and Fig. 4 caption/artwork. All captured.
- Page 4: Checked stacked-wire $L$ and $R$ matrices Eqs. (9)–(10) ($k > 0.97$, $3000\,\Omega/\text{m}$, $+50\%$), microstrip exponential current decay Eqs. (11)–(14) ($t_{\text{eff}}$, Al/Cu $\delta$ and $t_{\text{eff}}$ at $1\,\text{GHz}$), Section II-C series capacitance Eq. (15) ($C_s$), and Section II-D substrate parasitics Eqs. (16)–(18) ($C_{\text{ox}}, C_{\text{Si}}, R_{\text{Si}}$). All captured.
- Page 5: Checked conclusion of Section II-D (uniform doping assumption, cascaded RC for non-uniform [30], epi eddy-current negligibility up to $\sim 3\,\text{GHz}$ [31]), Section III Experimental Results intro, baseline 7-turn inductor parameters, HP8720B VNA setup, Fig. 5 ($S_{11}, S_{21}$ Smith chart $150\,\text{MHz}\text{–}3\,\text{GHz}$), Fig. 6 (Cu vs. Al $Q$), and start of thickness discussion (Fig. 7 text, $1\text{–}3\,\mu\text{m}$ $t_{\text{eff}}$ and $+57\%/+81\%$ $Q$ gains at $1\,\text{GHz}$). All captured.
- Page 6: Checked Fig. 7 (1, 2, 3 $\mu\text{m}$ Al and 3-level $1\text{-}\mu\text{m}$ parallel Al), Fig. 8 ($2.5, 4.5, 6.0\,\mu\text{m}$ oxide), Fig. 9 ($10$ vs. $6\,\Omega\text{-cm}$ Si with exact $C_{\text{sub}}, G_{\text{sub}}$ values), and Fig. 10 ($8\text{-nH}$ layout sweep $(550\,\mu\text{m}, 41\,\mu\text{m})$, $(400\,\mu\text{m}, 24\,\mu\text{m})$, $(300\,\mu\text{m}, 13\,\mu\text{m})$). All captured.
- Page 7: Checked Fig. 11 (15 inductors from Ashby et al. [7], $4.5\,\mu\text{m}$ Au on $\sim 200\,\Omega\text{-cm}$ Si, $20\%$ overestimation at $w=19, 24\,\mu\text{m}$), Section IV Design Methodology ($400\,\mu\text{m}\times 400\,\mu\text{m}$ area limit, $8\text{-nH}$ and $2\text{-nH}$ layout parameters), and Fig. 12 ($Q$-contours at $0.6, 1.0, 1.6, 3.0\,\text{GHz}$ with measured $Q$ markers). All captured.
- Page 8: Checked conclusion of Section IV ($220\,\mu\text{m}$ optimal $od$ at $3\,\text{GHz}$), Section V Conclusions, Acknowledgment (Stanford Nanofabrication Facility), all 32 References `[1]`–`[32]`, and C. Patrick Yue biography. All 32 references captured.
- Page 9: Checked S. Simon Wong biography (B.E.E./B.M.E. Minnesota, M.S./Ph.D. UC Berkeley, National Semiconductor, HP Labs, Cornell, Stanford); confirmed no missed equations, figures, tables, or references.

### Pass 3 accuracy audit:

- Verified: Author names (`C. Patrick Yue`, `S. Simon Wong`), affiliations, venue (`IEEE Transactions on Electron Devices`, Vol. 47, No. 3, pp. 560–568, March 2000), and paper DOI (`10.1109/16.824729`) against Page 1 and IEEE/Crossref metadata.
- Verified: All 18 equations (1)–(18) directly against rendered pages 2–4, including units ($\text{nH}$, $\text{cm}$, $\Omega/\text{m}$, $\mu\text{H/m}$, $\text{fF}/\mu\text{m}^2$, $\text{S}/\mu\text{m}^2$) and numeric values in Eqs. (7)–(10) and Fig. 9 ($C_{\text{sub}} = 1.6\times 10^{-3}$ and $6.0\times 10^{-3}\,\text{fF}/\mu\text{m}^2$; $G_{\text{sub}} = 4.0\times 10^{-8}$ and $1.6\times 10^{-7}\,\text{S}/\mu\text{m}^2$).
- Verified: Table count is 0 (`verify_table_extraction.py` exited 0; `tables_manifest.json` is `[]`); no `table_*.png` or CSV files exist to audit.
- Verified: All 12 figure PNGs (`figure_01.png`–`figure_12.png`) visually compared against `audit_pages/page01_render.png`–`page07_render.png` and confirmed complete captions and zero neighbor bleed.
- Verified: All 32 reference lines checked against Page 8 and annotated via `resolve_dois.py --write-md`.
- Corrected: Fig. 5 caption in `audit_manifest.json` was truncated at `"Measured and modeled values of S"` due to subscript `S_11`, which also clipped the second line `"plotted on a Smith chart."`; fixed Fig. 5 PNG via `z_manual` clip (`--white-pad 12`) and restored full verbatim caption in `analysis.md`. Restored full punctuation/symbols in captions of Figs. 3, 6, 7, 8, 9, 10 (PDF parser omitted trailing `Q` glyphs or printed `:` instead of `.`). Noted source PDF typos: Eq. (9) prints $L_{21}=0.21$ (should be $1.23$ by symmetry), Fig. 11 caption prints `"Vertification"`, Ref. [17] prints `"PA new closed form formula"`, and Ref. [32] uses `"——,"` shorthand expanded to `C. P. Yue and S. S. Wong`.

### Pass 3: Figure selection

All 12 figures were visually inspected against `figures/candidates/` and the rendered PDF pages, and confirmed via `select_figure.py`:

- Fig. 1: `c_column_raster` — complete die photo, 3-D cutaway, $\pi$-model schematic, and full caption.
- Fig. 2: `c_column_raster` — complete log-log self-inductance plot and 2-line caption.
- Fig. 3: `c_column_raster` — includes both (a) and (b) subpanels with inset wire diagrams and full caption.
- Fig. 4: `c_column_raster` — includes both (a) side-by-side and (b) stacked 3-wire schematics and full caption.
- Fig. 5: `z_manual` — manual clip (`[35, 55, 296, 344]`, `--white-pad 12`) replacing `c_column_raster` which clipped the second caption line `"plotted on a Smith chart."`.
- Fig. 6: `c_column_raster` — complete Cu vs. Al $Q(f)$ plot and full caption.
- Fig. 7: `c_column_raster` — complete metal thickness/scheme $Q(f)$ plot and full caption.
- Fig. 8: `c_column_raster` — complete oxide thickness $Q(f)$ plot and full caption.
- Fig. 9: `c_column_raster` — complete substrate resistivity $Q(f)$ plot with $C_{\text{sub}}, G_{\text{sub}}$ annotations and full caption.
- Fig. 10: `c_column_raster` — complete layout dimension $Q(f)$ plot and full caption.
- Fig. 11: `c_column_raster` — complete Ashby et al. [7] $Q_{\text{peak}}$ parity plot and full caption.
- Fig. 12: `c_column_raster` — complete 4-panel (a)–(d) $Q$-contour plots with top measured-$Q$ legends and full caption.
