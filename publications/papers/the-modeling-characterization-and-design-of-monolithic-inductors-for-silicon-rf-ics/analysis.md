# The Modeling, Characterization, and Design of Monolithic Inductors for Silicon RF IC's

## Bibliographic information

| Field | Value |
|-------|-------|
| Authors | John R. Long, Miles A. Copeland |
| Affiliations | John R. Long: Department of Electrical and Computer Engineering, University of Toronto, Toronto, ON, M5S 3G4 Canada; Miles A. Copeland: Department of Electronics, Carleton University, Ottawa, ON, Canada |
| Venue | IEEE Journal of Solid-State Circuits |
| Venue type | journal |
| Year | 1997 |
| Volume / issue / pages | Vol. 32, No. 3, pp. 357–369 (March 1997) |
| Paper DOI | [10.1109/4.557634](https://doi.org/10.1109/4.557634) |
| arXiv | Not applicable |
| URL | https://doi.org/10.1109/4.557634 |
| Keywords | Computer-aided design, HF analog integrated circuits, MMIC's, modeling, monolithic inductors, RFIC's, silicon integrated circuit technology |
| Open access | No (Publisher Item Identifier S 0018-9200(97)01294-8; IEEE copyright 1997) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- **Problem:** Standard silicon VLSI/BiCMOS processes suffer from thin interconnect metal and lossy semiconducting substrates, limiting monolithic spiral inductor $Q$-factors ($Q < 10$), while 3-D electromagnetic (EM) field solvers are too slow and memory-intensive for iterative RFIC layout optimization and measurement-fitted models cannot scale.
- **Method:** The authors present GEMCAP2, a physics-based, geometry- and technology-scalable segmented lumped-element model that partitions rectangular spirals into four sides of coupled microstrip lines with frequency-dependent skin-effect resistance, magnetic/electric coupling, and $\text{SiO}_2$/Si substrate parasitics, plus a systematic reduction to a compact single-$\pi$ equivalent circuit for SPICE/hand analysis.
- **Validation & Speed:** GEMCAP2 agrees closely with 3-D full-wave EM simulation (Sonnet) up to the $\sim 10\ \text{GHz}$ self-resonant frequency (SRF) for a 5-nH test spiral and matches on-wafer $S$-parameter measurements across width, spacing, metal thickness, oxide thickness, and substrate resistivity sweeps, while running in $<2\ \text{min}$ versus $50\ \text{min}$ for 3-D EM (11 frequency points on a SUN SPARC-2).
- **Design Impact:** Thin VLSI metallization ($1\ \mu\text{m}$ Al) is the primary $Q$ bottleneck at low GHz (increasing Al from $1\ \mu\text{m}$ to $3\ \mu\text{m}$ doubles 1.8-nH $Q$ at 3 GHz from 5 to 10), and computer-aided geometry optimization achieves a 50% $Q$ improvement over unoptimized designs, distilled into six practical silicon spiral layout/process design rules.

## Problem statement

Realizing resonant-tuned ($LC$) RF integrated circuits in mainstream silicon VLSI/BiCMOS technologies requires on-chip passive inductors that achieve sufficient inductance ($1$–$20\ \text{nH}$) and quality factor ($Q$) in the $1$–$3\ \text{GHz}$ band despite thin interconnect metals and lossy semiconducting silicon substrates ($1$–$100\ \Omega\text{-cm}$). Existing modeling workflows either fit fixed lumped-element equivalent circuits to measured devices—which cannot scale when turn count, linewidth, spacing, or process parameters change—or rely on 3-D full-wave EM simulators that demand high user expertise, large RAM, and long runtimes, particularly for high $W/S$ (linewidth-to-spacing) layouts needed for high-$Q$ spirals.

## Motivation

Passive on-chip inductors outperform active inductor equivalents (such as gyrators) in noise figure, dc power consumption, bandwidth, and linearity, enabling low-voltage operation and interstage impedance matching in silicon RFICs. To replace costly empirical inductor test-structure libraries and enable automated CAD synthesis and optimization (e.g., 3-D $Q$-factor design surfaces over geometry), designers need a fast, physics-based, scalable equivalent circuit model that captures conductive substrate losses, skin effect, inter-turn coupling, and temperature/process tolerances directly from layout and process parameters.

## Prior art

- **Si–$\text{SiO}_2$ microstrip modes:** Hyltin [1] noted poor transmission-line behavior on semiconducting substrates; Hasegawa et al. [6] classified skin-effect, slow-wave, and quasi-TEM modes in $\text{SiO}_2$/Si microstrips and proposed shunt $C$–$R$ substrate equivalent circuits adopted here.
- **Spiral geometry & segmented modeling:** Chaki et al. [7], Bahl and Bhartia [8], and Pucel [9] examined circular, octagonal, and rectangular spirals (noting up to 10% higher $Q$ for circular designs at the cost of area, photomask complexity, and modeling difficulty). Greenhouse [22] originated segmented rectangular inductance calculation, Krafesik and Dawson [23] refined distributed modeling, and Rabjohn [3] extended it to arbitrary orthogonal microstrips in GEMCAP2 [3]–[5].
- **Silicon RFIC demonstrations & process enhancements:** Nguyen and Meyer [10]–[12] demonstrated $0.8\ \mu\text{m}$ BiCMOS spirals ($Q < 5$) and early $LC$ amplifiers/VCOs; Negus et al. [13], Stetzler et al. [14], and Marshall et al. [15] integrated inductors into commercial GSM/cellular RFICs. Process-level $Q$ improvements used thicker metal and high-resistivity substrates (Ashby et al. [16]), stacked multilevel metal (Burghartz et al. [17]), thicker intermetal oxide (Larson et al. [18]), and substrate etching beneath suspended spirals (Chang et al. [19]).
- **EM and measurement-fitted modeling:** Gray and Meyer [2] highlighted the lack of optimization capability in silicon inductor design; Lovelace et al. [20] and Sonnet [21] used 3-D EM extraction, while [16], [17] fitted compact $\pi$-models to measurements. Closed-form analytical ingredients draw on Maxwell [25], Grover [26], Kammler [27], Pettenpaul et al. [28], Douville and James [29], and Frlan [30].

## Category of work

Primary: `circuit-theory`  
Secondary: `measurement-characterization`  
Note: Physics-based scalable lumped-element modeling (GEMCAP2), compact single-$\pi$ reduction, analytical $Q$-factor formulation, on-wafer RF characterization, and silicon spiral layout/process design guidelines.

## Method / approach

### 1. Transmission-line bounds on monolithic inductors
For an electrically short ($l < \lambda/10$) shorted transmission line of length $l$, characteristic impedance $Z_0$, and propagation constant $\gamma$, the input impedance is:

$$Z_{\text{in}} = Z_0 \cdot \gamma l = (r + j\omega L) l \tag{1}$$

where $r$ and $L$ are resistance and inductance per unit length. On a typical $350\ \mu\text{m}$ silicon substrate with $5$–$50\ \mu\text{m}$ linewidths, $Z_0 \approx 100$–$200\ \Omega$, bounding maximum realizable inductive reactance by:

$$\text{Inductive reactance} < 2\pi Z_{0,\max} \cdot \frac{l}{\lambda} = 40\pi\ \Omega \tag{2}$$

which corresponds to $\approx 20\ \text{nH}$ at $1\ \text{GHz}$ ($Z_{0,\max} = 200\ \Omega$, $l < \lambda/10$), with practical $1$–$3\ \text{GHz}$ values spanning roughly $1$–$20\ \text{nH}$ and $Q < 10$ in standard processes.

### 2. Scalable segmented lumped-element model (GEMCAP2)
A rectangular spiral is partitioned into four coupled-line groups (one per side; orthogonal coupling neglected, parallel coupling preserved). For an $N$-turn/side group ($N=8$ yields $4N = 32$ sections), each segment is modeled as a lumped $\pi$-section (Fig. 2) parameterized from layout ($N_t$, $W$, $S$, $L_e$) and technology (Table I):
- **Self and mutual inductance ($L_i, M_{ij}$):** Closed-form Grover filament formulas [26] with finite conductor thickness via Maxwell's geometric mean distance (GMD) [25]; mutual magnetic coupling represented by dependent current sources $I_j M_{ij}/L_i$.
- **Skin-effect series resistance ($r_{sk}(f)$):** Frequency-dependent closed-form approximation from Pettenpaul et al. [28].
- **Self and mutual capacitances ($C_{ox}, C_m$):** Computed via a 2-D numerical coupled-microstrip solver (Kammler [27]); dielectric dissipation in $C_m$ is neglected for closely spaced lines.
- **Substrate loss network ($C_{\text{Si}}, r_{\text{Si}}$):** Derived directly from quasistatic substrate capacitance $C_{\text{Si}}$ following Hasegawa [6].
- **Higher-order & thermal terms:** Corner bend parasitics ($L_{\text{bend}}, C_{\text{bend}}$ [29]), underpass interwinding capacitance, and temperature coefficients ($+0.44\%/^\circ\text{C}$ for Al–Cu metal [32], $+0.7\%/^\circ\text{C}$ for silicon substrate resistivity [33]).

### 3. Compact single-$\pi$ model and $Q$-factor extraction
Following Frlan [30], the scalable network is collapsed into an asymmetric single-$\pi$ model (Fig. 3: $L$, $r_s$, bridging $C_o$, and asymmetric shunt arms $C_{ox1}, C_{\text{Si1}}, r_{\text{Si1}}$ and $C_{ox2}, C_{\text{Si2}}, r_{\text{Si2}}$ representing outer vs inner windings) by summing series $L, r_s$ and shunt capacitances as initial guesses, then refining in HSPICE or Touchstone up to the first SRF.

Inductor quality factor is defined via equivalent series inductance $L_S$ and total dissipation resistance $r_T$ as $Q = (\omega L_S)/r_T$ [31] (avoiding the $\text{Im}[Z]/\text{Re}[Z]$ error above $\sim 500\ \text{MHz}$ caused by shunt capacitance). Grounding Port 2 of the compact model and neglecting $C_o$ and $C_{\text{Si}}$ yields the analytical one-port $Q$ estimate:

$$Q\text{-factor} \approx \frac{\omega L}{r_s + \dfrac{\left(\dfrac{\omega}{\omega_{ox}}\right)^4 \cdot r_{\text{Si1}}}{1 + (\omega C_{ox1} r_{\text{Si1}})^2}} \tag{3}$$

where $\omega_{ox} = 1/\sqrt{L C_{ox1}}$ is the oxide resonant frequency and $f_{\text{sub}} = 1/(2\pi C_{ox1} r_{\text{Si1}})$ is the substrate corner frequency. Equation (3) holds for substrates with resistivity $\rho \gtrsim 1\ \Omega\text{-cm}$ (breakdown below $\sim 1\ \Omega\text{-cm}$).

### 4. Six silicon spiral design rules (Section VIII)
1. Keep at least $5W$ clearance from the outer turn to surrounding metal features.
2. Use the technology minimum line spacing $S$ to maximize magnetic coupling and minimize area (interwinding capacitance has negligible impact for metal thickness $< 3\ \mu\text{m}$).
3. Target strip width $W \approx 10$–$15\ \mu\text{m}$ for the Table I technology (wider lines lower peak-$Q$ frequency and sharpen $Q$ roll-off).
4. Leave an open center gap $> 5W$ so magnetic flux passes through the core without excessive negative mutual coupling between opposite sides.
5. Maximize oxide thickness between top metal and silicon substrate.
6. Increase metal thickness/conductivity where possible (or parallel-stack multilevel metals, trading ~20% $Q$ improvement [17] against reduced effective oxide thickness).

## Experimental setup

- **Fabrication technology:** Submicron silicon BiCMOS process [24] (Table I: $\rho = 10\ \Omega\text{-cm}$, $b_2 = 380\ \mu\text{m}$, $\varepsilon_{\text{Si}} = 11.7$, $b_1 = 5\ \mu\text{m}$, $\varepsilon_{\text{ox}} = 3.9$, metal resistivity $0.03\ \Omega\text{-}\mu\text{m}$; nominal top-level Al thickness $1\ \mu\text{m}$). Process split wafers varied Al thickness ($1$–$3\ \mu\text{m}$), oxide thickness ($1$, $3$, $5\ \mu\text{m}$), and substrate resistivity ($10$ vs $0.01\ \Omega\text{-cm}$).
- **Test structures (Fig. 5):**
  - *1.8-nH ($1800\ \text{pH}$) spiral (Fig. 5(a)):* $N_t = 3.5$, $W = 15\ \mu\text{m}$, $S = 1.5\ \mu\text{m}$, used for metal thickness and oxide thickness sweeps.
  - *5-nH spiral (Fig. 5(b)):* $N_t = 4.5$ nominal (varied $3.5$–$7.5$ in Table II), $W = 5$–$15\ \mu\text{m}$, $S = 1.5$–$7.5\ \mu\text{m}$, used for layout geometry and substrate resistivity sweeps; $N_t = 4.5, W = 10\ \mu\text{m}, S = 5\ \mu\text{m}$ used for 3-D EM vs GEMCAP2 validation.
- **Simulation tools & compute:** GEMCAP2 [3], [4] (SUN SPARC-2 workstation, 64 MB RAM); Sonnet EM v2.3 3-D full-wave planar solver [21] on the same workstation; HSPICE / Touchstone optimizers for compact $\pi$-model fitting.
- **Measurement methodology:** On-wafer two-port $S$-parameter measurements via coaxial RF probes; fitted to the compact $\pi$-model (Section IV-C), then evaluated as a one-port with Port 2 grounded.

## Results summary

- **3-D EM benchmark & runtime (Fig. 4):** GEMCAP2 and Sonnet 3-D EM both predict $L \approx 5\ \text{nH}$, $R_{\text{dc}} \approx 8.5\ \Omega$, and $\text{SRF} \approx 10\ \text{GHz}$ for the $4.5$-turn ($W=10\ \mu\text{m}, S=5\ \mu\text{m}$) spiral, with a small systematic offset in $\text{Im}[Z_1]/(2\pi f)$ because 3-D EM neglected finite strip thickness. GEMCAP2 extracts the model in $< 2\ \text{min}$ (runtime independent of $W/S$), whereas Sonnet requires $\sim 5\ \text{min}$ per frequency point ($50\ \text{min}$ for 11 points across $0.5$–$10\ \text{GHz}$).
- **Width, spacing, and turns at $L = 5\ \text{nH}$ ($1\ \mu\text{m}$ Al):**
  - *Width (Fig. 6):* Widening $W$ from $5\ \mu\text{m}$ to $15\ \mu\text{m}$ shifts peak $Q$ downward in frequency (from $\sim 3.5\ \text{GHz}$ at $Q \approx 5.3$ to $\sim 2.0\ \text{GHz}$ at $Q \approx 5.7$) due to larger substrate capacitance and stronger skin effect, matching GEMCAP2 closely.
  - *Spacing (Fig. 7):* Reducing $S$ from $7.5\ \mu\text{m}$ to $1.5\ \mu\text{m}$ raises peak $Q$ from $\sim 4.9$ to $\sim 5.7$ around $2.5\ \text{GHz}$ without noticeable interwinding-capacitance penalty.
  - *Turns & inner gap (Table II):* Fixing $L = 5\ \text{nH}$ ($W=10\ \mu\text{m}, S=1.5\ \mu\text{m}$), increasing $N_t$ from $3.5$ to $7.5$ shrinks $L_e$ ($255 \to 190\ \mu\text{m}$) and center gap ($177 \to 20\ \mu\text{m}$), increasing negative mutual coupling so total wire length rises ($2.98$–$3.12\ \text{mm}$ after a minimum at $N_t = 4.5$) and peak $Q$ drops from $5.8$ to $5.0$.
- **Metallization & oxide thickness at $L = 1.8\ \text{nH}$ (Figs. 8–9):** Increasing Al thickness from $1\ \mu\text{m}$ to $3\ \mu\text{m}$ doubles $Q$ at $3\ \text{GHz}$ from $5$ to $10$ (still below $3\times$ because thicker metal lowers $L$ and increases skin-effect roll-off). Comparing against an ideal lossless substrate shows substrate loss dominates above $\sim 1.5\ \text{GHz}$. Increasing oxide thickness from $1\ \mu\text{m}$ to $3\ \mu\text{m}$ and $5\ \mu\text{m}$ (at $3\ \mu\text{m}$ Al) increases SRF and broadens the high-$Q$ region (peak $Q$ rises from $\sim 7.8$ to $\sim 10.1$).
- **Substrate resistivity (Fig. 10):** Dropping $\rho$ from $10\ \Omega\text{-cm}$ to $0.01\ \Omega\text{-cm}$ on the $5\ \text{nH}$ spiral halves peak $Q$ ($2\times$ reduction) and causes early reactance peaking at $4\ \text{GHz}$ before self-resonance, while low-frequency $L = 5\ \text{nH}$ remains unaffected—confirming magnetically induced substrate eddy currents are small compared to capacitive-coupled Ohmic loss.
- **Process/temperature tolerances & 3-D optimization (Fig. 11):** Lithographic tolerance of $\pm 0.2\ \mu\text{m}$ shifts $L/M$ by $<3\%$; $\pm 1\ \mu\text{m}$ oxide and $\pm 50\%$ $\rho$ shifts alter SRF by $<5\%$. Al–Cu TCR ($+0.44\%/^\circ\text{C}$) degrades $Q$ at all frequencies, while Si TCR ($+0.7\%/^\circ\text{C}$) degrades $Q$ for $f \ll f_{\text{sub}}$ and improves $Q$ for $f \gg f_{\text{sub}}$ (minimizing temperature sensitivity near peak $Q$). Computer optimization on a 3-D $Q$-surface at $1.9\ \text{GHz}$ (Fig. 11) achieves a 50% $Q$ improvement over unoptimized designs.

## Contributions

- Presented GEMCAP2, a scalable, physics-based segmented lumped-element model for arbitrary rectangular spiral inductors in silicon VLSI/BiCMOS technologies, including conductive substrate losses, skin effect, mutual coupling, corner parasitics, and temperature coefficients.
- Demonstrated a systematic reduction from the scalable distributed model to a compact asymmetric single-$\pi$ equivalent circuit (Fig. 3) and derived an analytical one-port $Q$-factor expression (Eq. 3) explaining oxide-thickness and substrate-resistivity frequency regimes.
- Validated GEMCAP2 against both 3-D full-wave EM simulations (Sonnet) and extensive on-wafer RF measurements across independent sweeps of linewidth, spacing, turn count, metallization thickness, oxide thickness, and substrate resistivity.
- Quantified process/lithographic/temperature tolerances and distilled six concrete layout and technology design rules plus 3-D $Q$-surface visualization for silicon RFIC inductor optimization.

## Innovations

- **Scalable segmented Si–$\text{SiO}_2$ substrate extension:** Extended Rabjohn/Greenhouse orthogonal microstrip segmentation with Hasegawa's $\text{SiO}_2$/Si loss network and Pettenpaul's frequency-dependent skin resistance so parameter extraction requires $<2\ \text{min}$ independent of $W/S$, breaking the 3-D EM meshing bottleneck for high-$W/S$ spirals.
- *Analysis:* **Asymmetric compact $\pi$-circuit + closed-form $Q$ insight:** Unlike symmetric measurement-fitted $\pi$-models in [16], [17], explicitly tying asymmetric shunt arms ($C_{ox1} \neq C_{ox2}, r_{\text{Si1}} \neq r_{\text{Si2}}$) to outer vs inner spiral windings and deriving Eq. (3) reveals the crossover frequency $f_{\text{sub}} = 1/(2\pi C_{ox1} r_{\text{Si1}})$ where higher substrate resistivity and temperature switch from hurting to helping $Q$.
- *Analysis:* **Decoupling magnetic vs electric substrate loss mechanisms:** By showing that $0.01\ \Omega\text{-cm}$ vs $10\ \Omega\text{-cm}$ substrates leave low-frequency $L = 5\ \text{nH}$ unchanged while doubling high-frequency dissipation and halving SRF (Fig. 10), the paper experimentally isolates capacitive substrate current return as dominant over magnetically induced eddy currents for these $10\ \Omega\text{-cm}$ / $0.01\ \Omega\text{-cm}$ BiCMOS spirals.

## Limitations and future work

- **Compact model validity limits:** The single-$\pi$ compact model fits GEMCAP2 only up to the first SRF and its parameters are nonphysical, meaning it cannot be directly scaled for minor layout edits without re-running GEMCAP2/optimization.
- **High-conductivity substrate breakdown:** Equation (3) and the Fig. 3 compact equivalent circuit become invalid for highly conductive substrates ($\rho < 1\ \Omega\text{-cm}$); furthermore, Eq. (3) neglects bridging capacitance $C_o$ and substrate capacitance $C_{\text{Si}}$.
- **Geometry and coupling simplifications:** Orthogonal line coupling is neglected in GEMCAP2; only rectangular (square) spirals are modeled (circular/octagonal spirals offer up to $\sim 10\%$ higher $Q$ [7], [8] at higher mask/modeling complexity).
- **Technology ceiling:** Standard $1\ \mu\text{m}$ VLSI aluminum restricts $Q$ to $\approx 5$; reaching $Q \approx 10$ at $3\ \text{GHz}$ requires $\sim 3\ \mu\text{m}$ low-resistivity metal and thick ($\sim 5\ \mu\text{m}$) oxide on $\sim 10\ \Omega\text{-cm}$ silicon.

## Research opportunity

<!-- Agent synthesis: gaps from prior art, gaps from this paper, concrete follow-on ideas for our lab -->

- **Gap from prior art:** Prior studies either reported isolated EM simulations [20] or fitted non-scalable $\pi$-models to measured silicon test structures [16], [17], leaving designers without a fast, geometry-scalable CAD tool or systematic layout rules for high-$W/S$ spirals.
- **Gap from this paper:** GEMCAP2 omits orthogonal coupling, restricts topologies to single-ended square spirals without patterned ground shields (PGS) or differential/symmetric center-tapped layouts, and relies on an asymmetric single-$\pi$ model that breaks down above the first SRF and below $\rho \approx 1\ \Omega\text{-cm}$ (where substrate eddy currents become non-negligible in heavily doped CMOS epi substrates).
- *Analysis:* **Extend segmented GMD/PEEC modeling to octagonal spirals and symmetric differential inductors:** Adding $45^\circ$ segment mutual inductance/capacitance formulations to a GEMCAP2-style segmented solver would capture the $\sim 10\%$ $Q$ advantage of octagonal spirals noted in Section II while retaining $<2\ \text{min}$ scalability for differential VCO tanks.
- *Analysis:* **Eddy-current-aware substrate impedance for $\rho < 1\ \Omega\text{-cm}$ CMOS processes:** Because Eq. (3) and Fig. 3 fail below $1\ \Omega\text{-cm}$ (Section IV-C) while Fig. 10 shows severe $Q$ collapse at $0.01\ \Omega\text{-cm}$, augmenting the segmented model with magnetically coupled substrate loop impedances (and evaluating patterned polysilicon/M1 ground shields) would generalize the framework to modern heavily doped CMOS epi wafers.
- *Analysis:* **Automated multi-objective Pareto synthesis over $(W, S, N_t, L_e)$:** Combining the Table II inner-gap insight with Fig. 11 $Q$-surfaces into an automated optimizer targeting joint $(L, Q(f_0), \text{SRF}, \text{Area})$ constraints—and extending to coupled-inductor transformers as noted in Section IX—would turn the six manual design rules into a deterministic PDK generator.
- *Analysis:* **Multi-layer thick-Cu/Al stacking vs oxide-height trade-off modeling:** Section VIII Rule 6 notes the unquantified trade-off between lower $r_s$ and higher $C_{ox}$ when paralleling metal layers; systematically calibrating GEMCAP2/2-$\pi$ models across stacked IC/PCB metal thicknesses (including via-array resistance) would formalize optimal stack selection.

## Pros and cons

<!-- Agent assessment — not author claims. Distinct from Contributions and Limitations. -->

### Pros

- **Thorough multi-angle verification:** Combines closed-form transmission-line physics, a segmented distributed solver (GEMCAP2), 3-D full-wave EM benchmarking (Sonnet), and fabricated BiCMOS wafer measurements across six independent physical parameters.
- **Clear physical intuition & actionable rules:** Separates metallic skin-effect loss from conductive substrate loss via Eq. (3) and Figs. 8–10, yielding quantitative design guidelines (e.g., $W \approx 10$–$15\ \mu\text{m}$, minimum $S$, inner gap $>5W$, $5W$ keep-out) immediately usable by RFIC layout engineers.
- **Orders-of-magnitude CAD speedup:** Demonstrates $<2\ \text{min}$ vs $50\ \text{min}$ runtime with $W/S$-independent complexity, directly enabling 3-D design surfaces like Fig. 11.

### Cons

- *Analysis:* **No public code or closed-form equations for GEMCAP2 internals:** While referencing [3], [25]–[28], the paper does not print the exact closed-form expressions for $r_{sk}(f)$, $C_{\text{Si}}$/$r_{\text{Si}}$ mapping from [6], or the 2-D capacitance matrix formulation, hindering direct independent re-implementation without consulting the external theses/papers.
- *Analysis:* **One-port grounded evaluation only in plots:** Although measurements were collected as 2-port $S$-parameters and fitted to a 2-port $\pi$-model, all $Q$ comparisons ground Port 2; differential (balanced) excitation—where substrate parasitics behave differently—is not evaluated.
- *Analysis:* **Narrow process node & single-layer spiral focus:** All experimental data come from one $0.8\ \mu\text{m}$-class BiCMOS process ($10\ \Omega\text{-cm}$ substrate) with single-layer square spirals; multi-layer metal stacking (Rule 6) and $\rho < 1\ \Omega\text{-cm}$ CMOS epi substrates are only discussed qualitatively or via [17].

## Benchmarks and tables

### Table I: MICROSTRIP LINE PARAMETERS [24]

Source page 3.  
Asset: [Image](./tables/table_i.png) (image-only table in PDF; transcribed manually from PNG clip).

| Parameter | Value |
|-----------|-------|
| Substrate resistivity, $\rho$ | 10 Ohm-cm |
| Substrate thickness, $b_2$ | $380\ \mu\text{m}$ |
| Silicon dielectric constant | 11.7 |
| Oxide thickness, $b_1$ | $5\ \mu\text{m}$ |
| Oxide dielectric constant | 3.9 |
| Metal resistivity | $0.03\ \text{Ohm-}\mu\text{m}$ |

### Table II: NUMBER OF TURNS VERSUS THE PEAK INDUCTOR Q-FACTOR FOR A CONSTANT INDUCTANCE OF 5 nH ($W = 10\ \mu\text{m}$, $S = 1.5\ \mu\text{m}$)

Source page 8.  
Asset: [Image](./tables/table_ii.png) (image-only table in PDF; transcribed manually from PNG clip).

| Number of Turns | Peak Q-factor | Outer Length, $L_e$ | Gap Between Opposite Sides | Total Length of Spiral |
|-----------------|---------------|---------------------|----------------------------|------------------------|
| 3.5 | 5.8 | $255\ \mu\text{m}$ | $177\ \mu\text{m}$ | 3.02 mm |
| 4.5 | 5.7 | $216\ \mu\text{m}$ | $115\ \mu\text{m}$ | 2.98 mm |
| 5.5 | 5.6 | $199\ \mu\text{m}$ | $75\ \mu\text{m}$ | 3.00 mm |
| 6.5 | 5.3 | $191\ \mu\text{m}$ | $45\ \mu\text{m}$ | 3.06 mm |
| 7.5 | 5.0 | $190\ \mu\text{m}$ | $20\ \mu\text{m}$ | 3.12 mm |

## Figures

### Figure 1: Simplified microstrip spiral inductor layout (three turns).

![Figure 1](./figures/figure_01.png)

*Page 3. Interpretation: Geometric partitioning of a three-turn rectangular spiral (width $W$, spacing $S$, outer length $L_e$, Port 1 outer / Port 2 inner underpass) into four coupled-line model groups, one per side.*

### Figure 2: Lumped-element circuit model for one turn of a spiral inductor.

![Figure 2](./figures/figure_02.png)

*Page 4. Interpretation: Distributed lumped-element schematic of one spiral turn showing four series $r_{sk}(f)$–$L_i$ branches with mutual-inductance dependent current sources, inter-turn capacitances $C_{m1}, C_{m2}$, corner capacitances $C_{\text{bend}}$, and shunt $\text{SiO}_2$/Si substrate $C_{ox}$–($r_{si} \parallel C_{si}$) networks.*

### Figure 3: Compact lumped-element circuit model for a spiral inductor ($N_t = 4.5$, $W = 10\ \mu\text{m}$, $S = 5\ \mu\text{m}$).

![Figure 3](./figures/figure_03.png)

*Page 4. Interpretation: Asymmetric single-$\pi$ equivalent circuit fitted from GEMCAP2 for a 4.5-turn 5-nH spiral ($L = 5.4\ \text{nH}$, $r_s = 7.75\ \Omega$, $C_o = 22\ \text{fF}$, Port 1 $C_{ox1}=143\ \text{fF}, r_{si1}=483\ \Omega, C_{si1}=42\ \text{fF}$, Port 2 $C_{ox2}=154\ \text{fF}, r_{si2}=667\ \Omega, C_{si2}=38\ \text{fF}$).*

### Figure 4: Simulated one-port impedances for a 5 nH inductor ($N_t = 4.5$, $W = 10\ \mu\text{m}$, $S = 5\ \mu\text{m}$).

![Figure 4](./figures/figure_04.png)

*Page 6. Interpretation: Comparison of GEMCAP2 vs Sonnet 3-D EM one-port $\text{Re}[Z_1]$ and $\text{Im}[Z_1]/(2\pi f)$ up to $10\ \text{GHz}$, showing close agreement on DC resistance ($\sim 8.5\ \Omega$), inductance ($\sim 5\ \text{nH}$), and SRF ($\sim 10\ \text{GHz}$).*

### Figure 5: Inductor layouts used for characterization experiments.

![Figure 5](./figures/figure_05.png)

*Page 6. Interpretation: Micrographs/layout views of the two characterized test spirals: (a) 3.5-turn $1.8\ \text{nH}$ spiral for metal/oxide thickness sweeps and (b) 4.5-turn $5\ \text{nH}$ spiral for geometry and substrate resistivity sweeps.*

### Figure 6: Q-factor as a function of metal width ($L = 5\ \text{nH}$).

![Figure 6](./figures/figure_06.png)

*Page 7. Interpretation: Measured vs GEMCAP2-simulated $Q$ for $5\ \mu\text{m}$ and $15\ \mu\text{m}$ trace widths ($1\ \mu\text{m}$ Al, $N_t = 4.5$), showing wider lines shift peak $Q$ lower in frequency ($\sim 2\ \text{GHz}$ vs $\sim 3.5\ \text{GHz}$) due to higher substrate capacitance and skin effect.*

### Figure 7: Q-factor as a function of metal spacing ($L = 5\ \text{nH}$).

![Figure 7](./figures/figure_07.png)

*Page 8. Interpretation: Measured vs simulated $Q$ for $1.5\ \mu\text{m}$ vs $7.5\ \mu\text{m}$ line spacing, demonstrating higher $Q$ ($\sim 5.7$ vs $\sim 4.9$) at minimum spacing due to tighter magnetic coupling and negligible interwinding capacitance penalty.*

### Figure 8: Q-factor for different metal thickness ($L = 1.8\ \text{nH}$).

![Figure 8](./figures/figure_08.png)

*Page 9. Interpretation: Measured $Q$ for $1\ \mu\text{m}$ and $3\ \mu\text{m}$ Al ($N_t = 3.5, W = 15\ \mu\text{m}, S = 1.5\ \mu\text{m}$) versus GEMCAP2 and an ideal lossless-substrate benchmark, showing $Q$ at $3\ \text{GHz}$ doubles from $5$ to $10$ while substrate loss dominates above $\sim 1.5\ \text{GHz}$.*

### Figure 9: Q-factor as a function of oxide thickness ($L = 1.8\ \text{nH}$).

![Figure 9](./figures/figure_09.png)

*Page 10. Interpretation: Measured $Q$ for $1\ \mu\text{m}$, $3\ \mu\text{m}$, and $5\ \mu\text{m}$ oxide thickness ($3\ \mu\text{m}$ Al) compared to an ideal substrate, showing thicker oxide reduces $C_{ox}$, increases SRF, and broadens the high-$Q$ bandwidth.*

### Figure 10: Measured one-port impedance versus substrate resistivity ($L = 5\ \text{nH}$).

![Figure 10](./figures/figure_10.png)

*Page 10. Interpretation: Measured $\text{Re}[Z_1]$ and $\text{Im}[Z_1]/(2\pi f)$ on $10\ \Omega\text{-cm}$ vs $0.01\ \Omega\text{-cm}$ substrates, showing low-resistivity silicon drastically increases high-frequency dissipation and halves SRF/peak $Q$ while leaving low-frequency $5\ \text{nH}$ inductance unchanged.*

### Figure 11: Q-factor surface at 1.9 GHz.

![Figure 11](./figures/figure_11.png)

*Page 12. Interpretation: Simulated 3-D $Q$-factor surface over conductor width ($5$–$20\ \mu\text{m}$) and number of turns ($2$–$10$) at $1.9\ \text{GHz}$ ($S = 1.5\ \mu\text{m}$, Table I process), with asterisks marking constant $5\ \text{nH}$ geometries and identifying the $Q$-maximizing optimum.*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | GEMCAP2 tool cited in [3], [4]; source code not publicly released |
| Data | Not reported (proprietary Nortel BiCMOS test structures and $S$-parameter measurements) |
| Supplement | Not reported |

## References

1. T. M. Hyltin, "Microstrip transmission on semiconductor dielectrics," *IEEE Trans. Microwave Theory Tech.*, vol. MTT-13, pp. 777–781, Nov. 1965 DOI: [10.1109/tmtt.1965.1126104](https://doi.org/10.1109/tmtt.1965.1126104) `[resolved]`
2. P. R. Gray and R. G. Meyer, "Future directions in silicon IC's for RF personal communications," in *Proc. Custom Integrated Circuits Conf.*, Santa Clara, CA, 1995, pp. 83–89 DOI: [10.1109/cicc.1995.518142](https://doi.org/10.1109/cicc.1995.518142) `[resolved]`
3. G. G. Rabjohn, "Monolithic microwave transformers," M.Eng. thesis, Carleton University, Apr. 1991 DOI: not found `[unresolved]`
4. J. R. Long and M. A. Copeland, "Modeling of monolithic inductors and transformers for silicon RFIC design," in *Proc. IEEE MTT-S Int. Symp. Tech. Wireless Appl.*, Vancouver, Canada, Feb. 1995, pp. 129–134 DOI: [10.1109/mtttwa.1995.512338](https://doi.org/10.1109/mtttwa.1995.512338) `[resolved]`
5. J. R. Long and M. A. Copeland, "Modeling, characterization and design of monolithic inductors for silicon RFIC's," in *Proc. Custom Integrated Circuits Conf.*, San Diego, CA, 1996, pp. 185–188 DOI: [10.1109/cicc.1996.510539](https://doi.org/10.1109/cicc.1996.510539) `[resolved]`
6. H. Hasegawa, M. Furukawa, and H. Yanai, "Properties of microstriplines on Si–SiO2 system," *IEEE Trans. Microwave Theory Tech.*, vol. MTT-19, pp. 869–881, Nov. 1971 DOI: [10.1109/tmtt.1971.1127658](https://doi.org/10.1109/tmtt.1971.1127658) `[resolved]`
7. S. Chaki, S. Aono, N. Andoh, Y. Sasaki, N. Tanino, and O. Ishihara, "Experimental study on spiral inductors," in *Proc. IEEE Microwave Symp. Dig. MTT-S*, Orlando, FL, 1995, pp. 753–756 DOI: [10.1109/mwsym.1995.405998](https://doi.org/10.1109/mwsym.1995.405998) `[resolved]`
8. I. Bahl and P. Bhartia, *Microwave Solid State Circuit Design*. New York, NY: Wiley, 1988, ch. 2 DOI: not found `[unresolved]`
9. R. A. Pucel, "Design considerations for monolithic microwave circuits," *IEEE Trans. Microwave Theory Tech.*, vol. MTT-29, pp. 513–534, June 1981 DOI: [10.1109/tmtt.1981.1130387](https://doi.org/10.1109/tmtt.1981.1130387) `[resolved]`
10. N. M. Nguyen and R. G. Meyer, "Si IC-compatible inductors and LC passive filters," *IEEE J. Solid-State Circuits*, vol. 25, pp. 1028–1031, Aug. 1990 DOI: [10.1109/4.58301](https://doi.org/10.1109/4.58301) `[resolved]`
11. N. M. Nguyen and R. G. Meyer, "A silicon bipolar monolithic RF bandpass amplifier," *IEEE J. Solid-State Circuits*, vol. 27, pp. 123–127, Jan. 1992 DOI: [10.1109/4.109567](https://doi.org/10.1109/4.109567) `[resolved]`
12. N. M. Nguyen and R. G. Meyer, "A 1.8 GHz LC voltage-controlled oscillator," *IEEE J. Solid-State Circuits*, vol. 27, pp. 444–450, Mar. 1992 DOI: [10.1109/4.121569](https://doi.org/10.1109/4.121569) `[resolved]`
13. K. Negus, B. Koupal, J. Wholey, K. Carter, D. Millicker, C. Snapp, and N. Marion, "Highly integrated transmitter RFIC with monolithic narrowband tuning for digital cellular handsets," in *Proc. Int. Solid-State Circuits Conf.*, San Francisco, CA, 1994, pp. 38–39 DOI: [10.1109/isscc.1994.344737](https://doi.org/10.1109/isscc.1994.344737) `[resolved]`
14. T. D. Stetzler, I. G. Post, J. H. Havens, and M. Koyama, "A 2.7–4.5 V single chip GSM transceiver RF integrated circuit," *IEEE J. Solid-State Circuits*, vol. 30, pp. 1421–1429, Dec. 1995 DOI: [10.1109/4.482189](https://doi.org/10.1109/4.482189) `[resolved]`
15. C. Marshall et al., "A 2.7 V GSM transceiver IC with on-chip filtering," in *Proc. Int. Solid-State Circuits Conf.*, San Francisco, CA, 1995, pp. 148–149 DOI: not found `[unresolved]`
16. K. B. Ashby, I. A. Koullias, W. C. Finley, J. J. Bastek, and S. Moinian, "High Q inductors for wireless applications in a complementary silicon bipolar process," *IEEE J. Solid-State Circuits*, vol. 31, pp. 4–9, Jan. 1996 DOI: [10.1109/4.485838](https://doi.org/10.1109/4.485838) `[resolved]`
17. J. N. Burghartz, M. Souyer, and K. A. Jenkins, "Microwave inductors and capacitors in standard multilevel interconnect silicon technology," *IEEE Trans. Microwave Theory Tech.*, vol. 44, pp. 100–104, Jan. 1996 DOI: [10.1109/22.481391](https://doi.org/10.1109/22.481391) `[resolved]`
18. L. E. Larson, M. Case, S. Rosenbaum, D. Rensch, et al., "Si/SiGe HBT technology for low-cost monolithic microwave integrated circuits," in *Proc. Int. Solid-State Circuits Conf.*, San Francisco, CA, 1996, pp. 80–81 DOI: [10.1109/isscc.1996.488522](https://doi.org/10.1109/isscc.1996.488522) `[resolved]`
19. J. Y.-C. Chang, A. A. Abidi, and M. Gaitan, "Large suspended inductors on silicon and their use in a 2-um CMOS RF amplifier," *IEEE Electron Device Lett.*, vol. 14, pp. 246–248, May 1993 DOI: [10.1109/55.215182](https://doi.org/10.1109/55.215182) `[resolved]`
20. D. Lovelace, N. Camillieri, and G. Kannell, "Silicon MMIC inductor modeling for high volume, low cost applications," *Microwave J.*, pp. 60–71, Aug. 1994 DOI: not found `[unresolved]`
21. *EM-Sonnet Software User's Manual*, Version 2.3, Sonnet Software Inc., Apr. 10, 1992 DOI: not found `[unresolved]`
22. H. M. Greenhouse, "Design of planar rectangular microelectronic inductors," *IEEE Trans. Parts, Hybrids, Packaging*, vol. PHP-10, pp. 101–109, June 1974 DOI: [10.1109/tphp.1974.1134841](https://doi.org/10.1109/tphp.1974.1134841) `[resolved]`
23. D. Krafesik and D. Dawson, "A closed-form expression for representing the distributed nature of the spiral inductor," in *Proc. IEEE-MTT Monolithic Circuits Symp. Dig.*, 1986, pp. 87–91 DOI: [10.1109/mcs.1986.1114485](https://doi.org/10.1109/mcs.1986.1114485) `[resolved]`
24. R. Hadaway et al., "A sub-micron BiCMOS technology for telecommunications," *J. Microelectronic Eng.*, vol. 15, pp. 513–516, 1991 DOI: [10.1016/0167-9317(91)90273-g](https://doi.org/10.1016/0167-9317(91)90273-g) `[resolved]`
25. J. C. Maxwell, *A Treatise on Electricity and Magnetism*, Parts III and IV. New York, NY: Dover, 1st ed. 1873, 3rd ed. 1891, reprinted 1954 DOI: not found `[unresolved]`
26. F. W. Grover, *Inductance Calculations*. Princeton, NJ: Van Nostrand, 1946, reprinted by Dover Publications, New York, NY, 1954 DOI: not found `[unresolved]`
27. D. Kammler, "Calculation of characteristic admittances and coupling coefficients for strip transmission lines," *IEEE Trans. Microwave Theory Tech.*, vol. MTT-16, pp. 925–937, Nov. 1968 DOI: [10.1109/tmtt.1968.1126828](https://doi.org/10.1109/tmtt.1968.1126828) `[resolved]`
28. E. Pettenpaul, H. Kapusta, A. Weisgerber, H. Mampe, J. Luginsland, and I. Wolff, "CAD models of lumped elements on GaAs up to 18 GHz," *IEEE Trans. Microwave Theory Tech.*, vol. MTT-36, pp. 294–304, Feb. 1988 DOI: [10.1109/22.3518](https://doi.org/10.1109/22.3518) `[resolved]`
29. R. J. P. Douville and D. S. James, "Experimental study of symmetric microstrip bends and their compensation," *IEEE Trans. Microwave Theory Tech.*, vol. MTT-26, pp. 175–181, Mar. 1978 DOI: [10.1109/tmtt.1978.1129340](https://doi.org/10.1109/tmtt.1978.1129340) `[resolved]`
30. E. Frlan, "Miniature hybrid microwave integrated circuit passive component analysis using computer-aided design techniques," M.Eng. thesis, Carleton University, 1989 DOI: [10.22215/etd/1989-01619](https://doi.org/10.22215/etd/1989-01619) `[resolved]`
31. W. H. Hayt and J. E. Kemmerly, *Engineering Circuit Analysis*, 3rd ed. New York, NY: McGraw-Hill, 1978 DOI: not found `[unresolved]`
32. D. R. Lide, Ed., *CRC Handbook of Chemistry and Physics*. New York, NY: CRC, 1996, pp. 12-46–12-49 DOI: not found `[unresolved]`
33. N. D. Arora, J. R. Hauser, and D. J. Roulston, "Electron and hole mobilities in Si as a function of concentration and temperature," *IEEE Trans. Electron Devices*, vol. ED-29, pp. 292–295, 1982 DOI: [10.1109/t-ed.1982.20698](https://doi.org/10.1109/t-ed.1982.20698) `[resolved]`
## Extraction notes

- Pass 0: scaffold; extract figures/tables; `audit_manifest.json` generated (13 pages, 11 figures, 2 tables).
- Pass 0.5: `verify_caption_crops.py` initially failed on Fig. 5 (`c_column_raster` had Fig. 4 caption fragment at top edge); switched Fig. 5 to `e_near_caption_drawing` via `select_figure.py` and `verify_caption_crops.py` exited 0.
- Pass 1: initial draft (UTF-8) covering all 19 sections, equations (1)–(3), Tables I–II, Figures 1–11, and all 33 references.

### Pass 2 audit log:

- Page 1: fig_caps=[] table_caps=[] raster_imgs=[0]; Pass 2 — captured title, authors, affiliations, IEEE JSSC Vol. 32 No. 3 pp. 357–369 March 1997, PII `S 0018-9200(97)01294-8`, Abstract, Index Terms, Section I intro, and Section II Eq. (1); Pass 3 — verified verbatim Eq. (1) $Z_{\text{in}} = Z_0 \cdot \gamma l = (r + j\omega L) l$ and author names/affiliations from `page01_render.png`.
- Page 2: fig_caps=[] table_caps=[] raster_imgs=[0]; Pass 2 — captured Eq. (2) reactance bound ($40\pi\ \Omega$, $20\ \text{nH}$ at 1 GHz, $100$–$200\ \Omega$ $Z_0$, $1$–$100\ \Omega\text{-cm}$ substrate), circular vs rectangular trade-off (10% $Q$ gain), Section III prior-art survey [10]–[19], and Section IV modeling limits [20]–[21]; Pass 3 — verified Eq. (2) symbol $\bullet$ and $40\pi\ \Omega$ from `page02_render.png`.
- Page 3: fig_caps=[1] table_caps=[I] raster_imgs=[2]; Pass 2 — embedded `figure_01.png`, transcribed Table I (`table_i.png`), captured GEMCAP2 segmented modeling methodology [3], [4], [6], [22]–[28] and $N=8 \implies 4N=32$ sections example; Pass 3 — verified Table I 6 rows/values against `table_i.png` and Fig. 1 layout labels against `page03_render.png`.
- Page 4: fig_caps=[2, 3] table_caps=[] raster_imgs=[2]; Pass 2 — embedded `figure_02.png` and `figure_03.png`, captured corner parasitics ($L_{\text{bend}}, C_{\text{bend}}$), underpass capacitance, thermal loss coefficients, and Section IV-B compact $\pi$-model intro; Pass 3 — verified all 9 numeric component values in Fig. 3 ($C_o=22\ \text{fF}, r_s=7.75\ \Omega, L=5.4\ \text{nH}, C_{ox1}=143\ \text{fF}, r_{si1}=483\ \Omega, C_{si1}=42\ \text{fF}, C_{ox2}=154\ \text{fF}, r_{si2}=667\ \Omega, C_{si2}=38\ \text{fF}$) and caption ($N_t=4.5, W=10\ \mu\text{m}, S=5\ \mu\text{m}$) from `page04_render.png`.
- Page 5: fig_caps=[] table_caps=[] raster_imgs=[0]; Pass 2 — captured Frlan [30] compact extraction steps, Section IV-C $Q$-factor definition $(\omega L_S)/r_T$ [31], Eq. (3) one-port $Q$ formula, $f_{\text{sub}} = 1/(2\pi C_{ox1} r_{\text{Si1}})$, $\rho < 1\ \Omega\text{-cm}$ validity limit, and Section V Sonnet 3-D EM validation setup; Pass 3 — verified Eq. (3) fourth-power $(\omega/\omega_{ox})^4$ numerator term and denominator $1+(\omega C_{ox1} r_{\text{Si1}})^2$ from `page05_render.png`.
- Page 6: fig_caps=[4, 5] table_caps=[] raster_imgs=[2]; Pass 2 — embedded `figure_04.png` and `figure_05.png`, captured GEMCAP2 vs Sonnet agreement ($L \approx 5\ \text{nH}$, $R_{\text{dc}} \approx 8.5\ \Omega$, $\text{SRF} \approx 10\ \text{GHz}$), SUN SPARC-2 64 MB RAM runtime ($<2\ \text{min}$ vs $50\ \text{min}$ for 11 points), and Section VI test structures ($1.8\ \text{nH}$ 3.5-turn, $5\ \text{nH}$ 4.5-turn); Pass 3 — fixed Fig. 5 crop bleed by selecting `e_near_caption_drawing` and verified $8.5\ \Omega$ and timing numbers from `page06_render.png`.
- Page 7: fig_caps=[6] table_caps=[] raster_imgs=[1]; Pass 2 — embedded `figure_06.png`, captured 2-port coaxial RF probe $S$-parameter setup, Section VI-A width ($5$ vs $15\ \mu\text{m}$) and spacing ($1.5$ vs $7.5\ \mu\text{m}$) findings, and turn-count experiment intro; Pass 3 — verified Fig. 6 legend/curves and $L=5\ \text{nH}$ caption from `page07_render.png`.
- Page 8: fig_caps=[7] table_caps=[II] raster_imgs=[2]; Pass 2 — embedded `figure_07.png`, transcribed Table II (`table_ii.png`), captured negative mutual coupling explanation for center-gap shrinking and Section VI-B $1$–$3\ \mu\text{m}$ Al thickness sweep ($Q=5 \to 10$ at $3\ \text{GHz}$ for $1.8\ \text{nH}$, $W=15\ \mu\text{m}, S=1.5\ \mu\text{m}$); Pass 3 — verified all 5 rows × 5 columns of Table II against `table_ii.png` and fixed PDF `\x16` / `:` artifacts ($W=10\ \mu\text{m}, S=1.5\ \mu\text{m}$).
- Page 9: fig_caps=[8] table_caps=[] raster_imgs=[1]; Pass 2 — embedded `figure_08.png`, captured lossless-substrate comparison ($<1.5\ \text{GHz}$ agreement), Section VI-C oxide thickness summary, and $10$ vs $0.01\ \Omega\text{-cm}$ substrate resistivity comparison ($2\times$ peak $Q$ drop, $4\ \text{GHz}$ reactance peak, unchanged $5\ \text{nH}$ low-$f$ inductance); Pass 3 — verified Fig. 8 legend (`3um sim.`, `3um meas.`, `1um meas.`, `Ideal sub.`) and $L=1.8\ \text{nH}$ caption from `page09_render.png`.
- Page 10: fig_caps=[9, 10] table_caps=[] raster_imgs=[2]; Pass 2 — embedded `figure_09.png` and `figure_10.png`, captured Section VII processing tolerances ($<3\%$ $L/M$ for $\pm 0.2\ \mu\text{m}$ $W/S$, $<5\%$ SRF for $\pm 1\ \mu\text{m}$ oxide and $\pm 50\%$ $\rho$); Pass 3 — verified $\pm 0.2\ \mu\text{m}$, $\pm 1\ \mu\text{m}$, $\pm 50\%$ tolerance numbers (missing $\pm$ in raw PDF text extraction) from `page10_render.png`.
- Page 11: fig_caps=[] table_caps=[] raster_imgs=[0]; Pass 2 — captured temperature coefficients ($+0.44\%/^\circ\text{C}$ Al–Cu [32], $0.4\%/^\circ\text{C}$ Au, $+0.7\%/^\circ\text{C}$ Si [33]), all six Section VIII layout/process design rules, 20% metal-stacking trade-off [17], and Section IX conclusions intro; Pass 3 — verified $+0.44\%/^\circ\text{C}$ and $+0.7\%/^\circ\text{C}$ signs/units and $5W$ rules from `page11_render.png`.
- Page 12: fig_caps=[11] table_caps=[] raster_imgs=[1]; Pass 2 — embedded `figure_11.png`, captured Section IX conclusions, Acknowledgment (Nortel Semiconductor, Nortel Technology Ltd., A. Veluswami), and all 33 bibliography references [1]–[33]; Pass 3 — verified Fig. 11 axes ($Q$-factor, Conductor Width 5–20 microns, Number of Turns 2–10) and expanded IEEE `——,` repeat-author dashes in [5], [11], [12] for DOI resolution.
- Page 13: fig_caps=[] table_caps=[] raster_imgs=[2]; Pass 2 — reviewed author biographies (John R. Long, Miles A. Copeland) for affiliation/history context; no new figures, tables, or technical claims; Pass 3 — confirmed zero missed figures/tables on page 13 (`raster_imgs=[2]` are author portraits).

### Pass 3 accuracy audit:

- **Verified:**
  - Author names, IEEE grades, and affiliations (`John R. Long, Member, IEEE`, University of Toronto; `Miles A. Copeland, Fellow, IEEE`, Carleton University) against `page01_render.png` and `page13_render.png`.
  - Equations (1), (2), and (3) symbol-by-symbol against `page01_render.png`, `page02_render.png`, and `page05_render.png` (since `pdftotext` omitted embedded equation glyphs).
  - All 6 rows of Table I against `table_i.png` and all 5 rows × 5 columns of Table II against `table_ii.png`. `verify_table_extraction.py` reported both tables as `skipped (0/0 cells, ratio=0)` because `extraction_method` is `image_only`; both were transcribed manually from their PNG clips.
  - All 11 figure captions and PNG crops visually inspected against `page03_render.png`–`page12_render.png`, confirming readable `Fig. N.` labels, clean top/bottom margins, and zero neighbor-column bleed.
  - Paper DOI `10.1109/4.557634` verified against IEEE JSSC Vol. 32, No. 3, pp. 357–369 (1997) / PII `S 0018-9200(97)01294-8`.
- **Corrected:**
  - Replaced PDF font extraction artifacts in captions and text: `\x16m` $\to$ `µm`, `4:5` / `1:8` / `1:5` $\to$ `4.5` / `1.8` / `1.5`, missing `±` and `°C` symbols restored from visual page renders, and `ﬁ` ligatures normalized to UTF-8 `fi`.
  - Fixed Fig. 5 image crop by switching from `c_column_raster` (which clipped the tail of Fig. 4's caption at the top edge) to `e_near_caption_drawing`.
  - Expanded IEEE repeat-author em-dash markers (`——,`) in References [5], [11], and [12] to explicit author names (`J. R. Long and M. A. Copeland` and `N. M. Nguyen and R. G. Meyer`) prior to running `resolve_dois.py`.

### Pass 3: Figure selection

All 11 figures visually inspected against `figures/candidates/` and confirmed via `select_figure.py`:

- Fig. 1: `c_column_raster` — complete 3-turn layout diagram with ports, dimensions, and caption.
- Fig. 2: `f_near_caption_full_drawing` — complete full-width 1-turn distributed circuit model and caption.
- Fig. 3: `d_full_width_raster` — complete compact pi-model schematic with all element values and caption.
- Fig. 4: `b_full_width_vector` — complete dual-axis impedance plot with legend and caption.
- Fig. 5: `e_near_caption_drawing` — clean crop of layouts (a) and (b) without Fig. 4 caption bleed at top (replaces default `c_column_raster`).
- Fig. 6: `b_full_width_vector` — complete $Q$ vs metal width plot with legend and caption.
- Fig. 7: `b_full_width_vector` — complete $Q$ vs metal spacing plot with legend and caption.
- Fig. 8: `b_full_width_vector` — complete $Q$ vs metal thickness plot with legend and caption.
- Fig. 9: `d_full_width_raster` — complete $Q$ vs oxide thickness plot with legend and caption.
- Fig. 10: `d_full_width_raster` — complete dual-axis impedance vs substrate resistivity plot with legend and caption.
- Fig. 11: `c_column_raster` — complete 3-D $Q$-factor surface plot with axes and caption.
