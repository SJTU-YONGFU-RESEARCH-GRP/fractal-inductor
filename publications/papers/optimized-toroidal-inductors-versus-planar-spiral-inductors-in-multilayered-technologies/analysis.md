# Optimized Toroidal Inductors Versus Planar Spiral Inductors in Multilayered Technologies

## Bibliographic information

| Field | Value |
|-------|-------|
| Authors | J. M. Lopez-Villegas (Senior Member, IEEE), N. Vidal, and Jesús A. del Alamo (Fellow, IEEE) |
| Affiliations | J. M. Lopez-Villegas, N. Vidal: RF Group, Department of Electronics, University of Barcelona, E-08028 Barcelona, Spain; Jesús A. del Alamo: Microsystem Technology Laboratories, Massachusetts Institute of Technology, Cambridge, MA 02139 USA |
| Venue | IEEE Transactions on Microwave Theory and Techniques |
| Venue type | journal |
| Year | 2017 |
| Volume / issue / pages | Vol. 65, No. 2, pp. 423–431 (February 2017) |
| Paper DOI | [10.1109/TMTT.2016.2645571](https://doi.org/10.1109/TMTT.2016.2645571) |
| arXiv | N/A |
| URL | https://doi.org/10.1109/TMTT.2016.2645571 |
| Keywords | Inductance calculation, inductor design, inductor selection rules, magnetic passive components, toroidal inductor, toroidal inductor optimization |
| Open access | No (IEEE subscription; personal use permitted) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- Derives closed-form analytical expressions for the quasi-static inductance of planar multilayer toroidal inductors as a function of inner-to-outer radius ratio $R = a/b$, showing that maximum inductance density occurs at $R_{\text{opt}} = 1/\sqrt{e} \approx 0.6065$ regardless of turn count $N$ or trace width.
- Identifies and models the parasitic "spur-shaped" planar loop inductance $L_o$ (the $h \to 0$ limit) by augmenting the average circular-loop approximation with a trace-perimeter difference term $l\Delta P$ ($l = 105\text{ pH/mm}$).
- Compares optimized toroidal inductors against compact circular planar spiral inductors ($d_i = 0$, $k = 0.55$) and establishes a technology-driven selection threshold based on the cross-sectional aspect ratio $b/h$: toroids yield higher inductance density for $b/h < 2.1$, whereas compact spirals win for $b/h > 2.1$.
- Validates the models and $b/h = 2.1$ rule experimentally (300 kHz–1 GHz VNA measurements with custom PCB/LTCC SMA de-embedding) and via Keysight Momentum 3D-planar EM simulations across FR4 PCB ($h = 1.57\text{ mm}$, $0.83\text{ mm}$, and $h \approx 0$) and LTCC (Themex Ceramix and Heraeus) technologies.

## Problem statement

For emerging intermediate-frequency power switching converters (tens to hundreds of MHz, e.g., GaN-based VHF power conversion) implemented in multilayered substrates such as printed circuit boards (PCBs) and low-temperature cofired ceramics (LTCC), magnetic passive components dominate system volume. While discrete toroidal inductors are standard at low switching frequencies and planar spiral inductors dominate GHz RFICs, no quantitative design rule existed to determine which topology—multilayer toroidal or planar spiral—achieves higher inductance density (inductance per unit volume or footprint for a given substrate thickness $h$ and minimum via/trace pitch $d$) in intermediate multilayer technologies.

## Motivation

Higher switching frequencies reduce energy-storage requirements and allow smaller passive components, yet scaling GHz-band planar spirals down to VHF/hundreds-of-MHz power applications requires increasing turn count $N$, which inflates integration area and conductive losses. Conversely, planar multilayer toroidal inductors fabricated with top/bottom metal strips and through-substrate vias are constrained by via-to-via spacing $d$ rather than wire length. Establishing closed-form optimization and topology selection criteria enables designers to select the most compact passive geometry for a target inductance and fabrication stackup.

## Prior art

- **VHF power conversion passive scaling:** Perreault et al. [1] and Araghchini et al. [2] motivated compact magnetic passives for very-high-frequency power conversion.
- **Planar spiral modeling and optimization:** Burghartz et al. [3], [4] analyzed RF silicon spiral inductors; Mohan et al. [5] established the widely used modified-Wheeler / current-sheet closed-form inductance formula (used directly in Eq. (11) with $c_1=1, c_2=2.46, c_3=0, c_4=0.2$ for circular spirals); Craninckx and Steyaert [6] studied hollow spirals; Lopez-Villegas et al. [7] optimized RF inductor $Q$ via tapered/layout shaping; Sieiro et al. [13] proposed a physical frequency-dependent compact model.
- **Toroidal inductor modeling and optimization:** Rosa [10] derived the self-inductance of rectangular-cross-section toroidal coils; Murgatroyd [8] optimized multilayer wire-wound air-core toroids to maximize inductance per unit wire length (a constraint that does not apply to lithographic/PCB multilayer strips); Pejtersen and Knott [11] designed and measured planar toroidal transformers for VHF power; Sullivan et al. [12] analyzed low-loss air-core toroids and approximated the planar feed/termination loop inductance $L_o$ as an average circular loop.
- **Conference precursor:** This paper is an expanded version of the authors' IEEE RFIC 2016 conference paper [9], adding deeper toroidal geometry analysis (including the $\Delta P$ spur-shaped loop model) and additional PCB and LTCC experimental/simulation data.

## Category of work

Primary: `circuit-theory`  
Secondary: `circuit-design`  
Note: Analytical inductance density optimization, parasitic spur-loop modeling, and topology selection rules for multilayer PCB and LTCC toroidal vs. planar spiral inductors, validated by EM simulation and VNA de-embedded measurements.

## Method / approach

### 1. Multilayer Toroidal Inductance and Optimal Radius Ratio

Consider a planar toroidal inductor formed by radial strips on the top and bottom surfaces of a substrate of thickness $h$ and permeability $\mu$, connected by vertical via holes (with one via omitted on the left to form the current feed port, Fig. 1). For $N \gg 1$ turns, inner radius $a$, and outer radius $b$, the quasi-static inductance is modeled as:

$$L = \mu \frac{N^2 h}{2\pi} \ln\left(\frac{b}{a}\right) + L_o \tag{1}$$

where $L_o$ is the residual inductance of the "spur-shaped" planar loop when $h \to 0$. Under the conventional average-circular-loop approximation [12]:

$$L_o = \mu \frac{b + a}{2} \left[\ln\left(8\frac{b + a}{b - a}\right) - 2\right] \tag{2}$$

With minimum center-to-center via distance $d$, the inner radius $a$ satisfies:

$$a = \frac{d}{2 \sin(\pi / N)} \approx \frac{N d}{2\pi} \quad (\text{error} < 5\% \text{ for } N \ge 6) \tag{3}\text{–}(4)$$

Because $a \le b$, the maximum feasible turn count at outer radius $b$ is $N_{\max} \approx 2\pi b / d$ (Eq. (5), assuming $N_{\max} \ge 6$), yielding the dimensionless geometrical ratio:

$$R = \frac{a}{b} \approx \frac{N}{N_{\max}} \tag{6}$$

Substituting Eqs. (4)–(6) into Eq. (1) with total occupied toroid volume $V = \pi b^2 h$ (Eq. (8)) produces:

$$L = \mu \frac{V}{d^2} R^2 \ln\left(\frac{1}{R^2}\right) + L_o \tag{7}$$

Neglecting $L_o$, differentiating $R^2 \ln(1/R^2)$ with respect to $R$ yields the unique maximum inductance and optimum ratio:

$$L_{\max} = \mu \frac{V}{d^2 e}, \qquad R_{\text{opt}} = \frac{1}{\sqrt{e}} = 0.6065\ldots \tag{9}\text{–}(10)$$

Thus, for fixed outer radius $b$ and via pitch $d$, the toroidal inductance peaks when $a \approx 0.61 b$ ($N \approx 0.61 N_{\max}$), independent of $N$ or trace width $w$.

### 2. Corrected Spur-Shaped Loop Inductance ($L_o$) Model

Measurements on zero-thickness ($h \approx 0$) single-layer spur-shaped prototypes show that Eq. (2) severely underestimates $L_o$ because the actual radial zigzag trace perimeter $P$ exceeds the average circle perimeter $P_o$:

$$P = 2N \sqrt{(b - a)^2 + \left(\frac{d}{2}\right)^2}, \qquad P_o = \pi (a + b) \tag{20}\text{–}(21)$$

Defining the perimeter excess $\Delta P = P - P_o$ (which rises at small $N$, peaks around mid-$N$, and vanishes as $a \to b$), the authors add a linear per-unit-length correction term:

$$L_o = \mu \frac{b + a}{2} \left[\ln\left(8\frac{b + a}{b - a}\right) - 2\right] + l\,\Delta P \tag{22}$$

with empirical fitting parameter $l = 105\text{ pH/mm}$.

### 3. Comparison with Compact Circular Planar Spirals and Selection Rule

Using Mohan et al.'s [5] expression for a circular spiral ($c_1 = 1$, $c_2 = 2.46$, $c_3 = 0$, $c_4 = 0.2$):

$$L = \mu \frac{N^2 d_{\text{avg}} c_1}{2} \left[\ln\left(\frac{c_2}{\rho}\right) + c_3 \rho + c_4 \rho^2\right], \quad d_{\text{avg}} = \frac{d_o + d_i}{2}, \quad \rho = \frac{d_o - d_i}{d_o + d_i} \tag{11}\text{–}(13)$$

For maximum inductance density, the spiral is maximally filled ($\rho = 1$, $d_i = 0$), giving $L_{\max} = k \mu N^2 (d_o / 2)$ with $k = 0.55$ (Eq. (14)). Matching geometry constraints ($d_o = 2b$, $d_i = 2a$, $w + s = p = d$, $N d \approx b - a$; Eq. (15)) and occupied area $S = \pi b^2$ (Eq. (17)) gives:

$$L_{\max\text{-spiral}} = k \mu \frac{S b}{\pi d^2} = k \mu \frac{b^3}{d^2} \tag{16}$$

Notice that $L_{\max\text{-spiral}} \propto b^3$ whereas $L_{\max\text{-toroidal}} = \mu \pi b^2 h / (d^2 e) \propto b^2 h$. Their ratio is linear in the cross-sectional aspect ratio $b/h$:

$$\frac{L_{\max\text{-spiral}}}{L_{\max\text{-toroidal}}} = k \frac{e}{\pi} \frac{b}{h} \tag{18}$$

Setting this ratio to unity yields the crossover aspect ratio threshold:

$$\left.\frac{b}{h}\right|_{\text{th}} = \frac{\pi}{k e} \approx 2.1 \tag{19}$$

*(Note: The paper prints the algebraic middle expression in Eq. (19) as $e\frac{\pi}{k} = 2.1$, a typographical inversion of $\frac{\pi}{ke} = 2.101\ldots$; the threshold value $2.1$ used throughout the paper is consistent with Eq. (18).)* Consequently, **toroids dominate for $b/h < 2.1$** and **compact spirals dominate for $b/h > 2.1$**.

### Key Notation

| Symbol | Meaning |
|--------|---------|
| $a, b$ | Inner and outer radii of toroid (corresponding to $d_i/2, d_o/2$ of spiral) |
| $h$ | Substrate thickness |
| $d$ | Minimum center-to-center via-hole spacing (set equal to spiral pitch $p = w + s$) |
| $N, N_{\max}$ | Number of turns and maximum feasible turns ($\approx 2\pi b / d$) |
| $R$ | Radius/turn ratio $a/b \approx N/N_{\max}$ ($R_{\text{opt}} = 1/\sqrt{e} \approx 0.6065$) |
| $V, S$ | Occupied toroid volume ($\pi b^2 h$) and spiral footprint area ($\pi b^2$) |
| $L_o$ | Residual inductance of the planar spur-shaped loop in the limit $h \to 0$ |
| $\Delta P, l$ | Excess perimeter $P - P_o$ and fitted inductance per unit length ($105\text{ pH/mm}$) |
| $k$ | Compact circular spiral inductance constant ($0.55$) |

## Experimental setup

- **Fabrication technologies and geometries:**
  - **FR4 PCB:** Minimum via pitch $d = 600\,\mu\text{m}$, metal width $w = 450\,\mu\text{m}$, metal spacing $s = 150\,\mu\text{m}$ (spiral pitch $p = w + s = d = 600\,\mu\text{m}$), via diameter $300\,\mu\text{m}$. Three toroidal thickness sets: $h = 1.57\text{ mm}$, $h = 0.83\text{ mm}$, and $h \approx 0$ (top/bottom windings merged on the top PCB layer with a single via to bottom ground). For the $N$-sweep experiment (Figs. 10–12), $b = 4.7\text{ mm}$ and $N \in \{12, 18, 24, 30, 32, 36, 40\}$. Compact PCB spirals and $R_{\text{opt}}$ toroids were also fabricated across varying external radii $b$ (~1.4 to 5 mm in Fig. 14).
  - **LTCC (two vendors):** Themex Ceramix (white ceramic) and Heraeus (blue ceramic). Minimum via pitch $d = 500\,\mu\text{m}$, trace width $w = 300\,\mu\text{m}$, spacing $s = 200\,\mu\text{m}$ ($p = d = 500\,\mu\text{m}$), via diameter $150\,\mu\text{m}$.
- **De-embedding & VNA measurements:**
  - Measured 1-port/2-port S-parameters from $300\text{ kHz}$ to $1\text{ GHz}$ using a Keysight E5071B VNA precalibrated with a Keysight N4431-60003 electronic calibration module.
  - Custom PCB calibration kits (open, short using $0\,\Omega$ SMD, broadband load using $51\,\Omega$ SMD, and thru; SMD 0603 for $h = 1.57\text{ mm}$ and SMD 0402 for $h = 0.83\text{ mm}$) were fabricated to de-embed SMA connector and pad parasitics inside Keysight Advanced Design System (ADS).
- **EM simulation:** Keysight Momentum planar EM solver with thick-metal and edge-mesh options enabled to capture magnetically induced trace losses [7] and parasitic effects.
- **Ratio evaluation:** To compute $L_{\text{spiral}} / L_{\text{toroidal}}$ at identical $b/h$ values (Fig. 15), spiral inductance vs. $b$ data were fitted with a third-order polynomial in $b$ and interpolated.

## Results summary

- **De-embedding & EM validation (Figs. 8–9):** For a 24-turn LTCC toroidal inductor, removing SMA and pad parasitics lowers the extracted low-frequency inductance by $\Delta_L \approx 7\text{ nH}$ (from ~135 nH to ~128 nH), raises self-resonant frequency (SRF) by $\Delta_{\text{SRF}} \approx 300\text{ MHz}$ (from ~300 MHz to ~600 MHz), and increases peak $Q$ from ~22 to ~30. De-embedded measurements closely match Momentum EM simulations across frequency.
- **Optimal toroidal ratio validation (Figs. 10–11):** For $b = 4.7\text{ mm}$ PCB toroids across $N = 12\text{–}40$, raw $L_{\text{DC}}$ peaks near $N = 30\text{–}32$ at ~158 nH ($h = 1.57\text{ mm}$) and ~89 nH ($h = 0.83\text{ mm}$). After subtracting the measured/simulated $h \approx 0$ spur-loop inductance $L_o$ (12–19 nH), the corrected toroidal inductance matches the parameter-free theoretical Eq. (7) curve closely, peaking around $N \approx 30$ ($R \approx 30/49 \approx 0.61$).
- **Spur-shaped loop model (Fig. 12):** The simple average-circular-loop formula (Eq. (2)) predicts $L_o \approx 2\text{–}13\text{ nH}$ across $N = 12\text{–}40$, substantially below measured/simulated values (~12–19 nH). Adding the perimeter-excess term $l\Delta P$ with $l = 105\text{ pH/mm}$ (Eq. (22)) aligns closely with both simulation and measurement across $N$.
- **Toroidal vs. spiral crossover (Figs. 14–15):** On PCB ($h = 1.57\text{ mm}$), $L_{\text{DC}}$ of the optimized toroid scales as $b^2$ while the compact spiral scales as $b^3$, crossing at $b \approx 3.3\text{ mm}$ ($b/h \approx 2.1$). Across both PCB and LTCC prototypes spanning $b/h \approx 0.9\text{–}3.5$, measured $L_{\text{spiral}} / L_{\text{toroidal}}$ follows the linear theoretical slope $k e / \pi \cdot (b/h)$ (Eq. (18)) and crosses unity at $b/h = 2.1$.
- **Technology implications (Section V):** Standard semiconductor processes with thin intermetal dielectrics have $b/h \gg 2.1$, strongly favoring planar spirals. Thick-dielectric multilayer substrates (LTCC, thick-film MCM, PCB) can sit on either side of $b/h = 2.1$ depending on the target inductance (hence $b$).

## Contributions

- Formulation of a closed-form analytical inductance model for planar multilayer toroidal inductors as a function of turn-ratio / radius-ratio $R = a/b \approx N/N_{\max}$ and occupied volume $V = \pi b^2 h$.
- Derivation of the geometry-independent optimum radius ratio $R_{\text{opt}} = 1/\sqrt{e} \approx 0.6065$ maximizing toroidal inductance density.
- Identification and modeling of the planar spur-shaped loop inductance $L_o$ in the $h \to 0$ limit via an excess-perimeter correction term $l\Delta P$.
- Derivation of a closed-form topology selection rule ($b/h < 2.1$ favors optimized toroids; $b/h > 2.1$ favors compact circular spirals) for equal footprint area and minimum pitch.
- Experimental fabrication, custom SMA/pad de-embedding, VNA characterization, and Momentum EM validation across both FR4 PCB (multiple thicknesses) and two LTCC technologies.

## Innovations

- **Via-pitch-constrained optimization vs. wire-length optimization:** Prior toroidal optimization (Murgatroyd [8]) minimized copper wire length for wound coils; this paper reframes the constraint around lithographic/via-hole minimum pitch $d$ in planar multilayer substrates, revealing the universal $R_{\text{opt}} = 1/\sqrt{e}$ peak.
- **Perimeter-excess parasitic correction ($l\Delta P$):** Analysis: Recognizes that flattening a multilayer toroid to $h \to 0$ does not produce a smooth circular loop as assumed in [12], but a deeply serrated star/spur trace whose radial excursions add significant perimeter $\Delta P$ and ~5–10 nH of extra $L_o$.
- **Dimensionless aspect-ratio ($b/h$) crossover criterion:** Analysis: Unifies PCB, LTCC, and IC spiral-vs.-toroid comparison onto a single scale-invariant dimensionless parameter $b/h = 2.1$ by relating spiral $b^3$ scaling against toroidal $b^2 h$ scaling at matched minimum pitch $p = d$.

## Limitations and future work

- **Quasi-static inductance focus only:** The optimization and selection rule ($b/h \gtrless 2.1$) evaluate DC/quasi-static inductance density ($L_{\text{DC}}$) only; quality factor ($Q$), AC/skin/proximity losses, and self-resonant frequency (SRF) are explicitly left as ongoing future work (Section VI).
- **Large-$N$ and circular-spiral assumptions:** Approximations (4) and (5) assume $N, N_{\max} \ge 6$ (and $N \gg 1$ for Eq. (1)), and the spiral comparison restricts attention to maximally filled ($\rho = 1, d_i = 0$) circular spirals with uniform $p = d$ and non-magnetic substrates ($\mu = \mu_0$).
- **Empirical fitting parameter $l$:** The spur-loop correction relies on a fitted inductance-per-unit-length constant $l = 105\text{ pH/mm}$ calibrated on PCB ($b = 4.7\text{ mm}$); its dependence on trace width $w$, spacing $s$, and substrate permittivity is not derived analytically.
- **No tabulated dataset:** Numerical measurements (e.g., individual $Q_{\max}$, SRF, $R_{\text{DC}}$, and $L_{\text{DC}}$ per prototype) are presented only in plots rather than tables.

## Research opportunity

<!-- Agent synthesis: gaps from prior art, gaps from this paper, concrete follow-on ideas for our lab -->

- **Gap from prior art:** Earlier VHF toroidal designs [11], [12] used simple average-circle estimates for $L_o$ and lacked a systematic criterion against planar spirals, while RF spiral formulas [5] ignored 3D vertical flux paths through thick multilayer substrates.
- **Gap from this paper:** The $b/h = 2.1$ rule ignores $L_o$ (which actually improves small-$b$ toroid inductance further), assumes equal minimum pitch $p = d$ (whereas via-to-via spacing $d$ in PCB/LTCC/ICs is often strictly larger than trace pitch $w + s$), and omits $Q$-factor, SRF, and EMI confinement trade-offs.
- **Opportunity 1 (Pitch-asymmetric selection rule):** Analysis: Generalize Eqs. (16)–(19) when toroidal via pitch $d_{\text{via}} \ne p_{\text{spiral}}$ (e.g., $d_{\text{via}} = \alpha p$ with $\alpha > 1$ due to via capture-pad and drill rules in PCB/IC BEOL). Since $L_{\text{toroid}} \propto 1/d_{\text{via}}^2$ and $L_{\text{spiral}} \propto 1/p^2$, the threshold shifts to $(b/h)_{\text{th}} = 2.1 / \alpha^2$, which can be benchmarked directly in `inductor_pcell` + openEMS.
- **Opportunity 2 ($Q$-factor and SRF multi-objective Pareto front):** Analysis: Extend the $b/h$ study to $Q(f)$ and SRF (Section VI open item). Hollow spirals ($d_i > 0$, [6]) and tapered spirals [7] trade inductance density for higher $Q$; comparing $(L_{\text{DC}}, Q_{\max}, \text{SRF})$ Pareto curves of $R_{\text{opt}}$ toroids vs. hollow/tapered spirals in PCB and 2-layer IC thick-metal stackups would directly inform VHF GaN converter and RF VCO passives.
- **Opportunity 3 (Analytical derivation of $L_o$ and self-shielding EMI):** Analysis: Replace the empirical $l = 105\text{ pH/mm}$ fit in Eq. (22) with a partial-inductance (PEEC / Grover) segment model of the radial spur trace, and quantify vertical/lateral magnetic stray-field confinement of toroids vs. spirals near lossy silicon or ground planes.
- **Opportunity 4 (Multi-layer stacked / stepped-via toroids):** Analysis: Evaluate whether multi-tier or staggered via rings (breaking the single-ring $a = Nd/2\pi$ bottleneck) or magnetic-core-loaded LTCC substrates ($\mu_r > 1$) shift the effective $b/h$ crossover upward into compact IC/interposer regimes.

## Pros and cons

<!-- Agent assessment — not author claims. Distinct from Contributions and Limitations. -->

### Pros

- **Clean, memorable closed-form design rules:** Both $R_{\text{opt}} = 1/\sqrt{e} \approx 0.6065$ and $b/h = 2.1$ are parameter-free, physically transparent, and immediately usable for first-pass passive topology selection.
- **Rigorous experimental de-embedding:** Rather than relying solely on EM simulation or raw connectorized VNA sweeps, the authors built custom open/short/load/thru PCB calibration standards (with 0603 and 0402 SMD terminations matching substrate thickness) and showed the exact $\Delta_L \approx 7\text{ nH}$ and $\Delta_{\text{SRF}} \approx 300\text{ MHz}$ artifact removal (Figs. 7–9).
- **Multi-technology and multi-thickness verification:** Validation spans three PCB thicknesses ($h = 1.57\text{ mm}, 0.83\text{ mm}, \approx 0$) and two distinct LTCC processes (Themex and Heraeus), isolating $L_o$ experimentally via the $h \approx 0$ planarized control devices (Fig. 6).

### Cons

- **Unmodeled $Q$, SRF, and DC resistance trade-offs:** Analysis: At $R_{\text{opt}} = 0.6065$, a toroid uses $N \approx 0.61 N_{\max}$ via pairs and long top/bottom radial runs; for power conversion and RF tanks, via resistance, proximity loss, and inter-winding capacitance could shift the *usable* crossover away from $b/h = 2.1$ (especially since Fig. 8 shows a 24-turn LTCC toroid achieving $Q_{\max} \approx 30$ near 250 MHz with SRF ~600 MHz, without a spiral $Q$/SRF comparison).
- **Equal-pitch ($p = d$) idealization favors toroids in practice:** Analysis: In real PCB and IC design rules, plated/filled via capture pads and hole-to-hole clearances typically enforce $d_{\text{via}} > w + s$, whereas planar spirals can pack traces at minimum $w + s$. Assuming $p = d$ overstates toroidal inductance density relative to spirals when via pitch is coarser than trace pitch.
- **Typographical error in Eq. (19) and empirical $l$:** Eq. (19) misprints $\pi / (ke)$ as $e\pi / k$, and $L_o$ correction $l = 105\text{ pH/mm}$ is fitted empirically to one PCB geometry ($b = 4.7\text{ mm}$) without cross-checking $l$ on LTCC or different trace widths.

## Benchmarks and tables

*Note: This paper contains zero numbered tables (`table_caption_count = 0`). The summary below consolidates the experimental technology parameters and key quantitative benchmarks reported across Sections II–IV.*

| Parameter / Metric | FR4 PCB | LTCC (Themex / Heraeus) | Source Section / Fig. |
|--------------------|---------|-------------------------|-----------------------|
| Via-hole pitch $d$ (and spiral pitch $p = w + s$) | $600\,\mu\text{m}$ | $500\,\mu\text{m}$ | Section IV-A |
| Metal trace width $w$ | $450\,\mu\text{m}$ | $300\,\mu\text{m}$ | Section IV-A |
| Metal-to-metal spacing $s$ | $150\,\mu\text{m}$ | $200\,\mu\text{m}$ | Section IV-A |
| Via-hole diameter | $300\,\mu\text{m}$ | $150\,\mu\text{m}$ | Section IV-A |
| Substrate thickness $h$ | $1.57\text{ mm}$, $0.83\text{ mm}$, $\approx 0$ | Multilayer LTCC (plot span $b/h \approx 0.9\text{–}3.5$) | Section IV-A, Figs. 10, 15 |
| Optimal toroid radius ratio $R_{\text{opt}}$ | $1/\sqrt{e} \approx 0.6065$ | $1/\sqrt{e} \approx 0.6065$ | Eq. (10), Fig. 11 |
| Spur-loop excess-perimeter factor $l$ | $105\text{ pH/mm}$ ($b = 4.7\text{ mm}$) | Not separately fitted | Eq. (22), Fig. 12 |
| Spiral-vs.-toroid crossover $(b/h)_{\text{th}}$ | $2.1$ ($b \approx 3.3\text{ mm}$ at $h = 1.57\text{ mm}$) | $2.1$ | Eq. (19), Figs. 14–15 |
| VNA measurement band & EM solver | $300\text{ kHz–}1\text{ GHz}$; Keysight E5071B + ADS + Momentum | $300\text{ kHz–}1\text{ GHz}$; Keysight E5071B + ADS + Momentum | Section IV-B, Figs. 8–9 |

## Figures

### Figure 1: Top: schematic of a toroidal inductor in multilayer technology. Bottom: relationship between main geometrical parameters.

![Figure 1](./figures/figure_01.png)

*Page 2. Interpretation: Defines the top/bottom strip and via-hole planar toroid geometry ($2a$, $2b$, $d$, feed port with omitted via) and the angular chord relation $\sin(\pi/N) = d/(2a)$.*

### Figure 2: Normalized inductance plot of a toroidal inductor as a function of the geometrical ratio R. Insets: layout views of the inductors for different values of R.

![Figure 2](./figures/figure_02.png)

*Page 3. Interpretation: Plots $L/L_{\max}$ from Eq. (7) (neglecting $L_o$) versus $R = a/b$, showing the unique maximum at $R_{\text{opt}} = 1/\sqrt{e} \approx 0.6065$ and contrasting sparse-periphery ($R < R_{\text{opt}}$) vs. hollow-center ($R > R_{\text{opt}}$) layouts.*

### Figure 3: Schematic of a circular planar spiral inductor.

![Figure 3](./figures/figure_03.png)

*Page 3. Interpretation: Illustrates the baseline circular planar spiral inductor with trace width $w$, spacing $s$, inner diameter $d_i$, and outer diameter $d_o$.*

### Figure 4: Top: prototype examples of PCB spiral. Bottom: optimum toroidal inductors.

![Figure 4](./figures/figure_04.png)

*Page 4. Interpretation: Photographs of SMA-connectorized FR4 PCB compact spiral inductors (top) and $R_{\text{opt}}$ toroidal inductors (bottom) across four footprint radii.*

### Figure 5: Example of LTCC inductor prototypes. Left (first column): using Themex ceramics technology. Right (two next columns): using Heraeus technology.

![Figure 5](./figures/figure_05.png)

*Page 4. Interpretation: Photographs of fabricated LTCC toroidal and compact spiral inductor prototypes on Themex Ceramix (white, left column) and Heraeus (blue, middle/right columns) substrates.*

### Figure 6: PCB single-winding toroidal inductor. Left: using a substrate thickness h = 1.57 mm. Right: same inductor corresponding to the limit h ≈ 0.

![Figure 6](./figures/figure_06.png)

*Page 4. Interpretation: Compares a standard $h = 1.57\text{ mm}$ PCB toroid (left) with its planarized $h \approx 0$ spur-shaped loop counterpart (right) fabricated by merging top and bottom traces on the top layer to isolate $L_o$.*

### Figure 7: PCB custom calibration kit for de-embedding SMA connector and pad effects from the inductor measurements. Clockwise from top-left: open, short, broadband load, and thru.

![Figure 7](./figures/figure_07.png)

*Page 5. Interpretation: Custom FR4 PCB de-embedding standards (open, $0\,\Omega$ SMD short, $51\,\Omega$ SMD broadband load, and thru) used to remove SMA launch and pad parasitics.*

### Figure 8: Equivalent inductance and quality factor as a function of frequency for an LTCC toroidal inductor. Thin red line: raw data before de-embedding of SMA connector and pad effects from the measurements. Thick black line: data after de-embedding.

![Figure 8](./figures/figure_08.png)

*Page 5. Interpretation: Shows that de-embedding a 24-turn LTCC toroid reduces extracted $L$ by $\Delta_L \approx 7\text{ nH}$, increases SRF by $\Delta_{\text{SRF}} \approx 300\text{ MHz}$ (to ~600 MHz), and raises peak $Q$ from ~22 to ~30.*

### Figure 9: Equivalent inductance and quality factor as a function of frequency for an LTCC toroidal inductor. Thick black line: data after de-embedding of SMA connector and pad effects from the measurements. Thin red line: momentum simulation.

![Figure 9](./figures/figure_09.png)

*Page 5. Interpretation: Demonstrates close agreement between de-embedded VNA measurements and Keysight Momentum planar EM simulations across ~2 MHz to 1 GHz.*

### Figure 10: Plots of the quasi-static inductance of PCB toroidal inductors as a function of the number of turns N. Solid symbols: experimental measurements. Outlined symbols: simulation results. Circles: results for substrate thickness h = 1.57 mm. Triangles: h = 0.83 mm. Squares: h ≈ 0.

![Figure 10](./figures/figure_10.png)

*Page 6. Interpretation: Raw measured and Momentum-simulated $L_{\text{DC}}$ versus $N \in \{12, 18, 24, 30, 32, 36, 40\}$ at $b = 4.7\text{ mm}$ for $h = 1.57\text{ mm}$ (peak ~158 nH), $h = 0.83\text{ mm}$ (peak ~89 nH), and $h \approx 0$ (12–19 nH).*

### Figure 11: Corrected values of the quasi-static inductance of PCB toroidal inductors after removal of the spur-shaped loop inductance Lo. Solid symbols: experimental measurements. Outlined symbols: simulation results. Circles and triangles: results for substrate thicknesses h = 1.57 mm and h = 0.83 mm, respectively. Dashed lines: theoretical curves given by (7) without considering the effect of Lo.

![Figure 11](./figures/figure_11.png)

*Page 6. Interpretation: Subtracting the $h \approx 0$ spur-loop inductance $L_o$ brings measured and simulated PCB toroidal inductances into parameter-free agreement with Eq. (7), peaking near $N \approx 30$ ($R \approx 0.61$).*

### Figure 12: Inductance Lo as a function of the number of turns of PCB toroidal inductors. Solid squares: experimental measurements. Outlined squares: simulation results. Dashed curve: values derived from the average circular loop model. Continuous line: values derived from the proposed corrected model.

![Figure 12](./figures/figure_12.png)

*Page 6. Interpretation: Shows that the average circular loop model (Eq. (2), dashed) underpredicts $L_o$ by ~5–10 nH, whereas adding $l\Delta P$ with $l = 105\text{ pH/mm}$ (Eq. (22), solid) matches experiments and simulations across $N = 12\text{–}40$.*

### Figure 13: Continuous line and dashed line: perimeters of the spur-shaped loop and average circular loop, respectively, as functions of the number of turns N. External radius b = 4.7 mm. Insets: schematic footprints of the loops for different values of N.

![Figure 13](./figures/figure_13.png)

*Page 7. Interpretation: Plots spur-loop perimeter $P$ (Eq. (20), peaking near 117 mm around $N \approx 25$) versus average circular perimeter $P_o$ (Eq. (21), rising gently from ~17 to ~30 mm), explaining the non-monotonic excess perimeter $\Delta P$ that vanishes as $N \to N_{\max} \approx 49$.*

### Figure 14: Quasi-static inductance of PCB inductors as a function of the external radius b. Solid symbols: experimental measurements. Outlined symbols: simulation results. Squares: optimum toroidal inductor results corrected from Lo. Triangles: spiral inductor results. Dashed line: theoretical dependence given by (8) and (9). Continuous line: closed formula for circular spiral inductors given by (16) and (17) and derived from [5].

![Figure 14](./figures/figure_14.png)

*Page 7. Interpretation: Log-log comparison on $h = 1.57\text{ mm}$ PCB confirms $b^2$ scaling for optimized toroids and $b^3$ scaling for compact spirals, crossing at $b \approx 3.3\text{ mm}$ (~55–65 nH).*

### Figure 15: Quasi-static inductance ratio of spiral and toroidal inductors as a function of the inductor aspect ratio b/h. Squares: data for PCB inductors. Circles: LTCC inductors. Continuous line: lineal behavior given by (18). Arrow: threshold value of 2.1 derived from theoretical analysis.

![Figure 15](./figures/figure_15.png)

*Page 7. Interpretation: Confirms the universal linear relation $L_{\text{spiral}} / L_{\text{toroidal}} = (k e / \pi)(b/h)$ across both PCB (squares) and LTCC (circles) prototypes, validating the $b/h = 2.1$ selection threshold.*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported |
| Data | Not reported |
| Supplement | Not reported (expanded version of IEEE RFIC 2016 [9]) |

## References

1. D. J. Perreault et al., "Opportunities and challenges in very high frequency power conversion," in *Proc. IEEE Appl. Power Electron. Conf. Expo.*, Feb. 2009, pp. 1–14 DOI: not found `[error]`
2. M. Araghchini et al., "A technology overview of the powerchip development program," *IEEE Trans. Power Electron.*, vol. 28, no. 9, pp. 4182–4201, Sep. 2013 DOI: not found `[unresolved]`
3. J. N. Burghartz, "On the design of RF spiral inductors on silicon," *IEEE Trans. Electron Devices*, vol. 50, no. 3, pp. 718–729, Mar. 2003 DOI: [10.1109/ted.2003.810474](https://doi.org/10.1109/ted.2003.810474) `[resolved]`
4. J. N. Burghartz, D. C. Edelstein, M. Soyuer, H. A. Ainspan, and K. A. Jenkins, "RF circuit design aspects of spiral inductors on silicon," *IEEE J. Solid-State Circuits*, vol. 33, no. 12, pp. 2028–2034, Dec. 1998 DOI: not found `[error]`
5. S. S. Mohan, M. del Mar Hershenson, S. P. Boyd, and T. H. Lee, "Simple accurate expressions for planar spiral inductances," *IEEE J. Solid-State Circuits*, vol. 34, no. 10, pp. 1419–1425, Oct. 1999 DOI: not found `[error]`
6. J. Craninckx and S. J. Steyaert, "A 1.8-GHz low-phase-noise CMOS VCO using optimized hollow spiral inductors," *IEEE J. Solid-State Circuits*, vol. 32, no. 5, pp. 736–744, May 1997 DOI: [10.1109/4.568844](https://doi.org/10.1109/4.568844) `[resolved]`
7. J. M. Lopez-Villegas, J. Samitier, C. Cane, P. Losantos, and J. Bausells, "Improvement of the quality factor of RF integrated inductors by layout optimization," *IEEE Trans. Microw. Theory Techn.*, vol. 48, no. 1, pp. 76–83, Jan. 2000 DOI: [10.1109/22.817474](https://doi.org/10.1109/22.817474) `[resolved]`
8. P. N. Murgatroyd, "Optimal design for multilayer air-cored toroidal inductors with circular windows," *Proc. Inst. Electr. Eng.—Electr. Power Appl.*, vol. 135, no. 5, pp. 202–209, Sep. 1988 DOI: not found `[error]`
9. J. M. Lopez-Villegas, N. Vidal, and J. A. del Alamo, "Toroidal versus spiral inductors in multilayered technologies," in *Proc. IEEE Radio Freq. Integr. Circuit Symp. (RFIC)*, May 2016, pp. 55–58 DOI: not found `[error]`
10. E. B. Rosa, "The self-inductance of a toroidal coil of rectangular section," *Bull. Bureau Standards*, vol. 4, no. 1, pp. 141–148, 1907 DOI: not found `[error]`
11. J. Pejtersen and A. Knott, "Design and measurement of planar toroidal transformers for very high frequency power applications," in *Proc. IEEE 7th Int. Power Electron. Motion Control Conf.*, 2012, pp. 688–692 DOI: not found `[error]`
12. R. C. Sullivan, W. Li, S. Prabhakaran, and S. Lu, "Design and fabrication of low-loss toroidal air-core inductors," in *Proc. IEEE Power Electron. Motion Control Conf. (ECCE)*, Jun. 2007, pp. 1754–1759 DOI: [10.1109/pesc.2007.4342265](https://doi.org/10.1109/pesc.2007.4342265) `[resolved]`
13. J. Sieiro, J. M. López-Villegas, J. Cabanillas, J. A. Osorio, and J. Samitier, "A physical frequency-dependent compact model for RF integrated inductors," *IEEE Trans. Microw. Theory Techn.*, vol. 50, no. 1, pp. 384–392, Jan. 2002 DOI: [10.1109/22.981290](https://doi.org/10.1109/22.981290) `[resolved]`
## Extraction notes

- Pass 0: scaffold; extract 15 figures (`table_caption_count = 0`); `audit_manifest.json` generated.
- Pass 0.5: `verify_caption_crops.py` exited 0 (all 15 figure PNGs include complete artwork and captions with non-flush borders).
- Pass 1: initial draft written in UTF-8 following `templates/paper-analysis.md`; DOIs resolved via `resolve_dois.py --write-md`.

### Pass 2 audit log:

- Page 1: fig_caps=[] table_caps=[] raster_imgs=[0]; Pass 2 — verified bibliographic block (title, 3 authors with IEEE grades, UB & MIT affiliations, Vol. 65 No. 2 pp. 423–431 Feb. 2017, DOI `10.1109/TMTT.2016.2645571`, grant numbers, RFIC 2016 note), Abstract, Index Terms, and Section I Introduction (refs [1]–[9] captured).
- Page 2: fig_caps=[1] table_caps=[] raster_imgs=[3]; Pass 2 — added `### Figure 1:` and `./figures/figure_01.png`; captured Section II Equations (1)–(10), including $L_o$ average circular loop model and $R_{\text{opt}} = 1/\sqrt{e} = 0.6065\ldots$ derivation; refs [10]–[12] captured.
- Page 3: fig_caps=[2,3] table_caps=[] raster_imgs=[3]; Pass 2 — added `### Figure 2:` and `### Figure 3:` with embeds; captured Section III Equations (11)–(17), Mohan [5] parameters ($c_1=1, c_2=2.46, c_3=0, c_4=0.2$, $k=0.55$), and $b^3$ vs. $b^2$ scaling; ref [13] captured.
- Page 4: fig_caps=[4,5,6] table_caps=[] raster_imgs=[4]; Pass 2 — added `### Figure 4:` through `### Figure 6:` with embeds; captured Equations (18)–(19) ($b/h = 2.1$ threshold) and Section IV-A fabrication dimensions ($d$, $w$, $s$, via diameters, PCB thicknesses $1.57\text{ mm}$, $0.83\text{ mm}$, $h \approx 0$, Themex/Heraeus LTCC).
- Page 5: fig_caps=[7,8,9] table_caps=[] raster_imgs=[3]; Pass 2 — added `### Figure 7:` through `### Figure 9:` with embeds; captured Section IV-B VNA (`E5071B`, `N4431-60003`, 300 kHz–1 GHz), custom SMD 0603/0402 $0\,\Omega$/$51\,\Omega$ calibration kit, ADS de-embedding ($\Delta_L \approx 7\text{ nH}$, $\Delta_{\text{SRF}} \approx 300\text{ MHz}$, $Q_{\max}$ 22 to 30), and Momentum EM setup; captured Section IV-C start ($b = 4.7\text{ mm}$).
- Page 6: fig_caps=[10,11,12] table_caps=[] raster_imgs=[4]; Pass 2 — added `### Figure 10:` through `### Figure 12:` with embeds; captured turn counts $N = 12, 18, 24, 30, 32, 36, 40$, $L_o$ subtraction validation, and Section IV-C Equations (20)–(21) for spur-loop perimeter $P$ and circular perimeter $P_o$.
- Page 7: fig_caps=[13,14,15] table_caps=[] raster_imgs=[4]; Pass 2 — added `### Figure 13:` through `### Figure 15:` with embeds; captured Equation (22) ($l = 105\text{ pH/mm}$) and Section IV-D crossover ($b \approx 3.3\text{ mm}$ on PCB, $b/h = 2.1$ across PCB & LTCC, 3rd-order polynomial spiral interpolation).
- Page 8: fig_caps=[] table_caps=[] raster_imgs=[1]; Pass 2 — captured Section V (substrate thickness classification), Section VI Conclusion (future $Q$/SRF selection rules), Acknowledgment (Dr. F. M. Ramos, Francisco Albero Electronica, S.A.), all 13 References, and first author bio.
- Page 9: fig_caps=[] table_caps=[] raster_imgs=[2]; Pass 2 — checked author biographies of N. Vidal and Jesús A. del Alamo; no extra figures, tables, or equations present.

### Pass 3 accuracy audit:

- Verified: All author names, IEEE grades, affiliations, volume/issue/pages (Vol. 65, No. 2, pp. 423–431, Feb. 2017), and DOI (`10.1109/TMTT.2016.2645571`) against `page01_render.png`.
- Verified: All 15 figure captions verbatim against `audit_manifest.json` and visual page renders, and visually verified every `./figures/figure_01.png`–`./figures/figure_15.png` against pages 2–7.
- Verified: Table extraction manifest via `verify_table_extraction.py --json` (`tables: []`, confirming `table_caption_count = 0`); PCB and LTCC dimensions ($d = 600/500\,\mu\text{m}$, $w = 450/300\,\mu\text{m}$, $s = 150/200\,\mu\text{m}$, via $300/150\,\mu\text{m}$, $h = 1.57\text{ mm}, 0.83\text{ mm}, \approx 0$) and VNA/calibration values ($300\text{ kHz–}1\text{ GHz}$, $0\,\Omega$/$51\,\Omega$, SMD 0603/0402, $\Delta_L \approx 7\text{ nH}$, $\Delta_{\text{SRF}} \approx 300\text{ MHz}$, $l = 105\text{ pH/mm}$, $b \approx 3.3\text{ mm}$, $b/h = 2.1$) checked against `page04_render.png`–`page07_render.png`.
- Corrected: Noted the typographical inversion in Eq. (19) on page 4 (the PDF prints $e\frac{\pi}{k} = 2.1$, whereas solving Eq. (18) = 1 gives $\frac{\pi}{ke} = 2.101\ldots$) and fixed minor PDF ligature/spacing artifacts (e.g., `ﬁrst` -> `first`, `$51\ \Omega$` spacing) in UTF-8 prose.

### Pass 3: Figure selection

All 15 figures visually inspected (`c_column_raster` vs `a_column_vector` candidates) and confirmed via `select_figure.py` (`c_column_raster` provides clean, non-flush margins around full artwork and complete caption with zero neighbor-column bleed):

- Fig. 1: `c_column_raster` — complete top/bottom schematic + geometry inset and full caption.
- Fig. 2: `c_column_raster` — complete normalized inductance curve, three layout insets, and full caption.
- Fig. 3: `c_column_raster` — complete circular spiral schematic with $w, s, d_i, d_o$ labels and full caption.
- Fig. 4: `c_column_raster` — complete 8-prototype PCB photograph (top spirals, bottom toroids) and full caption.
- Fig. 5: `c_column_raster` — complete LTCC Themex/Heraeus prototype photograph and full caption.
- Fig. 6: `c_column_raster` — complete PCB $h = 1.57\text{ mm}$ vs. $h \approx 0$ side-by-side photograph and full caption.
- Fig. 7: `c_column_raster` — complete custom PCB open/short/load/thru calibration kit photo and full caption.
- Fig. 8: `c_column_raster` — complete de-embedding $L$/$Q$ plot with inset photo, $\Delta_L$, $\Delta_{\text{SRF}}$, and full caption.
- Fig. 9: `c_column_raster` — complete measured-vs.-Momentum $L$/$Q$ plot and full caption.
- Fig. 10: `c_column_raster` — complete raw $L_{\text{DC}}$ vs. $N$ plot ($h = 1.57, 0.83, \approx 0$) and full caption.
- Fig. 11: `c_column_raster` — complete $L_o$-corrected $L_{\text{DC}}$ vs. $N$ plot with Eq. (7) curves and full caption.
- Fig. 12: `c_column_raster` — complete $L_o$ vs. $N$ plot (Eq. (2) vs. Eq. (22)) and full caption.
- Fig. 13: `c_column_raster` — complete $P$ vs. $P_o$ perimeter plot with loop footprint insets and full caption.
- Fig. 14: `c_column_raster` — complete log-log $L_{\text{DC}}$ vs. $b$ crossover plot and full caption.
- Fig. 15: `c_column_raster` — complete $L_{\text{spiral}}/L_{\text{toroidal}}$ vs. $b/h$ plot with $2.1$ threshold arrow and full caption.
