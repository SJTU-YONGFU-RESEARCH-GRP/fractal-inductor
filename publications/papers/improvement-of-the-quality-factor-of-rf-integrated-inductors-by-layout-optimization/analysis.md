# Improvement of the Quality Factor of RF Integrated Inductors by Layout Optimization

## Bibliographic information

| Field | Value |
|-------|-------|
| Authors | José M. López-Villegas, Josep Samitier, Charles Cané, Pere Losantos, and Joan Bausells |
| Affiliations | J. M. López-Villegas, J. Samitier: Department of Electronics, University of Barcelona, E-08028 Barcelona, Spain; C. Cané, P. Losantos, J. Bausells: National Microelectronics Center (CNM), E-08193 Bellaterra, Spain |
| Venue | IEEE Transactions on Microwave Theory and Techniques |
| Venue type | journal |
| Year | 2000 |
| Volume / issue / pages | Vol. 48, No. 1, pp. 76–83 (January 2000) |
| Paper DOI | Not printed in PDF (Publisher Item Identifier: S 0018-9480(00)00213-1) |
| arXiv | Not applicable |
| URL | Not printed in PDF |
| Keywords | Inductor layout optimization, integrated RF inductor, silicon micromachining for RF applications, silicon RFIC's |
| Open access | No (0018-9480/00$10.00 © 2000 IEEE) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- **Problem:** Even after removing the lossy silicon substrate underneath planar RF integrated inductors via micromachining, eddy currents induced by time-varying magnetic flux through the metal turns limit the quality ($Q$) factor, especially in inner turns of constant-width spirals where magnetic field peaks.
- **Method:** Formulates an analytical coil series-resistance model combining sheet-resistance ohmic loss ($\propto r_s(f)/w_n$) and eddy-current loss ($\propto C g_n^2 f^2 w_n^2$), calibrates a single geometry-independent fitting constant $C$ via planar EM simulations (HP Momentum with edge meshing), and iteratively solves per-turn optimal strip widths $w_{\text{opt},n} = \sqrt[3]{r_s(f)/(2 C g_n^2 f^2)}$ to produce a variable strip-width (tapered) spiral layout.
- **Main result:** Simulated 20-nH 8-turn square spiral optimized for 3.5 GHz achieves $Q > 40$ (~1.6× / up to 60% higher than the best constant-width 20-nH coil); fabricated 34 ± 1 nH square spiral in silicon MCM-D with backside micromachining optimized for 1.5 GHz achieves measured $Q \approx 17$ at 1.5 GHz (outperforming 16-µm, 36-µm, and 51-µm constant-width peers from ~600 MHz to 2 GHz).
- **Why it matters:** Provides a systematic, fast semi-analytical layout optimization method that outperforms hollow-spiral inner-turn removal and generalizes to arbitrary planar topologies (e.g., octagonal spirals) and low-loss or suspended-membrane technologies.

## Problem statement

On-chip planar spiral inductors on standard low-resistivity silicon substrates suffer severe performance degradation due to capacitive coupling into the substrate and magnetically induced substrate eddy-current losses, which depress both self-resonant frequency (SRF) and quality factor ($Q$). While silicon micromachining techniques (removing the silicon substrate beneath the spiral via backside etching) largely eliminate substrate-related losses and boost SRF and $Q$, metal conductor losses—specifically frequency-dependent eddy currents induced inside the metal strips by the coil's own time-varying magnetic flux—become the dominant remaining $Q$ bottleneck.

In conventional constant-strip-width spiral inductors, this magnetically induced loss is heavily concentrated in the innermost turns where the perpendicular magnetic field is highest, whereas ohmic sheet-resistance loss dominates the longer outer turns where the magnetic field is weaker. Prior work proposed simply deleting the inner turns ("hollow" spiral inductors) [9], which sacrifices inductance efficiency and area without optimizing the trade-off across all turns. A systematic, quantitative method is needed to choose the strip width of every turn independently to minimize total series resistance at a target operating frequency.

## Motivation

High-$Q$ integrated inductors are essential passive components for RFICs such as low-phase-noise VCOs, LNAs, and integrated filters on silicon. As RF micromachining (bulk silicon etching beneath passives) and low-loss substrates (or multichip-module MCM-D stacks) remove substrate loss from the dominant loss budget, maximizing $Q$ shifts from mitigating substrate conductivity to balancing ohmic resistance against eddy-current current crowding inside the metal coil itself.

Furthermore, planar electromagnetic (EM) solvers such as HP Momentum require fine edge meshing (dividing each strip cell across its width to capture current redistribution) to reproduce eddy-current losses accurately, making brute-force full-EM optimization over $N$ independent turn widths computationally expensive. An analytical resistance model calibrated by a small number of constant-width EM simulations enables rapid, systematic optimization of $N$-turn variable-width coils across the 1–10 GHz band.

## Prior art

- **Silicon substrate inductors and limits:** Warner and Fordemwalt [1] and Nguyen and Meyer [2] established silicon IC-compatible planar inductors and documented how conductive silicon substrates degrade $Q$ and SRF via capacitive and inductive substrate coupling.
- **Micromachined / suspended RF inductors and shielding:** Chang, Abidi, and Gaitan [3] demonstrated large suspended inductors on silicon via front-side selective etching in 2-µm CMOS; Chi and Rebeiz [4] applied micromachining to planar microwave/mm-wave lumped-element filters; Rofougaran et al. [5] used suspended inductors in a 1-GHz CMOS direct-conversion receiver; López-Villegas et al. [6] previously studied CMOS and Si-micromachined RF passives and decomposed total loss into substrate vs. strip-metal losses; Weller et al. [7] and Drayton and Katehi [8] used silicon micromachining for microshield lines and self-packaged RF circuits.
- **Hollow spiral inductors for eddy-current reduction:** Craninckx and Steyaert [9] recognized that magnetically induced eddy currents concentrate losses in the inner turns of constant-width inductors and proposed eliminating the central turns ("hollow spiral inductors") in a 1.8-GHz CMOS VCO. López-Villegas et al. argue that deleting inner turns is suboptimal and instead keep the full spiral while grading turn widths from narrow inner turns to wide outer turns.

## Category of work

Primary: `circuit-design`  
Secondary: `circuit-theory`  
Note: Variable strip-width RF planar spiral inductor layout optimization combining analytical eddy-current + ohmic series-resistance modeling with silicon MCM-D micromachining validation.

## Method / approach

The authors first establish via EM simulation (HP Momentum) that capturing magnetically induced losses after silicon removal requires **edge meshing**—subdividing each metal-strip cell transversely into three sub-cells (Fig. 5(b)) so current redistribution across the strip width can be represented, whereas a **simple mesh** (one average current vector per strip width, Fig. 5(a)) misses eddy-current loops and overpredicts $Q$ by roughly 2× after silicon etching (Fig. 8). Both mesh types incorporate frequency-dependent sheet resistance for skin effect.

Next, assuming each turn $n \in \{1,\dots,N\}$ (numbered from innermost $n=1$ to outermost $n=N$) has strip width $w_n$ much smaller than turn length $l_n$ and total coil length smaller than the operating wavelength (uniform current phase along the coil), each turn is modeled as a square current loop of equivalent side parameter $d_n$. The perpendicular magnetic field $B_n$ at turn $n$ is decomposed into self, inner-turn, and outer-turn contributions by averaging values at the midpoint of one side and one vertex:

$$B_n = B_{n,n} + B_{n,\text{in}} + B_{n,\text{out}} \qquad (1)$$

$$B_{n,n} = \frac{\mu_o I}{4\pi d_n}\left(\frac{\sqrt{5}}{2} + \frac{\sqrt{2}}{4}\right) \qquad (2\text{a})$$

$$B_{n,\text{in}} = \frac{\mu_o I}{4\pi}\sum_{k=1}^{n-1}\left(-\frac{\sqrt{d_k^2 + (d_n - d_k)^2}}{d_k(d_n - d_k)} + \frac{\sqrt{d_k^2 + (d_n + d_k)^2}}{d_k(d_n + d_k)} + \sqrt{2}\frac{d_n}{d_n^2 - d_k^2} - \frac{\sqrt{(d_n - d_k)^2 + (d_n + d_k)^2}}{d_n^2 - d_k^2}\right) \qquad (2\text{b})$$

$$B_{n,\text{out}} = \frac{\mu_o I}{4\pi}\sum_{k=n+1}^{N}\left(\frac{\sqrt{d_k^2 + (d_k - d_n)^2}}{d_k(d_k - d_n)} + \frac{\sqrt{d_k^2 + (d_k + d_n)^2}}{d_k(d_k + d_n)} + \sqrt{2}\frac{d_k}{d_k^2 - d_n^2} + \frac{\sqrt{(d_k - d_n)^2 + (d_k + d_n)^2}}{d_k^2 - d_n^2}\right) \qquad (2\text{c})$$

where $\mu_o$ is vacuum permeability, $I$ is coil current, $N$ is the number of turns, and $d_n$ and $l_n$ for a square spiral satisfy:

$$d_n = \frac{l_n}{8} \qquad (3)$$

$$l_n = l_{n-1} + s_{n-1} + 6s_n + s_{n+1} + \frac{7w_{n-1} + 9w_n}{2} \qquad (4)$$

with $s_n$ the turn-to-turn spacing between turns $n$ and $n-1$ (and $s_0 = 0$). Writing $B_n$ linearly in current defines the purely geometrical factor $g_n$:

$$B_n = g_n I \qquad (5)$$

Applying Faraday's law $\oint E_n \, dc = -d\Phi_n/dt$ (Eq. 6) around turn $n$ gives the induced electric field $E_n$ at the strip edges and corresponding current-density perturbation $\Delta j_n$:

$$2 l_n E_n = -w_n l_n \frac{dB_n}{dt} \qquad (7)$$

$$\Delta j_n = \sigma E_n = -\frac{w_n}{2}\frac{dB_n}{dt}\sigma \qquad (8)$$

Because eddy losses scale with $\Delta j_n^2 \propto (f g_n w_n)^2$, assuming sinusoidal excitation yields the total series resistance $R_s$:

$$R_s = \sum_{n=1}^{N}\left[\frac{r_s(f)}{w_n} + C g_n^2 f^2 w_n^2\right] l_n \qquad (9)$$

where $r_s(f)$ is the frequency-dependent metal sheet resistance, $f$ is operating frequency, and $C$ is a fitting constant extracted from a small sweep of constant-width EM simulations (or measurements). For constant strip width $w$, minimizing (9) gives:

$$w_{\text{opt}} = \sqrt[3]{\frac{r_s(f)}{2 k f^2}} \qquad (10), \qquad k = C \frac{\sum_{n=1}^{N} g_n^2 l_n}{\sum_{n=1}^{N} l_n} \qquad (11)$$

Matching $w_{\text{opt}}$ to simulated constant-width optima yields $k$ and hence $C$. Minimizing $R_s$ independently with respect to $w_1,\dots,w_N$ yields the per-turn optimum strip width:

$$w_{\text{opt},n} = \sqrt[3]{\frac{r_s(f)}{2 C g_n^2 f^2}} \qquad (12)$$

**Iterative optimization algorithm (Section III):**
1. Initialize strip widths $\{w_n\}$ (e.g., uniform width across all turns).
2. Using $N$, $\{s_n\}$, $l_1$, and current $\{w_n\}$, compute $l_n$ and $d_n$ for every turn via (3) and (4).
3. Evaluate $B_n$ via (1)–(2) and extract geometrical factors $\{g_n\}$ via (5).
4. Update strip widths $\{w_n\}$ via (12).
5. Repeat steps 2–4 until $\{w_n\}$ converges to desired accuracy.

### Notation table

| Symbol | Meaning |
|--------|---------|
| $N$ | Number of spiral turns ($n=1$ innermost, $n=N$ outermost) |
| $w_n, s_n$ | Metal strip width of turn $n$; spacing between turns $n$ and $n-1$ |
| $l_n, d_n$ | Length of turn $n$ (Eq. 4); effective half-side / geometry parameter $l_n/8$ (Eq. 3) |
| $B_n, g_n$ | Averaged perpendicular magnetic field at turn $n$; geometrical field factor $B_n/I$ |
| $r_s(f), \sigma$ | Frequency-dependent metal sheet resistance; metal conductivity |
| $C, k$ | Eddy-loss fitting constant (Eq. 9); length-weighted $C g_n^2$ average (Eq. 11) |

## Experimental setup

- **Technology stack (MCM-D + Si micromachining):**
  - Three p-type silicon layers (thickness / resistivity): $375\ \mu\text{m}$ / $0.01\ \Omega\cdot\text{cm}$, $16\ \mu\text{m}$ / $10\ \Omega\cdot\text{cm}$, and $4\ \mu\text{m}$ / $1\ \Omega\cdot\text{cm}$.
  - Dielectric stack: $3\ \mu\text{m}$ $\text{SiO}_2$ layer on silicon, followed by three $4\ \mu\text{m}$-thick polyimide layers.
  - Metallization: Three metal levels ($M1$ on $\text{SiO}_2$; $M2$ and $M3$ between polyimide layers); coil formed in top metal $M3$ (sheet resistance $20\ \text{m}\Omega$); center via connects $M3$ to $M2$ (same sheet resistance) for underpass access; interconnected $M1/M2/M3$ ground ring surrounds the inductor; backside etching windows remove silicon underneath the coil.
- **Test structures:**
  - *Section II baseline inductor (Fig. 1):* 4.5-turn square spiral, $30\ \mu\text{m}$ strip width, $20\ \mu\text{m}$ spacing, $30\ \mu\text{m}$ $M2$ underpass, GSG pads on left/right.
  - *Section III simulation study (Figs. 9–11):* 8-turn 20-nH square spirals; constant-width sweep uses $w + s = 50\ \mu\text{m}$ ($w \in [10, 40]\ \mu\text{m}$); optimized 3.5-GHz layout uses fixed $s = 30\ \mu\text{m}$ and variable $w_n$.
  - *Section IV fabricated test IC (Fig. 12):* Four square spirals on one MCM-D + Si-micromachined chip, all with low-frequency plateau inductance $34 \mp 1\ \text{nH}$ (as printed; i.e., $34 \pm 1\ \text{nH}$): three constant-width references ($16\ \mu\text{m}$, $36\ \mu\text{m}$, $51\ \mu\text{m}$) and one layout optimized for $1.5\ \text{GHz}$, plus on-chip deembedding structures.
- **Simulation tool:** HP Momentum planar EM solver with full MCM-D layer stack (air replacing silicon layers after etching), comparing simple mesh vs. 3-subcell edge mesh with skin-effect sheet resistance.
- **Measurement setup:** HP8720C Vector Network Analyzer (50 MHz – 10 GHz), Cascade Microtech ACP-40 GSG air coplanar microprobes, line–reflect–match (LRM) calibration using Cascade LRM ISS 101 190 (GSG) substrate, plus on-chip pad deembedding test structures (Fig. 12).
- **Metrics:** Equivalent inductance $L_{\text{eq}}$, self-resonant frequency (SRF, zero-crossing of $L_{\text{eq}}$), and quality factor $Q$ vs. frequency.

## Results summary

- **Substrate etching impact (Section II.A, Figs. 3–4):** For the 4.5-turn baseline inductor (~9–9.5 nH low-frequency inductance), backside silicon removal increases SRF from ~7 GHz to $> 10\ \text{GHz}$ and raises peak $Q$ from $3.5$ (at 1.25 GHz) to $\approx 20$ (at 5 GHz), a ~5.7× improvement.
- **Meshing accuracy (Section II.B, Figs. 6–8):** Before silicon removal, simple and edge meshes both match measured $L_{\text{eq}}$ and $Q$ closely because substrate loss dominates. After silicon removal, both predict $L_{\text{eq}}$ well, but simple meshing severely overpredicts $Q$ (predicting ~40 vs. measured ~20 at 5 GHz) because it omits eddy-current loops; 3-subcell edge meshing closely tracks the measured $Q \approx 20$ curve.
- **Constant-width vs. variable-width 20-nH simulations at 3.5 GHz (Section III, Figs. 9–11):** Constant-width 8-turn 20-nH coils ($w+s=50\ \mu\text{m}$) exhibit a clear optimum width that shifts narrower as frequency rises (from $>40\ \mu\text{m}$ at 0.7 GHz down to ~25–30 $\mu\text{m}$ at 3.5 GHz, peaking around $Q \approx 24$–$26$). Applying the iterative optimization at 3.5 GHz ($s = 30\ \mu\text{m}$) yields a tapered spiral (narrow inner turns, wide outer turns, Fig. 10) with ~20 nH low-frequency inductance, SRF $\approx 8\ \text{GHz}$, and $Q > 40$ (~44 peak in Fig. 11)—about 1.6× (up to 60% better than) the best constant-width design.
- **Fabricated 34-nH IC validation at 1.5 GHz (Section IV, Figs. 12–14):** Measured and HP Momentum simulated $Q$ curves agree closely. The 1.5-GHz-optimized 34-nH inductor achieves measured $Q \approx 17$ at 1.5 GHz and outperforms all three constant-width references (16 µm, 36 µm, 51 µm) across ~600 MHz to 2 GHz. The relative gain over constant-width coils is smaller at 1.5 GHz than at 3.5 GHz because magnetically induced eddy losses scale as $f^2$ and are less dominant at lower frequency; the authors state the method works across 1–10 GHz for inductances from several nH to tens of nH.

## Contributions

- Analyzed planar RF inductor losses after silicon substrate removal using HP Momentum with simple vs. edge meshing, demonstrating that edge meshing is required to capture eddy-current losses accurately.
- Derived an analytical series-resistance model $R_s$ incorporating both sheet-resistance ohmic loss and Faraday-law-induced eddy-current loss via geometrical magnetic-field factors $g_n$.
- Proposed an iterative layout optimization algorithm that solves for per-turn optimal strip widths $w_{\text{opt},n}$ using a single fitting parameter $C$ calibrated from constant-width EM simulations.
- Validated the method in simulation (20-nH coil at 3.5 GHz, predicting $Q > 40$, ~60% improvement over constant-width) and in silicon MCM-D + backside micromachining hardware (34-nH coil at 1.5 GHz, achieving measured $Q \approx 17$).

## Innovations

- **Per-turn width grading from first-principles flux averaging:** Rather than removing inner turns entirely [9], the authors balance $r_s(f)/w_n$ ohmic loss against $C g_n^2 f^2 w_n^2$ eddy loss independently at each turn $n$, proving a $w_{\text{opt},n} \propto g_n^{-2/3} f^{-2/3}$ scaling law.
- **Single-constant EM calibration ($C$):** Instead of running $N$-dimensional full-wave optimization in an EM solver, the method collapses complex strip-edge current-crowding physics into one geometry-independent fitting constant $C$ extracted via Eq. (10)–(11) from just a few constant-width simulations.
- **Analysis:** By separating the purely geometric field factor $g_n$ (computed from closed-form square-loop Biot–Savart averages) from the frequency-dependent sheet resistance $r_s(f)$ and fitting constant $C$, the optimization loop runs analytically in milliseconds while remaining grounded in full-wave planar EM physics.

## Limitations and future work

- **Quasi-static / short-coil assumption:** Equations (1)–(5) assume $w_n \ll l_n$ and total coil length $\ll \lambda$ so current phase is uniform across all turns; at higher frequencies where coil length approaches wavelength, corrective phase-shift factors would be needed in (2).
- **Fixed inductance / spacing constraints:** Comparison and optimization hold number of turns $N$ and turn-to-turn spacing $s_n$ fixed (e.g., $s = 30\ \mu\text{m}$ in Fig. 10); joint optimization of $N$, $s_n$, and $w_n$ is not formulated.
- **Lower-frequency diminishing returns:** As shown at 1.5 GHz for the 34-nH device, improvement over the best constant-width inductor shrinks at lower frequencies where ohmic loss dominates over eddy-current loss.
- **Geometry scope:** Only square spirals are implemented and measured, though the authors note octagonal or other polygonal spirals can be supported by rewriting (2)–(4) for the target geometry.
- **Technology scope:** Best suited to micromachined (substrate-removed) or low-loss substrates; on standard lossy silicon without substrate etching, substrate loss dominates and masks eddy-current optimization gains (Fig. 7).

## Research opportunity

1. **Gap from prior art:** Earlier micromachined/suspended inductor works [3]–[6] focused on eliminating substrate loss without optimizing conductor geometry, while hollow-spiral designs [9] heuristically deleted inner turns rather than grading strip widths continuously across all turns.
2. **Gap from this paper:** The method assumes uniform current phase ($l_{\text{total}} \ll \lambda$), fixes turn count $N$ and spacing $s_n$ (keeping $s_n$ constant rather than co-optimizing $s_n$ for inter-turn capacitance / SRF vs. mutual coupling), leaves $C$ as an empirical EM fit without an explicit thick-metal/vertical-field correction, and only tests 1-layer $M3$ square spirals in MCM-D micromachining rather than modern multi-layer CMOS/RFSOI or differential/symmetric spirals.
3. **Concrete opportunities:**
   - **Analysis:** Extend Eq. (2)–(4) to octagonal, circular, and differential/center-tapped symmetric inductors (where return-path symmetry alters $B_{n,\text{in}}$ and $B_{n,\text{out}}$) and validate whether a single calibrated $C$ transfers across geometries within the same PDK stackup (building on Section III's suggestion to rewrite $g_n$).
   - **Analysis:** Jointly optimize $(w_n, s_n, N)$ subject to a target $L_{\text{eq}}$ and minimum SRF constraint by adding an analytical inter-turn + underpass capacitance term alongside Eq. (9), avoiding the SRF drop seen when outer turns widen excessively (Fig. 13/14 show the optimized 34-nH coil's SRF shifts slightly lower than the 16-µm coil).
   - **Analysis:** Incorporate distributed phase-shift / transmission-line corrections into Eq. (2) (as noted on p. 80) and proximity-effect coupling across multi-turn thick-copper IC stacks (e.g., IHP SG13G2 / FinFET RF BEOL or FR-4/Rogers PCB coils) to extend validity beyond 10 GHz and validate against open-source EM solvers (openEMS 3D FDTD) and `inductor_pcell` parameterized layouts.
   - **Analysis:** Quantify how $C$ varies with metal thickness, aspect ratio, and skin depth $\delta(f)$ so $C$ can be predicted analytically from stackup parameters rather than fitted per frequency.

## Pros and cons

### Pros

- **Physically transparent and mathematically compact:** Reduces an $N$-variable EM layout problem to closed-form Biot–Savart field sums (Eqs. 1–5) plus a cubic root per-turn update (Eq. 12), clearly explaining why inner turns must be narrow and outer turns wide.
- **Demonstrated EM + silicon hardware validation:** Proves both the simulation pitfall (simple vs. edge mesh in Fig. 8) and real fabricated gains on an MCM-D + backside-etched test chip with on-chip LRM + pad deembedding (Figs. 12–14).
- **Large high-frequency $Q$ gain without sacrificing inner turns:** Predicts $Q > 40$ at 3.5 GHz for 20 nH (~60% above constant-width optima) while keeping inner-turn magnetic contribution intact.

### Cons

- **Empirical fitting constant $C$ still requires EM calibration:** Analysis: Because $C$ is fitted from constant-width simulations at the target geometry/frequency (Eqs. 10–11), the method is semi-empirical rather than purely predictive across arbitrary metal thicknesses or spacings without re-calibrating $C$.
- **Trade-off on footprint and SRF is under-reported:** Analysis: Widening outer turns while keeping spacing $s = 30\ \mu\text{m}$ fixed (Fig. 10) enlarges outer-turn area and parasitic capacitance, visibly reducing SRF of the optimized 34-nH coil below that of the narrower-width reference coils in Figs. 13–14, yet die-area overhead and SRF trade-offs are not tabulated.
- **Small measured $Q$ improvement at 1.5 GHz and missing explicit width table:** Analysis: At 1.5 GHz (Fig. 13), the optimized 34-nH inductor achieves peak $Q \approx 17$ vs. ~15.5 for the 36-µm constant-width reference (~10% gain, narrower than the 60% simulated gain at 3.5 GHz), and the exact per-turn width vectors $\{w_n\}$ for Fig. 10 and Fig. 12 are never printed, hindering direct reproduction.

## Benchmarks and tables

`audit_manifest.json` reports `table_caption_count: 0` (the paper contains no numbered tables). Key quantitative results extracted from Sections II–IV and Figs. 3–14 are summarized below for convenience:

| Design / experiment | Turns / Inductance | Target $f$ | Condition / Geometry | Peak $Q$ (or $Q$ at $f$) | SRF | Source |
|---------------------|--------------------|------------|----------------------|--------------------------|-----|--------|
| Section II baseline (before Si etch) | 4.5 turns, ~9–9.5 nH | 1.25 GHz | Constant $w=30\ \mu\text{m}$, $s=20\ \mu\text{m}$ | 3.5 (at 1.25 GHz, meas.) | ~7 GHz | Sec. II.A, Figs. 3–4 |
| Section II baseline (after Si etch) | 4.5 turns, ~9–9.5 nH | 5 GHz | Constant $w=30\ \mu\text{m}$, $s=20\ \mu\text{m}$ | ~20 (at 5 GHz, meas.; ~40 simple mesh) | $>10$ GHz | Sec. II.A–B, Figs. 3–4, 8 |
| Section III 20-nH constant-width best | 8 turns, 20 nH | 3.5 GHz | Constant $w \approx 25\text{–}30\ \mu\text{m}$, $w+s=50\ \mu\text{m}$ | ~24–26 (sim.) | ~8–9 GHz | Sec. III, Figs. 9, 11 |
| Section III 20-nH optimized | 8 turns, ~20 nH | 3.5 GHz | Variable $w_n$, $s=30\ \mu\text{m}$ | $>40$ (sim., ~1.6× best constant-$w$) | ~8 GHz | Sec. III, Figs. 10–11 |
| Section IV 34-nH references | Square spiral, $34 \mp 1\ \text{nH}$ | 1.5 GHz | Constant $w \in \{16, 36, 51\}\ \mu\text{m}$ | ~11, ~15.5, ~14.5 peak (meas., Fig. 13) | ~3–5 GHz | Sec. IV, Figs. 12–14 |
| Section IV 34-nH optimized | Square spiral, $34 \mp 1\ \text{nH}$ | 1.5 GHz | Variable $w_n$, Si-etched MCM-D | ~17 at 1.5 GHz (meas., Fig. 13) | ~3.5 GHz | Sec. IV, Figs. 12–14 |

## Figures

### Figure 1: Top-view photograph of a four-and-one-half-turn square spiral RF integrated inductor, performed using silicon-based MCM technology, complemented with silicon micromachining postprocessing. The light square in the center corresponds to the area where silicon has been removed.

![Figure 1](./figures/figure_01.png)

*Page 2. Interpretation: Back-and-front illuminated micrograph of the 4.5-turn $30\ \mu\text{m}$-wide MCM-D square spiral showing the lighter central cavity where silicon has been etched away beneath the coil and the surrounding GSG pads and ground ring.*

### Figure 2: Cross view of the integration substrate underneath the inductor structure after silicon removal.

![Figure 2](./figures/figure_02.png)

*Page 2. Interpretation: Schematic cross-section of the three-layer p-type silicon stack, $3\ \mu\text{m}$ $\text{SiO}_2$, three $4\ \mu\text{m}$ polyimide layers, and $M1/M2/M3$ metallization over the backside-etched cavity.*

### Figure 3: Equivalent inductance of the structure shown in Fig. 1. Dot–dashed line corresponds to data before silicon removal. Continuous line corresponds to data after etching of the silicon substrate.

![Figure 3](./figures/figure_03.png)

*Page 2. Interpretation: Measured equivalent inductance vs. frequency (50 MHz–10 GHz) demonstrating that removing the silicon substrate increases the inductor self-resonant frequency from ~7 GHz to above 10 GHz.*

### Figure 4: Q factor of the inductor structure shown in Fig. 1. Data before silicon removal: (– - –) . Data after etching of the silicon substrate: (—).

![Figure 4](./figures/figure_04.png)

*Page 3. Interpretation: Measured quality factor vs. frequency showing peak $Q$ rising from 3.5 at 1.25 GHz before etching to ~20 at 5 GHz after silicon substrate removal.*

### Figure 5: Qualitative graph showing the two meshing procedures used to simulate the inductor's electrical behavior. (a) Simple mesh. (b) Edge mesh.

![Figure 5](./figures/figure_05.png)

*Page 3. Interpretation: Illustration of transverse current crowding near the inner edge of a spiral strip and how dividing each strip cell into three transverse sub-cells (edge mesh) captures eddy-current redistribution that a single-cell simple mesh averages to zero.*

### Figure 6: Comparison of the experimental and simulated equivalent inductance before silicon removal. The continuous line corresponds to the experimental data, ■ are the simulated results obtained using simple mesh, and ▲ are the simulated results obtained using edge mesh.

![Figure 6](./figures/figure_06.png)

*Page 3. Interpretation: Before silicon removal, both simple-mesh and edge-mesh HP Momentum simulations closely match the measured equivalent inductance and ~7 GHz SRF.*

### Figure 7: Comparison of the experimental and simulated Q factor before silicon removal. Continuous line corresponds to the experimental data, ■ are the simulated results obtained using simple mesh, and ▲ are the simulated results obtained using edge mesh.

![Figure 7](./figures/figure_07.png)

*Page 4. Interpretation: Before silicon removal, simple and edge meshes both predict $Q$ close to measurement (peaking near 3.5–4) because conductive silicon substrate losses dominate over metal eddy losses.*

### Figure 8: Comparison of the experimental and simulated Q factor after silicon removal. Continuous line corresponds to the experimental data, ■ are the simulated results obtained using simple mesh, and ▲ are the simulated results obtained using edge mesh.

![Figure 8](./figures/figure_08.png)

*Page 4. Interpretation: After silicon removal, simple meshing severely overpredicts $Q$ (~40 vs. ~20 at 5 GHz), whereas 3-subcell edge meshing accurately reproduces the measured $Q$ curve by accounting for magnetically induced eddy losses.*

### Figure 9: Q factor as a function of the metal strip width for different 20-nH RF integrated inductors. ■ are the obtained Q factors at 0.7-GHz frequency of operation, ▲ 1 GHz, ● 1.5 GHz, ▼ 2.5 GHz, and ♦ 3.5 GHz.

![Figure 9](./figures/figure_09.png)

*Page 4. Interpretation: Simulated $Q$ vs. constant strip width ($10\text{–}40\ \mu\text{m}$, $w+s=50\ \mu\text{m}$) for 8-turn 20-nH inductors across 0.7–3.5 GHz, showing an optimal strip width that narrows at higher frequencies due to $f^2$-growing eddy losses.*

### Figure 10: Optimized 20-nH inductor's layout for a working frequency of 3.5 GHz.

![Figure 10](./figures/figure_10.png)

*Page 6. Interpretation: Resulting 8-turn square spiral layout ($s = 30\ \mu\text{m}$) generated by the iterative algorithm for 3.5 GHz, exhibiting narrow inner turns to suppress eddy currents and wide outer turns to minimize ohmic resistance.*

### Figure 11: Q factor as a function of frequency for different eight-turns 20-nH RF integrated inductors: (– - –) corresponds to an inductor performed using a metal strip 10-μm wide, (– – –) 25 μm, (- - - - - -) 40 μm, and (—) optimized layout of Fig. 10.

![Figure 11](./figures/figure_11.png)

*Page 6. Interpretation: HP Momentum simulated $Q$ vs. frequency comparing the 3.5-GHz optimized layout ($Q > 40$, ~1.6× improvement) against 10-µm, 25-µm, and 40-µm constant-width 20-nH inductors.*

### Figure 12: Top-view photograph of the IC designed to test the inductor's layout optimization method. Three constant strip-width inductors are integrated together with the optimized layout. Some test structures are also included to allow pad deembedding purposes.

![Figure 12](./figures/figure_12.png)

*Page 6. Interpretation: Die micrograph of the fabricated MCM-D + Si-micromachined test IC containing 16-µm (top left), 36-µm (top right), and 51-µm (bottom left) constant-width 34-nH inductors, the 1.5-GHz optimized inductor (bottom right), and calibration/pad-deembedding structures.*

### Figure 13: Experimental Q factors as a function of frequency for the inductor structures on Fig. 12. (– - –) corresponds to the inductor performed using a metal strip 16-μm wide, (– – –) 36 μm, (- - - - - -) 51 μm, and (—) optimized layout.

![Figure 13](./figures/figure_13.png)

*Page 7. Interpretation: Measured $Q$ vs. frequency for the four fabricated 34-nH inductors, confirming that the optimized layout achieves $Q \approx 17$ at 1.5 GHz and outperforms all constant-width peers from ~600 MHz to 2 GHz.*

### Figure 14: Simulated Q factors as a function of frequency for the inductor structures on Fig. 12. (– - –) corresponds to the inductor performed using a metal strip 16-μm wide, (– – –) 36 μm, (- - - - - -) 51 μm, and (—) optimized layout.

![Figure 14](./figures/figure_14.png)

*Page 7. Interpretation: HP Momentum simulated $Q$ vs. frequency for the four 34-nH test structures of Fig. 12, showing close agreement with the experimental curves in Fig. 13.*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported |
| Data | Not reported |
| Supplement | Not reported |

## References

1. R. M. Warner and J. N. Fordemwalt, Eds., "Integrated Circuits Design. Principles and Fabrication," New York: McGraw-Hill, 1965, p. 267 DOI: not found `[unresolved]`
2. N. M. Nguyen and R. G. Meyer, "Si IC compatible inductors and LC passive filters," *IEEE J. Solid-State Circuits*, vol. 25, pp. 1028–1031, Aug. 1990 DOI: [10.1109/4.58301](https://doi.org/10.1109/4.58301) `[resolved]`
3. J. Y. C. Chang, A. A. Abidi, and M. Gaitan, "Large suspended inductors on silicon and their use in a 2-µm CMOS RF amplifier," *IEEE Electron Device Lett.*, vol. 14, pp. 246–248, May 1993 DOI: [10.1109/55.215182](https://doi.org/10.1109/55.215182) `[resolved]`
4. C. Y. Chi and G. M. Rebeiz, "Planar microwave and millimeter wave lumped element and coupled line filters using micromachining techniques," *IEEE Trans. Microwave Theory Tech.*, vol. 43, pp. 730–738, Apr. 1995 DOI: [10.1109/22.375218](https://doi.org/10.1109/22.375218) `[resolved]`
5. A. Rofougaran, J. Y. C. Chang, M. Rofougaran, and A. A. Abidi, "A 1 GHz CMOS RF front-end IC for a direct conversion wireless receiver," *IEEE J. Solid-State Circuits*, vol. 31, pp. 880–889, July 1996 DOI: [10.1109/4.508199](https://doi.org/10.1109/4.508199) `[resolved]`
6. J. M. López-Villegas, J. Samitier, J. Bausells, A. Merlos, C. Cané, and R. Knöche, "Study of integrated RF passive components performed using CMOS and Si micromachining technologies," *J. Micromech. Microeng.*, vol. 7, pp. 162–164, 1997 DOI: [10.1088/0960-1317/7/3/022](https://doi.org/10.1088/0960-1317/7/3/022) `[resolved]`
7. T. M. Weller, L. P. B. Katehi, and G. M. Rebeiz, "High performance microshield line components," *IEEE Trans. Microwave Theory Tech.*, vol. 43, pp. 534–543, 1995 DOI: [10.1109/22.372098](https://doi.org/10.1109/22.372098) `[resolved]`
8. R. F. Drayton and L. P. B. Katehi, "Development of self-packaged high frequency circuits using micromachining techniques," *IEEE Trans. Microwave Theory Tech.*, vol. 43, pp. 2073–2080, 1995 DOI: [10.1109/22.414543](https://doi.org/10.1109/22.414543) `[resolved]`
9. J. Craninckx and S. J. Steyaert, "A 1.8-GHz low-phase-noise CMOS VCO using optimized hollow spiral inductors," *IEEE J. Solid-State Circuits*, vol. 32, pp. 736–744, May 1997 DOI: [10.1109/4.568844](https://doi.org/10.1109/4.568844) `[resolved]`
## Extraction notes

- Pass 0: scaffold; extract figures/tables (`capture_figures.py`, `capture_tables.py`); `audit_manifest.json` generated (8 pages, 14 figure captions, 0 table captions).
- Pass 0.5: `verify_caption_crops.py` initially failed on Figs. 6, 7, 8 due to bottom-edge flush / 4th caption line truncation (`pdf_captions.py` stopped before the final line after symbol glyphs `▲`); re-clipped Figs. 6, 7, 8 via `render_pdf_clip.py --zoom 3 --white-pad 12` to `candidates/figure_06_z_manual.png`, `candidates/figure_07_z_manual.png`, `candidates/figure_08_z_manual.png`, recorded exact PyMuPDF caption bounding boxes `caption_bbox_pt` in `figures_manifest.json`, selected `z_manual`, and verified `verify_caption_crops.py` exited 0 (`Caption-crop verification OK`).
- Pass 1: initial UTF-8 draft written from full 8-page PDF text and page renders (`audit_pages/page01_render.png`–`page08_render.png`).

### Pass 2 audit log:

- Page 1: fig_caps=[] table_caps=[] raster_imgs=0; Pass 2 — captured title, full author list/IEEE memberships, affiliations (University of Barcelona, CNM Bellaterra), venue (IEEE Trans. MTT, vol. 48, no. 1, Jan. 2000, pp. 76–83), PII `S 0018-9480(00)00213-1`, received date Oct. 27, 1998, project grants TIC98-0836-C02-01/02, abstract, index terms, Section I problem/motivation/prior-art framing [1]–[9], and Section II.A start.
- Page 2: fig_caps=[1,2,3] table_caps=[] raster_imgs=3; Pass 2 — added Figs. 1–3 with captions/interpretations, captured MCM-D stackup (3 p-type Si layers: 375 µm/0.01 Ω·cm, 16 µm/10 Ω·cm, 4 µm/1 Ω·cm; 3 µm SiO2; three 4 µm polyimide layers; M3 20 mΩ sheet resistance, 30 µm width, 20 µm spacing, M2 underpass, M1/M2/M3 ground ring), VNA setup (HP8720C 50 MHz–10 GHz, Cascade ACP-40 GSG probes, LRM ISS 101 190 calibration), and measured results (SRF 7 GHz -> >10 GHz; Q 3.5 at 1.25 GHz -> ~20 at 5 GHz).
- Page 3: fig_caps=[4,5,6] table_caps=[] raster_imgs=3; Pass 2 — added Figs. 4–6, captured Section II.B HP Momentum planar EM setup (simple mesh vs. 3-subcell edge mesh with skin-effect sheet resistance, air replacing silicon) and comparison before/after etching.
- Page 4: fig_caps=[7,8,9] table_caps=[] raster_imgs=3; Pass 2 — added Figs. 7–9, captured Section III series-resistance formulation, 20-nH constant-width sweep ($w+s=50\ \mu\text{m}$, $f \in \{0.7, 1, 1.5, 2.5, 3.5\}\ \text{GHz}$), quasi-static assumptions, and Eq. (1).
- Page 5: fig_caps=[] table_caps=[] raster_imgs=0; Pass 2 — verified and transcribed Eqs. (2a)–(11) directly from `audit_pages/page05_render.png` (Biot–Savart square-loop field averages, turn-length recurrence, Faraday's law, $\Delta j_n$, $R_s$, constant-width optimum $w_{\text{opt}}$ and $k$); captured high-frequency phase-shift limitation.
- Page 6: fig_caps=[10,11,12] table_caps=[] raster_imgs=3; Pass 2 — added Figs. 10–12, transcribed Eq. (12) and the 5-step iterative optimization algorithm, captured 20-nH 3.5-GHz optimized results ($s=30\ \mu\text{m}$, SRF $\approx 8\ \text{GHz}$, $Q > 40$, ~1.6× best constant-$w$), and Section IV test IC layout (34 ∓ 1 nH coils: 16/36/51 µm + 1.5-GHz optimized + deembedding structures).
- Page 7: fig_caps=[13,14] table_caps=[] raster_imgs=2; Pass 2 — added Figs. 13–14, captured measured/simulated 34-nH results ($Q \approx 17$ at 1.5 GHz, best from 600 MHz to 2 GHz, applicability 1–10 GHz for nH–tens of nH), Section V conclusions, Acknowledgment (Dr. N. Vidal), and References [1]–[4].
- Page 8: fig_caps=[] table_caps=[] raster_imgs=0; Pass 2 — captured References [5]–[9] and verified author biographies; confirmed 9 total references and 0 missing figures/tables.

### Pass 3 accuracy audit:

- Verified: Checked every author name, middle initial, IEEE grade, affiliation, and grant/PII number against `page01_render.png` and `page08_render.png`; verified all 12 numbered equations (Eqs. 1–12) visually against `page04_render.png`, `page05_render.png`, and `page06_render.png`; verified all experimental setups, units ($\mu\text{m}$, $\text{m}\Omega$, $\Omega\cdot\text{cm}$, $\text{nH}$, $\text{GHz}$), and benchmark figures ($Q = 3.5 \to 20$, $Q > 40$, $Q = 17$, $34 \mp 1\ \text{nH}$).
- Verified: Checked `tables_manifest.json` (`[]`, 0 tables; `verify_table_extraction.py` N/A for 0 tables) and confirmed no table headings were omitted.
- Corrected: Fixed truncated captions from `audit_manifest.json` (which dropped symbol glyphs `■`, `▲`, `●`, `▼`, `♦`, `μ`, and trailing clauses in Figs. 3, 4, 6, 7, 8, 9, 11, 13, 14) by reading verbatim captions directly from `page02_render.png`–`page07_render.png` and re-clipping Figs. 6, 7, 8 to include the full 4th caption line. Also fixed Ref [1] formatting from book title to quoted format if needed by `resolve_dois.py` and annotated all 9 references via `resolve_dois.py --write-md`.

### Pass 3: Figure selection

All 14 figures visually inspected against `audit_pages/page02_render.png`–`page07_render.png` and `figures/candidates/`:

- Fig. 1: `c_column_raster` — full micrograph + full 4-line caption, clean margins, no bleed.
- Fig. 2: `c_column_raster` — full cross-section + legend + 2-line caption, clean margins.
- Fig. 3: `c_column_raster` — full $L_{\text{eq}}$ plot + full 3-line caption, clean margins.
- Fig. 4: `c_column_raster` — full $Q$ plot + full 2-line caption, clean margins.
- Fig. 5: `c_column_raster` — full mesh schematic including (a)/(b) labels + 2-line caption.
- Fig. 6: `z_manual` — manual clip (`--white-pad 12`) restoring the full 4th caption line cut off by `c_column_raster`.
- Fig. 7: `z_manual` — manual clip (`--white-pad 12`) restoring the full 4th caption line cut off by `c_column_raster`.
- Fig. 8: `z_manual` — manual clip (`--white-pad 12`) restoring the full 4th caption line cut off by `c_column_raster`.
- Fig. 9: `c_column_raster` — full 20-nH width-sweep plot + full 3-line caption with all 5 marker glyphs.
- Fig. 10: `c_column_raster` — full optimized 8-turn layout + `500 um` scale bar + 2-line caption.
- Fig. 11: `c_column_raster` — full 20-nH simulated $Q$ plot + full 4-line caption.
- Fig. 12: `c_column_raster` — full test IC micrograph + full 4-line caption.
- Fig. 13: `c_column_raster` — full measured 34-nH $Q$ plot + full 4-line caption.
- Fig. 14: `c_column_raster` — full simulated 34-nH $Q$ plot + full 4-line caption.
