# A Novel Toroidal Inductor Structure With Through-Hole Vias in Ground Plane

## Bibliographic information

| Field | Value |
|-------|-------|
| Authors | Michael D. Phillips, Raghu Kumar Settaluri |
| Affiliations | School of Electrical Engineering and Computer Science, Oregon State University, Corvallis, OR 97331-3211 USA (Phillips now with Test Engineering Division, Tektronix, Beaverton, OR 97077 USA) |
| Venue | IEEE Transactions on Microwave Theory and Techniques |
| Venue type | journal |
| Year | 2006 |
| Volume / issue / pages | Vol. 54, No. 4, pp. 1325–1330 |
| Paper DOI | [10.1109/TMTT.2006.871352](https://doi.org/10.1109/TMTT.2006.871352) |
| arXiv | N/A |
| URL | https://doi.org/10.1109/TMTT.2006.871352 |
| Keywords | Multiple coupled lines, planar transmission lines, RF/microwave inductors |
| Open access | No |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- Proposes a compact multilayer toroidal inductor topology in stripline or microstrip configurations where an intermediate ground plane isolates top parallel coupled lines from bottom slanted coupled lines, connected by through-hole vias.
- The intermediate ground plane suppresses direct coupling between top and bottom windings, enabling a simple three-stage cascaded multiport network model (top coupled lines, lumped $\pi$-model vias, bottom slanted coupled lines) instead of full 3-D EM optimization alone.
- Simulated 2- and 3-turn stripline and microstrip designs (10.5–18.99 nH, $F_{res}$ = 2.98–4.89 GHz, $Q_{\max}$ = 87.3–148.1) show close low-frequency inductance match and consistent $Q$-factor trends against Ansoft HFSS 3-D EM simulations.
- For an ~11-nH microstrip inductor at $w = s = 0.5\text{ mm}$, a 2-turn toroid achieves $Q_{\max} = 219$ in a $7.5\text{ mm}^2$ footprint versus $Q_{\max} = 139.2$ in $24.63\text{ mm}^2$ for a 2-turn circular spiral ($3.28\times$ smaller area, ~1.57$\times$ higher peak $Q$).
- A milled 2-turn prototype on back-to-back 31-mil Rogers RT/duroid 5880 substrates measured on an HP 8722C VNA with TRL calibration confirms the EM simulation trend ($L_{dc} \approx 10\text{ nH}$, $Q_{\max} > 200$, $F_{res} \approx 2.8\text{ GHz}$).

## Problem statement

Conventional planar RF/microwave inductors—such as square or circular spiral inductors, solenoidal inductors, and prior coreless toroidal inductors—suffer from large lateral footprints that limit integration density and yield in wireless modules and RFICs. Furthermore, strong 3-D interstage and turn-to-turn electromagnetic coupling between segments makes analytical modeling difficult, forcing designers to rely on approximate closed-form formulas, empirical fitting, or time-consuming full-wave 3-D EM simulations and fabrication iterations.

## Motivation

Modern wireless handheld systems increasingly integrate multiple RF functions (cellular, PDA, GPS) into a single compact module or chip. Reducing the footprint of passive inductors while simultaneously raising quality factor ($Q$) and providing a tractable, accurate analytical synthesis model directly enables denser component placement, lower loss, and faster RF/mixed-signal design turnaround.

## Prior art

- **Planar spiral inductors** ([1]–[8]): Square and circular spirals are industry-standard and deliver moderate-to-good $Q$, but consume substantial die/board area. Square spirals are typically modeled via segmentation and coupled-line analysis ([9]), whereas circular spirals generally require full-wave EM simulation and fabrication ([1], [2], [4], [5], [7]).
- **Solenoidal inductors** ([10], [11]): Surface-micromachined and 3-D embedded solenoids reduce lateral footprint compared to planar spirals, but still rely on approximate closed-form models or EM/experimental characterization due to complex 3-D segment interactions.
- **Toroidal inductors** ([12]–[15]): Microreplicated RF toroids ([12]), RFIC toroidal inductors ([13]), coreless optimal-form toroids ([14]), and LTCC toroidal designs ([15]) offer confined magnetic flux and compact form factors, yet interstage coupling between top and bottom windings previously hindered simple analytical multiport modeling.
- **Multiconductor coupled-line modeling** ([16]–[20]): Folded-line couplers ([16]) and SPICE/multiport formulations for homogeneous ([19]) and inhomogeneous ([17], [18], [20]) coupled transmission lines provide the mathematical foundation adapted here, combined with Bahl's lossless via model ([9]) extended to include conductor and dielectric losses.

## Category of work

Primary: `circuit-design`  
Secondary: `circuit-theory`  
Note: Multilayer stripline/microstrip toroidal inductor topology with through-ground-plane vias and cascaded multiconductor transmission-line network model.

## Method / approach

The proposed inductor consists of two metallization layers separated by two dielectric layers with an **intermediate ground plane** placed halfway through the core (total core thickness 62 mil in all examples, using two 31-mil layers for microstrip or four 31-mil layers with outer top/bottom ground planes for stripline). Metal Layer 1 carries $N+1$ parallel multiple-coupled lines, while Metal Layer 2 carries $N$ slanted multiple-coupled lines; they are interconnected through $2N$ vertical vias passing through circular clearance holes in the intermediate ground plane (Section II, Fig. 1).

Because the intermediate ground plane electromagnetically isolates Metal Layer 1 from Metal Layer 2, the 3-D toroid decomposes into a cascade of three independent multiport networks:

1. **Top parallel $N$-coupled line section** (and slanted bottom section modeled as parallel coupled lines with slanting-angle length compensation). For a homogeneous stripline medium, the $2N \times 2N$ port admittance matrix is expressed directly from the per-unit-length capacitance matrix $[C]_{N \times N}$, propagation constant $\gamma$, and line length $l$:

$$[Y]_{2N \times 2N} = \frac{1}{\sqrt{\epsilon_r \epsilon_o \mu_o}} * \begin{bmatrix} [C]_{N \times N}\coth(\gamma l) & -[C]_{N \times N}\operatorname{cosech}(\gamma l) \\ -[C]_{N \times N}\operatorname{cosech}(\gamma l) & [C]_{N \times N}\coth(\gamma l) \end{bmatrix} \quad (1)$$

For inhomogeneous microstrip configurations, analogous expressions use both $[C]$ and $[L]$ matrices ([17], [20]).

2. **Through-ground-plane via model** (Fig. 2): Each via is modeled independently (neglecting inter-via coupling) as a lossy $\pi$ equivalent circuit with series resistance and inductance ($R_1, L_1$) and shunt pad/clearance capacitances and substrate/loss conductances ($C_1 \parallel R_2$ at port 1, $C_2 \parallel R_3$ at port 2). Parameters are extracted by optimizing the $\pi$-network S-parameters against a single-via 2-port HFSS simulation.

3. **Two-port network reduction and extraction**: Connecting the top layer, $2N$ via networks, and bottom layer yields a reduced 2-port impedance matrix $[Z]$ (following [16]). Short-circuiting port 2 gives the input impedance $Z_{sc}$, inductance $L$ (in nH), and quality factor $Q$:

$$Z_{sc} = Z(1,1) - Z(1,2) + Z(1,2)\frac{Z(2,2) - Z(1,2)}{Z(2,2)} \quad (2)$$

$$L = \frac{\operatorname{imag}(Z_{sc})}{2 * \pi * \text{Freq} * 1\text{e-}9} \quad (3)$$

$$Q = \frac{\operatorname{imag}(Z_{sc})}{\operatorname{real}(Z_{sc})} \quad (4)$$

### Key geometric and model parameters

| Parameter | Value / Definition | Notes |
|-----------|-------------------|-------|
| $N$ | Number of bottom slanted lines | $N+1$ top parallel lines, $2N$ vias; Section III uses $N=2$ for 2-turn and $N=3$ for 3-turn (Section II prose notes "$N-1$ turn") |
| $\varepsilon_r$ | $2.2$ | Rogers RT/duroid 5880 dielectric constant |
| Layer thickness | $31\text{ mil}$ per layer | 4 layers in stripline, 2 back-to-back layers in microstrip (62-mil core) |
| Metal thickness | $17\ \mu\text{m}$ | Copper cladding |
| Baseline designs | $w = 0.1\text{ mm}, s = 0.1\text{ mm}, l = 1\text{ mm}$ | Ground hole = $0.1\text{ mm}$, via dia. = $0.05\text{ mm}$ |
| Spiral-comparison & prototype | $w = 0.5\text{ mm}, s = 0.5\text{ mm}, l = 3\text{ mm}$ | Prototype: via dia. = $0.25\text{ mm}$, ground hole = $0.4\text{ mm}$ |

## Experimental setup

- **Simulation tools**: Ansoft HFSS 3-D full-wave electromagnetic simulator for both single-via S-parameter extraction and complete 2-turn/3-turn inductor verification; circuit/network model computations using extracted $[C]/[L]$ coupled-line matrices and Table I via parameters.
- **Baseline designs**: Two-turn and three-turn stripline and microstrip toroids ($w = 0.1\text{ mm}$, $s = 0.1\text{ mm}$, $l = 1\text{ mm}$, $\varepsilon_r = 2.2$, $31\text{ mil}$ layers, $17\ \mu\text{m}$ metal).
- **Spiral benchmark**: Two-turn circular microstrip spiral ($w = 0.5\text{ mm}$, $s = 0.5\text{ mm}$, inner radius $0.75\text{ mm}$, 31-mil RT/duroid, $\varepsilon_r = 2.2$) compared against a 2-turn microstrip toroid ($w = 0.5\text{ mm}$, $s = 0.5\text{ mm}$, $l = 3\text{ mm}$, 62-mil core).
- **Fabrication**: In-house mechanical milling on two back-to-back 31-mil Rogers RT/duroid 5880 boards; vias implemented using bare 30-gauge wire ($0.25\text{ mm}$ diameter) through $0.4\text{ mm}$ ground-plane clearance holes (without plated through-holes).
- **Measurement**: Hewlett-Packard 8722C vector network analyzer performing two-port and short-circuited one-port S-parameter measurements with Thru-Reflect-Line (TRL) calibration to de-embed microstrip feed lines.

## Results summary

- **Model vs. HFSS accuracy (Figs. 3–4, Table II)**: The analytical network model closely reproduces low-frequency inductance and $Q$-factor trends for both 2-turn and 3-turn designs in stripline ($L_{dc} = 10.5\text{ nH}$ and $17.32\text{ nH}$, $Q_{\max} = 88.5$ and $87.3$, $F_{res} = 4.89\text{ GHz}$ and $3.16\text{ GHz}$) and microstrip ($L_{dc} = 11.16\text{ nH}$ and $18.99\text{ nH}$, $Q_{\max} = 93.8$ and $148.1$, $F_{res} = 4.85\text{ GHz}$ and $2.98\text{ GHz}$). High-frequency deviations in inductance and $F_{res}$ arise because the 2-D transmission-line model omits inter-via coupling and input–output coupling.
- **Toroid vs. spiral comparison (Fig. 5, Table II)**: At ~11 nH, the 2-turn microstrip toroid achieves $L_{dc} = 11.06\text{ nH}$ and $Q_{\max} = 219$ ($F_{res} = 2.75\text{ GHz}$) in $7.5\text{ mm}^2$, whereas the 2-turn microstrip spiral achieves $L_{dc} = 10.87\text{ nH}$ and $Q_{\max} = 139.2$ ($F_{res} = 2.88\text{ GHz}$) in $24.63\text{ mm}^2$. Thus the toroid reduces area by over $3\times$ ($24.63/7.5 = 328\%$) and boosts peak $Q$ by ~57% ($219/139.2 = 1.57\times$, described by authors as "150%").
- **Fabricated prototype measurement (Figs. 6–7)**: Measured two-turn microstrip toroid matches EM simulation well, yielding $L_{dc} \approx 10\text{ nH}$, peak $Q > 200$ around 1–1.2 GHz, and $F_{res} \approx 2.8\text{ GHz}$, with modest upward slope in $L(f)$ and broadened $Q(f)$ attributed to milling tolerances and unplated 30-gauge wire vias.

## Contributions

- Proposed a toroidal inductor configuration with an intermediate ground plane and through-hole vias suitable for both stripline and microstrip multilayer implementations.
- Developed a simplified cascaded multiport analytical/network model combining top parallel coupled lines, bottom slanted coupled lines, and lossy $\pi$-equivalent via models extracted from single-via EM simulations.
- Demonstrated via full-wave HFSS simulations that the toroidal inductor achieves >300% footprint ratio reduction ($24.63\text{ mm}^2 \to 7.5\text{ mm}^2$) and higher peak $Q$ ($219$ vs. $139.2$) compared to a conventional circular spiral of similar inductance (~11 nH).
- Fabricated and TRL-measured a 2-turn microstrip toroidal inductor prototype on RT/duroid 5880, confirming agreement with EM predictions.

## Innovations

- **Ground-plane core splitting for model decoupling**: Placing an intermediate ground plane between top and bottom winding layers eliminates direct vertical magnetic/electric coupling between metal layers 1 and 2, turning an intractable 3-D EM problem into three modular 2-D/lumped subnetworks.
- **Analysis:** Extending Bahl's lossless through-ground via model ([9]) with shunt loss resistors ($R_2, R_3$) and series loss ($R_1$) allows a single via EM optimization (per stackup/width) to be reused across arbitrary turn counts $N$ and line lengths $l$.
- **Analysis:** Confining magnetic flux within the 62-mil dual-substrate toroidal core yields substantial lateral area savings ($7.5\text{ mm}^2$ vs. $24.63\text{ mm}^2$) while avoiding the inner-turn crowding eddy-current losses typical of planar spirals.

## Limitations and future work

- **Omitted 3-D couplings**: The analytical model treats the 3-D structure as a 2-D transmission-line cascade and neglects inter-via coupling and input–output coupling, causing divergence from HFSS at higher frequencies near self-resonance (especially for 3-turn designs in Figs. 3–4).
- **Via dependence on EM extraction**: Each via geometry/substrate combination still requires an initial full-wave EM simulation and optimization to populate Table I parameters.
- **Fabrication sensitivity**: In-house milling and manual 30-gauge wire soldering (instead of plated through-holes) introduced measurable inductance slope and $Q$-curve shifts in Fig. 7.
- **Single measured prototype**: Only a single 2-turn microstrip device on thick PCB-like RT/duroid (62-mil core) was fabricated and tested; stripline prototypes, higher turn counts, and on-chip/LTCC realizations were left for future application.

## Research opportunity

1. **Gap from prior art**: Earlier toroidal inductors ([12]–[15]) and 3-D solenoids ([10], [11]) lacked a modular closed-form/network synthesis flow because interstage coupling across the core forced full-3-D EM simulation for every turn count or geometry change.
2. **Gap from this paper**: The 2-D cascaded model ignores inter-via magnetic/capacitive coupling and port-to-port coupling, leading to $F_{res}$ and high-frequency $L(f)$ errors (Figs. 3–4). Moreover, the paper compares a 62-mil dual-substrate toroid against a single-layer 31-mil spiral without quantifying vertical thickness trade-offs, and only tests a discrete PCB-scale (0.5 mm trace, 30-gauge wire) microstrip prototype rather than standard plated-via multilayer PCBs, LTCC, or IC BEOL stackups.
3. **Concrete opportunities**:
   - *Analysis (Inter-via coupling extension)*: Augment the central $2N$-via subnetwork in Fig. 1(f) from $2N$ decoupled $\pi$-models to a coupled $2N \times 2N$ multiport matrix (mutual $M_{via}$ and $C_{via}$ between adjacent vias) to close the high-frequency gap in Figs. 3–4 without losing modularity.
   - *Analysis (Plated-via & LTCC/IC BEOL scaling)*: Re-evaluate the topology on standard multi-metal IC stackups (e.g., IHP SG13G2 or 6–8 metal CMOS BEOL) and commercial plated-through-hole PCB / Rogers RO4350B stackups, where thin inter-metal dielectrics alter $L_{via}$ vs. line-to-ground capacitance $C_{1,2}$ and may shift optimal aspect ratios ($w, s, l$, via pitch).
   - *Analysis (Differential & transformer extensions)*: Exploit the intermediate ground plane and symmetric parallel/slanted windings to construct differential center-tapped toroidal inductors or 1:1 / $N$:$M$ toroidal transformers by interleaving primary and secondary turns on Metal Layers 1 and 2.
   - *Analysis (Automated synthesis & sizing)*: Pair the analytical coupled-line + via $\pi$-network model (Eqs. (1)–(4)) with openEMS / HFSS verification to build an inverse sizing optimizer targeting specified $(L_{dc}, Q_{\max}, F_{res})$ under stackup DRC limits.

## Pros and cons

### Pros

- Clean physical insight: splitting the toroidal core with an intermediate ground plane provides both strong layer-to-layer isolation for tractable modeling and straightforward stripline/microstrip compatibility.
- Dramatic footprint and $Q$ gains in the microstrip comparison: $3.28\times$ smaller area ($7.5\text{ mm}^2$ vs. $24.63\text{ mm}^2$) and $1.57\times$ higher $Q_{\max}$ ($219$ vs. $139.2$) at ~11 nH (Table II, Fig. 5).
- Thorough validation chain covering analytical network theory, 3-D full-wave HFSS simulations (2- and 3-turn stripline and microstrip), and TRL-calibrated VNA hardware measurement.

### Cons

- *Analysis*: The footprint comparison in Section III-A pits a 2-layer 62-mil thick toroidal core (plus intermediate ground plane) against a single-layer 31-mil microstrip spiral—doubling vertical thickness and requiring via processing, which should be weighed in thickness-constrained modules.
- *Analysis*: The analytical model relies on EM-extracted via parameters and omits inter-via and input–output coupling, producing noticeable $F_{res}$ and $Q$ divergence above ~1 GHz (e.g., 3-turn stripline and microstrip in Figs. 3–4).
- *Analysis*: The fabricated prototype uses coarse hand-soldered 30-gauge wires on a 0.5-mm trace milled board, leaving the manufacturability and loss of plated microvias at sub-100 $\mu\text{m}$ dimensions unverified experimentally; additionally, the prose contains minor inconsistencies (stating "$N-1$ turn" in Section II vs. $N$-turn in Section III, and "over 300%" / "150%" ratios in Section IV).

## Benchmarks and tables

### Table I: MODEL PARAMETERS FOR STRIPLINE AND MICROSTRIP VIAS

Source page 3.  
Data: [PNG](./tables/table_i.png) (image-only table; transcribed manually from PNG)

| Parameter | Stripline | Microstrip |
|-----------|-----------|------------|
| $L_1$ (nH) | 1.38 | 1.21 |
| $C_1$ (fF) | 25.74 | 43.15 |
| $C_2$ (fF) | 39.80 | 31.21 |
| $R_1$ ($\Omega$) | 0.125 | 0.163 |
| $R_2$ ($\Omega$) | 308k | 21k |
| $R_3$ ($\Omega$) | 180k | 100k |

Description: Optimized $\pi$-equivalent circuit parameters for a single through-ground-plane via extracted from 2-port HFSS S-parameter simulations ($w = s = 0.1\text{ mm}$, ground hole $= 0.1\text{ mm}$, via dia. $= 0.05\text{ mm}$).

### Table II: PERFORMANCE COMPARISON FOR VARIOUS INDUCTOR DESIGNS

Source page 4.  
Data: [PNG](./tables/table_ii.png) (image-only table; transcribed manually from PNG)

| Structure | Turns | $L_{dc}$ (nH) | $F_{res}$ (GHz) | $Q_{\max}$ |
|-----------|-------|---------------|-----------------|------------|
| Stripline Toroid | 2 | 10.5 | 4.89 | 88.5 |
| Stripline Toroid | 3 | 17.32 | 3.16 | 87.3 |
| Microstrip Toroid | 2 | 11.16 | 4.85 | 93.8 |
| Microstrip Toroid | 3 | 18.99 | 2.98 | 148.1 |
| Microstrip Spiral | 2 | 10.87 | 2.88 | 139.2 |
| Microstrip Toroid (for comparison) | 2 | 11.06 | 2.75 | 219 |

Description: Simulated DC inductance, self-resonant frequency, and peak quality factor across the baseline $0.1$-mm toroids (rows 1–4) and the ~11-nH $0.5$-mm spiral vs. toroid comparison (rows 5–6).

## Figures

### Figure 1: Proposed toroidal inductor configuration with intermediate ground plane. (a) Stripline geometry. (b) Microstrip geometry. (c) Top metal layer. (d) Bottom metal layer. (e) Top view of the composite structure. (f) Network model for the toroidal structure.

![Figure 1](./figures/figure_01.png)

*Page 2. Interpretation: Cross-sectional stackups, layer layouts, composite alignment, and the three-stage multiport cascade model linking $N+1$ parallel top lines to $N$ slanted bottom lines via $2N$ through-ground vias.*

### Figure 2: Via through the ground plane. (a) 3-D view. (b) Equivalent circuit.

![Figure 2](./figures/figure_02.png)

*Page 2. Interpretation: Single through-ground-plane via geometry with de-embedded feed points and its lossy six-element $\pi$ equivalent circuit ($R_1, L_1, C_1, R_2, C_2, R_3$).*

### Figure 3: Frequency response for the stripline toroidal designs. (a) Inductance. (b) Quality factor.

![Figure 3](./figures/figure_03.png)

*Page 3. Interpretation: Analytical network model versus HFSS 3-D EM simulations for 2- and 3-turn stripline toroids, showing tight low-frequency inductance match and diverging $Q$ above 1.5 GHz.*

### Figure 4: Frequency response for the microstrip toroidal designs. (a) Inductance. (b) $Q$ factor.

![Figure 4](./figures/figure_04.png)

*Page 3. Interpretation: Analytical network model versus HFSS 3-D EM simulations for 2- and 3-turn microstrip toroids, showing ~1 nH offset in 2-turn inductance and shifted peak-$Q$ frequencies due to omitted 3-D couplings.*

### Figure 5: Response comparison between a two-turn toroid and a two-turn spiral inductor with same line width and spacing. (a) Inductance. (b) $Q$ factor.

![Figure 5](./figures/figure_05.png)

*Page 4. Interpretation: HFSS comparison at ~11 nH ($w = s = 0.5\text{ mm}$) demonstrating higher peak $Q$ (219 vs. 139.2) and slightly higher inductance for the 2-turn toroid in less than one-third the area.*

### Figure 6: Fabricated microstrip toroidal inductor. (a) Actual device for size comparison. (b) Test structure for two-port measurement.

![Figure 6](./figures/figure_06.png)

*Page 4. Interpretation: Milled 2-turn microstrip toroidal inductor ($7.5\text{ mm}^2$) photographed on a U.S. penny for scale alongside the two-port microstrip test fixture used for TRL VNA measurements.*

### Figure 7: Measurement results for the fabricated two-turn toroidal inductor shown in Fig. 6 (a) Inductance. (b) $Q$ factor.

![Figure 7](./figures/figure_07.png)

*Page 5. Interpretation: TRL-de-embedded HP 8722C VNA measurements versus HFSS EM simulations for the fabricated 2-turn toroid, confirming >200 peak $Q$ and ~2.8 GHz self-resonance.*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported |
| Data | Not reported |
| Supplement | Not reported |

## References

1. A. Sutono, D. Heo, Y. Chen, and J. Lasker, "High-Q LTCC-based passive library for wireless system-on-package module development," IEEE Trans. Microw. Theory Tech., vol. 49, no. 10, pp. 1715-1724, Oct. 2001 DOI: [10.1109/22.954775](https://doi.org/10.1109/22.954775) `[resolved]`
2. P. Pieters, K. Vaesen, S. Brebels, S. Mahmoud, W. Raedt, E. Byne, and R. P. Mertens, "Accurate modeling of high-Q spiral inductors in thin-film multilayer technology for wireless telecommunication application," IEEE Trans. Microw. Theory Tech., vol. 49, no. 4, pp. 589-599, Apr. 2001 DOI: [10.1109/22.915431](https://doi.org/10.1109/22.915431) `[resolved]`
3. I. J. Bahl, "Improved quality factor spiral inductors on GaAs substrates," IEEE Microw. Guided Wave Lett., vol. 9, no. 10, pp. 398-400, Oct. 1999 DOI: [10.1109/75.798028](https://doi.org/10.1109/75.798028) `[resolved]`
4. I. J. Bahl, "High-performance inductors," IEEE Trans. Microw. Theory Tech., vol. 49, no. 4, pp. 654-664, Apr. 2001 DOI: not found `[error]`
5. C. P. Yue and S. S. Wong, "Physical modeling of spiral inductors on silicon," IEEE Trans. Electron Devices, vol. 47, no. 3, pp. 560-568, Mar. 2000 DOI: not found `[error]`
6. A. Watson, P. Francis, K. Hwang, and A. Weisshaar, "Wide-band distributed modeling of spiral inductors in RFICs," in IEEE MTT-S Int. Microw. Symp. Dig., Jan. 2003, pp. 1011-1015 DOI: not found `[error]`
7. A. Watson, D. Melendy, P. Francis, K. Hwang, and A. Weisshaar, "A comprehensive compact-modeling methodology for spiral inductors in silicon-based RFICs," IEEE Trans. Microw. Theory Tech., vol. 52, no. 3, pp. 849-857, Mar. 2004 DOI: not found `[error]`
8. N. Talwalkar, C. P. Yue, and S. Wong, "Analysis and synthesis of on-chip spiral inductors," IEEE Trans. Electron Devices, vol. 52, no. 2, pp. 176-182, Feb. 2005 DOI: [10.1109/ted.2004.842535](https://doi.org/10.1109/ted.2004.842535) `[resolved]`
9. I. Bahl, Lumped Elements for RF and Microwave Circuits. Norwood, MA: Artech House, 2003, p. 88, 284-286 DOI: not found `[unresolved]`
10. Y. Kim and M. G. Allen, "Surface micromachined solenoid inductors for high frequency applications," IEEE Trans. Comp., Packag. Manuf. Technol., vol. 21, no. 1, pp. 26-33, Jan. 1998 DOI: not found `[error]`
11. S. Lee, J. Choi, and I. Yung, "Modeling and analysis of 3-D solenoid embedded inductors," IEEE Trans. Electron. Packag. Manuf., vol. 25, no. 1, pp. 34-41, Jan. 2002 DOI: [10.1109/tepm.2002.1000481](https://doi.org/10.1109/tepm.2002.1000481) `[resolved]`
12. V. Ermolov, T. Lindstrom, H. Nieminen, M. Olsson, M. Read, T. Ryhanen, S. Silanto, and S. Uhrberg, "Microreplicated RF toroidal inductors," IEEE Trans. Microw. Theory Tech., vol. 52, no. 1, pp. 29-37, Jan. 2004 DOI: not found `[error]`
13. W. Liu, J. Suryanarayanan, J. Nath, S. Mohammadi, L. P. B. Katehi, and M. B. Steer, "Toroidal inductors for radio frequency integrated circuits," IEEE Trans. Microw. Theory Tech., vol. 52, no. 2, pp. 646-654, Feb. 2004 DOI: not found `[error]`
14. P. Murgatroyd, "The optimal form for coreless inductors," IEEE Trans. Magn., vol. 25, no. 5, pp. 2670-2677, May 1989 DOI: [10.1109/20.24507](https://doi.org/10.1109/20.24507) `[resolved]`
15. M. Phillips and R. K. Settaluri, "New toroidal inductor configurations for LTCC applications," in Proc. Ceram. Interconnect Technol.: Next Generation II, Denver, CO, Apr. 26-28, 2004, pp. 100-105 DOI: not found `[error]`
16. R. K. Settaluri, A. Weisshaar, C. Lim, and V. K. Tripathi, "Design of compact multilevel folded-line RF couplers," IEEE Trans. Microw. Theory Tech., vol. 47, no. 12, pp. 2331-2339, Dec. 1999 DOI: not found `[error]`
17. A. Tripathi and V. K. Tripathi, "A configuration oriented SPICE model for multiconductor transmission lines in an inhomogeneous medium," IEEE Trans. Microw. Theory Tech., vol. 46, no. 12, pp. 1999-2005, Dec. 1998 DOI: not found `[error]`
18. V. K. Tripathi, "On the analysis of symmetrical three-line microstrip circuits," IEEE Trans. Microw. Theory Tech., vol. MTT-25, no. 9, pp. 726-729, Sep. 1977 DOI: [10.1109/tmtt.1977.1129202](https://doi.org/10.1109/tmtt.1977.1129202) `[resolved]`
19. K. D. Marx and R. I. Eastin, "A configuration-oriented SPICE model for multiconductor transmission lines with homogeneous dielectrics," IEEE Trans. Microw. Theory Tech., vol. 38, no. 8, pp. 1123-1129, Aug. 1990 DOI: not found `[error]`
20. Z. Chen, "Fast computation of multiport parameters of multiconductor coupled microstrip lines," IEEE Trans. Microw. Theory Tech., vol. 43, no. 6, pp. 1393-1395, Jun. 1995 DOI: [10.1109/22.390202](https://doi.org/10.1109/22.390202) `[resolved]`
21. D. Pozar, Microwave Engineering, 2nd ed. New York: Wiley, 1998, pp. 217-222 DOI: not found `[error]`
22. H. Santos, G. Fischer, H. Tilmans, and J. van Beek, "RF MEMS for umbiquitous wireless connectivity part 2—Application," IEEE Micro, vol. 5, no. 12, pp. 50-65, Dec. 2004 DOI: not found `[error]`

## Extraction notes

- Pass 0: scaffold; `capture_figures.py`, `capture_tables.py`, and `audit_pdf.py` generated `figures_manifest.json`, `tables_manifest.json`, and `audit_manifest.json` (6 pages, 7 figures, 2 tables).
- Pass 0.5: `verify_caption_crops.py` initially flagged flush-top running-header edges on Fig. 4 and Fig. 7 (`c_column_raster`); re-selected `e_near_caption_drawing` via `select_figure.py`, after which `verify_caption_crops.py` exited 0.
- Pass 1: initial draft written in UTF-8; `resolve_dois.py --write-md` generated `references_enriched.json` (22 refs: 8 resolved, 1 unresolved, 13 Crossref HTTP 429 rate-limit errors).

### Pass 2 audit log:

- Page 1: fig_caps=[] table_caps=[] raster_imgs=[6]; Pass 2 — captured full bibliographic block (title, authors, Oregon State/Tektronix affiliations, NSF Grant ECS-0401357, DOI 10.1109/TMTT.2006.871352, Vol. 54 No. 4 April 2006 pp. 1325–1330), Abstract, Index Terms, Section I prior-art context ([1]–[15]), and start of Section II (toroid geometry and coupled-line framing).
- Page 2: fig_caps=[1, 2] table_caps=[] raster_imgs=[56]; Pass 2 — added Fig. 1 and Fig. 2 blocks, Equations (1)–(4) from rendered page image (since `get_text` dropped inline math symbols), via $\pi$-model description, and Section III setup parameters (31-mil layers, $\varepsilon_r=2.2$, 62-mil core).
- Page 3: fig_caps=[3, 4] table_caps=[I] raster_imgs=[5]; Pass 2 — added Table I via parameters, Fig. 3 and Fig. 4 blocks, Section III geometry details ($w=s=0.1\text{ mm}$, $l=1\text{ mm}$, $17\ \mu\text{m}$ metal, 2/3-turn via/line counts, Ansoft HFSS comparison), and model discrepancy discussion.
- Page 4: fig_caps=[5, 6] table_caps=[II] raster_imgs=[5]; Pass 2 — added Table II performance comparison, Fig. 5 and Fig. 6 blocks, Section III-A spiral benchmark parameters ($w=s=0.5\text{ mm}$, $r_{\text{in}}=0.75\text{ mm}$, $24.63\text{ mm}^2$ vs. $7.5\text{ mm}^2$, $Q_{\max}=219$ vs. $139.2$).
- Page 5: fig_caps=[7] table_caps=[] raster_imgs=[3]; Pass 2 — added Fig. 7 block, Section III-B fabrication/measurement details (Rogers RT/duroid 5880, $0.25\text{ mm}$ 30-gauge wire vias, $0.4\text{ mm}$ ground holes, HP 8722C VNA, TRL calibration), Section IV conclusions, and References [1]–[12].
- Page 6: fig_caps=[] table_caps=[] raster_imgs=[2]; Pass 2 — added References [13]–[22] and confirmed author biographies contain no additional technical claims or figures/tables.

### Pass 3 accuracy audit:

- Verified: All author names, order (`Michael D. Phillips` and `Raghu Kumar Settaluri`), affiliations, NSF grant (`ECS-0401357`), volume/issue/pages (`vol. 54, no. 4, pp. 1325–1330`), and paper DOI (`10.1109/TMTT.2006.871352`) against `page01_render.png`.
- Verified: Equations (1)–(4) against `page02_render.png` (`Z_{sc}`, `L = imag(Zsc)/(2*pi*Freq*1e-9)`, `Q = imag(Zsc)/real(Zsc)`, and homogeneous `[Y]_{2N x 2N}` matrix).
- Verified: All numeric cells of Table I and Table II cell-by-cell against `tables/table_i.png` and `tables/table_ii.png` (both flagged `image_only` / `needs_manual_review: true` in `tables_manifest.json`, transcribed manually).
- Verified: Every figure PNG (`figure_01.png`–`figure_07.png`) visually against `page02_render.png`–`page05_render.png` for matching captions, panels, and clean margins.
- Corrected / Noted: Noted minor internal inconsistencies in the paper text—Section II writes "$N - 1$ turn toroidal inductor will have $N + 1$ parallel-coupled lines interconnected to $N$ slant-coupled lines through $2N$ vias" whereas Section III explicitly labels $N=2$ slant lines / 3 parallel lines / 4 vias as "two-turn" and $N=3$ as "three-turn"; Section IV refers to $24.63/7.5 = 3.28\times$ footprint reduction as "over 300%" and $219/139.2 = 1.57\times$ $Q$ improvement as "150%"; Table II lists spiral $Q_{\max} = 139.2$ while Section III-A prose states "139".

### Pass 3: Figure selection

- Fig. 1: `c_column_raster` — confirmed complete (a)–(f) composite diagram and full caption with clean margins.
- Fig. 2: `c_column_raster` — confirmed complete 3-D via view (a) and $\pi$-model schematic (b) with full caption.
- Fig. 3: `c_column_raster` — confirmed complete stripline inductance and $Q$ plots (a)–(b) and caption without Table I bleed.
- Fig. 4: `e_near_caption_drawing` — switched from `c_column_raster` (which clipped the running page header at top edge); confirmed clean top whitespace and full microstrip plots + caption.
- Fig. 5: `c_column_raster` — confirmed complete toroid vs. spiral comparison plots (a)–(b) and caption without Table II bleed.
- Fig. 6: `c_column_raster` — confirmed complete fabricated inductor photos (a)–(b) and caption.
- Fig. 7: `e_near_caption_drawing` — switched from `c_column_raster` (which clipped the running page header at top edge); confirmed clean top whitespace and full measured vs. EM plots + caption.
