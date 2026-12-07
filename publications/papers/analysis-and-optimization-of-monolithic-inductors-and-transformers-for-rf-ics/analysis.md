# Analysis and Optimization of Monolithic Inductors and Transformers for RF ICs

## Bibliographic information

| Field | Value |
|-------|-------|
| Authors | Ali M. Niknejad and Robert G. Meyer |
| Affiliations | Department of Electrical Engineering and Computer Science, University of California at Berkeley, Berkeley, CA 94720 |
| Venue | IEEE 1997 Custom Integrated Circuits Conference (CICC) |
| Venue type | conference |
| Year | 1997 |
| Volume / issue / pages | Session 16.3 (16.3.1–16.3.4), pp. 375–378 (IEEE Cat. 0-7803-3669-0) |
| Paper DOI | [10.1109/CICC.1997.606650](https://doi.org/10.1109/CICC.1997.606650) |
| arXiv | Not applicable |
| URL | https://doi.org/10.1109/CICC.1997.606650 |
| Keywords | Monolithic inductors, transformers, silicon RF ICs, substrate modeling, Green function, method of moments, ASITIC |
| Open access | No (IEEE Xplore) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- Presents a fast, physics-based quasi-static electromagnetic solver for arbitrary planar arrangements of conductors (spiral inductors, coupled inductors, and monolithic transformers) over a multi-layer conductive silicon substrate, implemented in the custom CAD tool **ASITIC**.
- Separates the problem into a free-space magnetostatic inductance/resistance matrix $Z_M$ (via Geometric Mean Distance and sub-conductor discretization for skin and proximity effects) and a multi-layer substrate electrostatic impedance matrix $Z_C$ (via method of moments with a substrate Green function extended inside the multi-layer substrate).
- Demonstrates strong broadband agreement between simulated and measured two-port $y$-parameters (100 MHz to 5 GHz) across 5-turn and 9-turn square spirals, coupled 9-turn spirals spaced 100 µm apart, and an interwound 5-turn planar transformer fabricated in the Philips Qubic-2 BiCMOS process.
- Extracts compact broadband lumped equivalent circuit models (including bridging capacitance $C_{BR}$, substrate injection $C_S, R_S, Z_S$, and inter-inductor substrate coupling $R_{S1,2}, R_G$) suitable for SPICE time-domain simulation and ASITIC geometric optimization.

## Problem statement

The adoption of monolithic spiral inductors and transformers in silicon RF ICs has been limited by the lack of fast, accurate broadband models that capture the conductive silicon substrate. Prior modeling fell into two extremes: computationally expensive full-wave 3D electromagnetic (EM) simulations, or semi-empirical curve-fitting models that require test-structure fabrication before modeling. Existing analytical models oversimplified substrate impedance and inter-device coupling, and were commonly validated only against $Q$ factor (a ratio where errors cancel) or $y_{21}$ (dominated to first order by inductance and series resistance), leaving substrate losses and parasitic coupling poorly characterized.

## Motivation

Silicon RF front-end building blocks (low-noise amplifiers, mixers, VCOs, and baluns) benefit substantially from on-chip spiral inductors and transformers, which operate up to several GHz on lossy multi-layer CMOS/BiCMOS substrates. Because optimal spirals use tight conductor spacing to maximize $Q$ and modern RF ICs place multiple inductors or transformers on the same die, designers need a fast CAD tool capable of accurately predicting skin effect, proximity effect, substrate loss, and pad/inter-inductor substrate coupling—without waiting for 3D EM runs or fabricating hardware first—and translating electrical targets into optimal layouts.

## Prior art

- **Early silicon spirals and basic $\pi$-model ([1] Nguyen & Meyer, 1990):** Introduced Si IC-compatible spiral inductors and a basic lumped $\pi$ equivalent circuit, without broadband bridging or multi-layer substrate coupling extraction.
- **Technology optimization and broadband $\pi$-model ([2] Ashby et al., 1994; [3] Burghartz et al., 1996):** Improved spiral $Q$ via process/multilevel interconnect optimization; [2] introduced a bridging capacitance and substrate shunting/skin-effect refinements to broadband the $\pi$-model, though closed-form skin-effect formulas in [2] and [7] treated isolated conductors only and missed proximity effects.
- **Distributed and mirror-ground approximations ([4] Krafcsik & Dawson, 1986; [10] Pettenpaul et al., 1988):** Used mirror ground currents ([4]) or cascaded two-port lumped approximations ([10], GaAs up to 18 GHz) that neglect conductive multi-layer Si substrate coupling.
- **Foundational EM & substrate methods ([5] Grover, 1946; [6] Weeks et al., 1979; [8] Ramo et al., 1994; [9] Gharpurey & Meyer, 1996; [12] Garg & Bahl, 1979):** Provided GMD inductance formulas ([5]), rectangular-conductor sub-filament skin/proximity resistance/inductance ([6]), method of moments ([8]), surface multi-layer substrate Green function ([9]), and closed-form coupled-microstrip capacitance approximations ([12]).

## Category of work

Primary: `circuit-theory`  
Secondary: `measurement-characterization`  
Note: Quasi-static EM modeling ($Z_M, Z_C$), multi-layer substrate Green function extension, broadband lumped equivalent circuits, silicon $S$/$Y$-parameter verification, and ASITIC layout optimization for RF IC inductors and transformers.

## Method / approach

At RF IC frequencies (e.g., $\le 10\text{ GHz}$), typical spirals ($\sim 100\,\mu\text{m}$ scale) have negligible phase retardation, allowing decomposition into magnetostatic and electrostatic sub-problems:

1. **Magnetostatic impedance matrix $Z_M$:** Because metal conductor currents are orders of magnitude larger than displacement and conductive currents in the oxide and Si substrate (and backplane ground is $300\text{--}700\,\mu\text{m}$ away while high-frequency substrate currents are confined near the surface by skin effect), the magnetostatic calculation reduces to free space. Mutual and self-inductance are computed via the Geometric Mean Distance (GMD) approximation [5]. Each conductor is subdivided into parallel sub-conductors of constant current density [6] to capture both skin effect and proximity effect in tightly spaced turns, yielding a dense frequency-dependent matrix $Z_M$.
2. **Electrostatic impedance matrix $Z_C$:** Using the method of moments [8], each metal segment is subdivided into constant-charge sections. Extending Gharpurey & Meyer's surface multi-layer Green function [9] to arbitrary vertical locations inside the multi-layer substrate allows extraction of both metal-to-metal and metal-to-substrate capacitive and resistive impedances for arbitrary layer counts, doping profiles, and substrate-tap placements.
3. **Nodal network formulation and iterative two-port approximation:** Assuming $n$ series-connected segments (with parallel segments/multi-layer inductors handled via sub-segment subdivision), $2n$ nodal equations relate segment voltages $V_j$ and currents $I_j$:

$$\frac{V_j}{Z_{j0}^C} + \sum_{k \neq j} \frac{V_j}{Z_{jk}^C} - \sum_{k \neq j} \frac{V_k}{Z_{jk}^C} + I_j - I_{j-1} = 0 \qquad (1)$$

$$V_j - V_{j+1} = \sum_k Z_{jk}^M I_k \qquad (2)$$

Inverting (1)–(2) yields exact two-port $y$-parameters at each frequency. For speed, each segment can alternatively be reduced to a two-port by neglecting off-diagonal $Z_C$ terms and cascading $n$ two-ports [10], then iteratively refining segment currents via:

$$I_n = I - \sum_{i=1}^{n-1} \frac{V_i}{Z_{i0}^C} - \sum_{i=1}^{n-1} \sum_{j=n+1}^N \frac{V_i - V_j}{Z_{ij}^C} \qquad (3)$$

where $I$ is the total injected AC current, taking weighted sums of rows of $Z_M$.

4. **Lumped equivalent circuit models:** For SPICE time-domain simulation, single spirals use the broadband $\pi$-model (Fig. 5) with series $L, R$, non-physical optimization bridging capacitor $C_{BR}$, substrate oxide/junction capacitances $C_{S1}, C_{S2}$, substrate coupling resistor $R_C$, and substrate shunt networks $Z_{S1}, Z_{S2}$. Coupled 9-turn inductors (Fig. 6) extend this with mutual coupling $k_1$ (printed as $k_{1,}$ in Fig. 6), per-spiral bridging $C_1, C_2$, substrate branches $C_S, R_S$, inter-inductor substrate coupling $R_{S1,2}$, and ground-return/in-phase feedthrough resistor $R_G$ (essential to match low-frequency $s_{21}$). Planar transformers add an input-to-output oxide coupling capacitor $C$ and exhibit much larger $k$.
5. **Optimization (ASITIC):** ASITIC [11] takes target electrical specs ($L, R$, self-resonance) and optimizes geometry (spacing, width, area, topology) for metrics like $Q$ across a single device or full chip layout. It rapidly prunes the search space using closed-form $Z_C$ approximations [10], [12] and GMD $Z_M$, then runs the full multi-layer solver near the optimum.

## Experimental setup

- **Fabrication process:** Philips Qubic-2 BiCMOS process (Table I: $650\,\mu\text{m}$ substrate with $\rho = 15\,\Omega\text{-cm}, \varepsilon_r = 11.9$; $1\,\mu\text{m}$ conductive surface layer with $\rho = 0.075\,\Omega\text{-cm}, \varepsilon_r = 11.9$; Metal 1 thickness $1.0\,\mu\text{m}$; Metal 2 thickness $1.3\,\mu\text{m}$).
- **Test structures (all spirals wound on Metal 2 with Metal 1 underpass bridge and grounded substrate tap):**
  1. **Single square spirals:** 5-turn (5T) and 9-turn (9T) spirals, inner dimension $44\,\mu\text{m}$, metal width $7\,\mu\text{m}$, turn spacing $5\,\mu\text{m}$.
  2. **Coupled inductors:** Two symmetric 9-turn square spirals (same base geometry) separated by $100\,\mu\text{m}$ (other separations also tested).
  3. **Planar transformer:** Two interwound 5-turn square spirals, width $7\,\mu\text{m}$, spacing $12\,\mu\text{m}$, inner dimension $44\,\mu\text{m}$.
- **Measurement & de-embedding:** Two-port $S$-parameters measured from $100\text{ MHz}$ to $5\text{ GHz}$ via bonding pads. Open-circuit pad $y$-parameters were subtracted from measured spiral $y$-parameters. Because open-pad de-embedding fails to cancel substrate coupling *between pads and the inductor*, the authors simulated the exact de-embedding flow (inductor + pads minus open pads) to replicate and test pad-to-inductor substrate coupling extraction.

## Results summary

- **Single square spirals (Figs. 1–2):** Simulated and measured $y_{11}$ (magnitude and phase, $0.1\text{--}4.9\text{ GHz}$) agree closely for both 5T and 9T devices ($y_{12}$ showed no noticeable discrepancy). Extracted series inductance ($L_{5T} \approx 3\text{ nH}$, $L_{9T} \approx 12.5\text{ nH}$ at low frequency rising toward $\sim 26\text{ nH}$ near $3.5\text{ GHz}$) and effective series resistance ($R_{5T}$ nearly flat around $\sim 10\,\Omega$, $R_{9T}$ dropping from $>20\,\Omega$ to negative values above $\sim 3\text{ GHz}$ due to resonance/substrate phase effects) match measurements well, though $R_{9T}$ shows slight deviation near $2.5\text{--}3.7\text{ GHz}$ resonance. The 5T resistance profile is coupling-impedance dominated while 9T is low-substrate-impedance dominated.
- **Coupled 9T inductors (Fig. 3):** Measured vs. simulated $y_{11}$ and $y_{12}$ magnitudes ($10^{-4}$ to $1\text{ S}$) and phases ($-200^\circ$ to $+200^\circ$) match across $0.1\text{--}4.9\text{ GHz}$, including the sharp phase transition in $y_{12}$ around $1\text{--}1.3\text{ GHz}$ and slight magnitude discrepancy in $y_{12}$ around $1.3\text{--}3.7\text{ GHz}$.
- **Interwound 5T transformer (Fig. 4):** Measured and simulated $y_{11}$ and $y_{12}$ magnitudes and phases align closely across $0.1\text{--}4.9\text{ GHz}$, capturing both high magnetic coupling $k$ and inter-port substrate/oxide coupling.

## Contributions

- Formulates a general quasi-static 3D/multi-layer solver combining GMD/sub-filament magnetostatics ($Z_M$) with method-of-moments electrostatics ($Z_C$) using an extended Green function valid at arbitrary depth within a multi-layer conductive Si substrate.
- Accounts for skin effect, proximity effect (critical in tightly spaced high-$Q$ spirals), arbitrary substrate doping profiles, substrate-tap placement, and bond-pad-to-inductor substrate coupling.
- Validates the solver experimentally from $100\text{ MHz}$ to $5\text{ GHz}$ in Philips Qubic-2 BiCMOS across 5T/9T square spirals, $100\,\mu\text{m}$-spaced coupled 9T spirals, and an interwound 5T planar transformer.
- Provides broadband lumped equivalent circuits (Figs. 5–6) including $R_G$ and $R_{S1,2}$ for SPICE simulation of single spirals, coupled inductors, and transformers.
- Introduces the ASITIC CAD tool for two-stage fast optimization (closed-form/GMD coarse search followed by accurate solver refinement) at single-device and full-chip scales.

## Innovations

- Extends Gharpurey & Meyer's surface substrate Green function [9] to arbitrary interior positions of a multi-layer substrate so metal-to-metal and metal-to-substrate impedances can be extracted jointly in one MoM framework.
- *Analysis:* Explicitly models the imperfection of standard open-pad $Y$-parameter de-embedding (pad-to-spiral substrate coupling) inside the EM verification loop rather than treating de-embedded measurements as ideal isolated devices.
- *Analysis:* Replaces isolated-conductor closed-form skin-effect approximations with sub-conductor filamentation inside $Z_M$ coupled to a nodal $2n$ network and an iterative current-corrected two-port cascade (Eq. 3).
- *Analysis:* Introduces $R_G$ in the coupled-inductor/transformer lumped model (Fig. 6) specifically to capture low-frequency in-phase feedthrough observed in measured $s_{21}$.

## Limitations and future work

- Magnetostatic free-space assumption breaks down if substrate currents become comparable to metal spiral currents (where mirror-ground [4] or full-wave methods would be needed).
- Quasi-static assumption neglects time retardation; valid up to $\sim 10\text{ GHz}$ for $\sim 100\,\mu\text{m}$ spirals, limiting extension to much larger structures or millimeter-wave frequencies.
- Lumped bridging capacitance $C_{BR}$ (and $C_1, C_2$) is an optimization/fitting parameter rather than a direct physical capacitance.
- *Analysis:* Small discrepancies remain in $R_{9T}$ near resonance (Fig. 2, $2.5\text{--}3.7\text{ GHz}$) and coupled $y_{12}$ magnitude/phase above $1.3\text{ GHz}$ (Fig. 3); paper does not report quantitative error metrics (e.g., RMS % error), solver runtime, or extracted numerical values for the lumped circuit parameters of Figs. 5–6.
- *Analysis:* Process parameters in Table I print Metal 1/Metal 2 sheet resistances as `50Ω/sq` and `32 Ω/sq` (almost certainly a print typo missing the `m` prefix for $\text{m}\Omega/\text{sq}$ given $1.0\text{--}1.3\,\mu\text{m}$ metal thickness).

## Research opportunity

1. **Gap from prior art:** Earlier analytical models ([1], [2], [4], [7], [10]) either ignored conductive multi-layer Si substrates, treated skin effect in isolated traces without proximity coupling, or validated only against $Q$ and $y_{21}$. This work closes the quasi-static substrate and proximity-effect gap up to $5\text{ GHz}$.
2. **Gap from this paper:** The paper omits numerical extracted values for the lumped models (Figs. 5–6), omits solver runtime/memory benchmarks, tests only square/interwound Metal-2 spirals in one BiCMOS process up to $5\text{ GHz}$, and relies on a non-physical optimization parameter $C_{BR}$ plus free-space magnetostatics (ignoring substrate eddy currents).
3. **Concrete opportunities:**
   - *Analysis:* Quantify eddy-current breakdown in $Z_M$ at higher frequencies ($10\text{--}60\text{ GHz}$) and over low-resistivity epitaxial substrates ($0.075\,\Omega\text{-cm}$ surface layer in Table I), where substrate image/eddy currents shift effective $L$ and $R$ (later addressed in Niknejad & Meyer's follow-on MTT 2001 work).
   - *Analysis:* Benchmark ASITIC's iterative Eq. (3) two-port cascade vs. full $2n \times 2n$ inversion (Eqs. 1–2) and full-wave 3D FDTD/FEM (e.g., openEMS) on multi-layer patterned ground shields, octagonal/differential spirals, and stacked transformers.
   - *Analysis:* Automate physics-based $2\pi$ / lumped parameter extraction (extending Figs. 5–6 with frequency-dependent skin/substrate ladders) directly from multi-port $Y$-parameters without manual $C_{BR}$ curve-fitting.

## Pros and cons

### Pros

- Rigorous validation methodology: compares full complex two-port $y$-parameters ($y_{11}$ and $y_{12}$ magnitude and phase) rather than error-canceling $Q$ alone, and explicitly replicates open-pad de-embedding flaws in simulation.
- Physically sound decomposition ($Z_M$ with sub-filaments for proximity/skin effect + $Z_C$ with multi-layer substrate Green function) that handles arbitrary planar and multi-layer geometries, substrate taps, and inter-inductor coupling.
- Practical bridge from EM analysis to circuit design via SPICE-ready lumped models (Figs. 5–6) and the ASITIC two-stage optimizer.

### Cons

- *Analysis:* Provides zero quantitative accuracy tables, parameter-extraction tables for Figs. 5–6, or runtime/convergence numbers for ASITIC—only visual curve comparisons in Figs. 1–4.
- *Analysis:* Neglects magnetic eddy currents in the conductive substrate by treating $Z_M$ as free-space, which can degrade $L$/$R$ accuracy on heavily doped substrates or above $5\text{--}10\text{ GHz}$.
- *Analysis:* Experimental test matrix is narrow (4 structures on one Metal-2 BiCMOS stackup measured only to $5\text{ GHz}$), and Table I contains an apparent unit typo (`50Ω/sq` and `32 Ω/sq` instead of $\text{m}\Omega/\text{sq}$).

## Benchmarks and tables

### Table 1: Qubic 2 BiCMOS Process Parameters

Source page 2.  
Image: [table_01.png](./tables/table_01.png)  
Data: [table_01.csv](./tables/table_01.csv)

| Layer | $\rho$ ($\Omega$-cm) | $\varepsilon_r$ | thickness ($\mu$m) |
|---|---|---|---|
| Substrate | 15 | 11.9 | 650 |
| Surface of Sub. | .075 | 11.9 | 1 |
| Metal 1 | 50$\Omega$/sq | n.a. | 1.0 |
| Metal 2 | 32 $\Omega$/sq | n.a. | 1.3 |

*Note: Transcribed verbatim from Table I on page 2 (`50Ω/sq` and `32 Ω/sq` as printed; physically these correspond to $\text{m}\Omega/\text{/sq}$ for $1.0\text{--}1.3\,\mu\text{m}$ interconnect metal).*

## Figures

### Figure 1: Measured and simulated Y11 of square spirals.

![Figure 1](./figures/figure_01.png)

*Page 2. Interpretation: Measured vs. ASITIC-simulated $y_{11}$ magnitude (0.001–1 S) and phase ($-120^\circ$ to $+40^\circ$) from 0.1 to 4.9 GHz for 5-turn and 9-turn Metal-2 square spirals ($44\,\mu\text{m}$ inner dimension, $7\,\mu\text{m}$ width, $5\,\mu\text{m}$ spacing), showing close broadband agreement including the 9T self-resonance phase zero-crossing.*

### Figure 2: Effective series resistance and inductance of square spirals.

![Figure 2](./figures/figure_02.png)

*Page 2. Interpretation: Extracted effective series inductance ($L$, left axis in nH) and resistance ($R$, right axis in $\Omega$) from $y_{12}$ over 0.1–4.9 GHz for the 5T and 9T spirals, illustrating inductive peaking before resonance and contrasting coupling-dominated 5T resistance against substrate-impedance-dominated 9T resistance.*

### Figure 3: Measured and simulated y-parameters of coupled inductors.

![Figure 3](./figures/figure_03.png)

*Page 3. Interpretation: Measured and simulated magnitudes and phases of $y_{11}$ and $y_{12}$ (0.1–4.9 GHz) for two symmetric 9-turn square spirals placed $100\,\mu\text{m}$ apart, confirming accurate prediction of both magnetic and substrate coupling across the sharp $y_{12}$ phase reversal near 1.1–1.3 GHz.*

### Figure 4: Measured and simulated y-parameters of transformer.

![Figure 4](./figures/figure_04.png)

*Page 3. Interpretation: Measured and simulated magnitudes and phases of $y_{11}$ and $y_{12}$ (0.1–4.9 GHz) for a planar interwound 5-turn transformer ($7\,\mu\text{m}$ width, $12\,\mu\text{m}$ spacing, $44\,\mu\text{m}$ inner dimension), demonstrating strong inter-port coupling $k$ and accurate substrate/oxide parasitic modeling.*

### Figure 5: Lumped circuit model of spiral.

![Figure 5](./figures/figure_05.png)

*Page 3. Interpretation: Broadband lumped $\pi$-equivalent circuit for a single spiral inductor comprising series $L$ and $R$, optimization bridging capacitance $C_{BR}$, substrate oxide/junction capacitances $C_{S1}, C_{S2}$, substrate coupling resistor $R_C$, and shunt substrate impedance networks $Z_{S1}, Z_{S2}$.*

### Figure 6: Lumped circuit model of coupled inductors.

![Figure 6](./figures/figure_06.png)

*Page 4. Interpretation: Broadband lumped equivalent circuit for coupled 9T inductors (and, with an added input-to-output oxide capacitance $C$, planar transformers), featuring mutual coupling $k_1$, per-spiral bridging $C_1, C_2$, substrate branches $C_S, R_S$, inter-inductor substrate coupling $R_{S1,2}$, and low-frequency feedthrough ground resistor $R_G$.*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | ASITIC referenced at `http://www.eecs.berkeley.edu/~niknejad` (Ref. [11]; legacy URL, not bundled with paper) |
| Data | Not reported (raw measured $S$/$Y$-parameter Touchstone files and extracted lumped element values not provided) |
| Supplement | Not reported |

## References

1. N. M. Nguyen and R. G. Meyer, "Si IC-compatible inductors and LC passive filters," *IEEE J. Solid-State Circuits*, vol. 27, no. 10, pp. 1028-1031, Aug. 1990 DOI: not found `[error]`
2. K. B. Ashby, W. C. Finley, J. J. Bastek, S. Moinian, and I. A. Koullias, "High Q inductors for wireless applications in a complementary silicon bipolar process," in *Proc. Bipolar and BiCMOS Circuits and Technol. Meet.*, Minneapolis, MN, 1994, pp. 179-182 DOI: not found `[error]`
3. J. N. Burghartz, M. Soyuer, and K. Jenkins, "Microwave inductors and capacitors in standard multilevel interconnect silicon technology," *IEEE Trans. Microwave Theory Tech.*, vol. 44, no. 1, pp. 100-103, Jan. 1996 DOI: [10.1109/22.481391](https://doi.org/10.1109/22.481391) `[resolved]`
4. D. Krafcsik and D. Dawson, "A closed-form expression for representing the distributed nature of the spiral inductor," *Proc. IEEE-MTT Monolithic Circuits Symp. Dig.*, pp. 87-91, 1986 DOI: [10.1109/mcs.1986.1114485](https://doi.org/10.1109/mcs.1986.1114485) `[resolved]`
5. F. W. Grover, *Inductance Calculations*. Princeton, N.J.: Van Nostrand, 1946, reprinted by Dover Publications, New York, 1954 DOI: not found `[unresolved]`
6. W. T. Weeks, L. L. Wu, M. F. McAllister, and A. Singh, "Resistive and inductive skin effect in rectangular conductors," *IBM J. Res. Develop.*, vol. 23, pp. 652-660, Nov. 1979 DOI: not found `[error]`
7. J. R. Long and M. A. Copeland, "A 1.9 GHz low-voltage silicon bipolar receiver front-end for wireless personal communications systems," *IEEE J. Solid-State Circuits*, vol. 30, no. 12, Dec. 1995 DOI: [10.1109/4.482191](https://doi.org/10.1109/4.482191) `[resolved]`
8. S. Ramo, J. R. Whinnery, and T. Van Duzer, *Fields and Waves in Communication Electronics*, 3rd ed., John Wiley and Sons, Inc., 1994, pp. 324-330 DOI: not found `[error]`
9. R. Gharpurey and R. G. Meyer, "Analysis and simulation of substrate coupling in integrated circuits," *IEEE J. Solid-State Circuits*, vol. 31, no. 3, pp. 344-353, March 1996 DOI: not found `[error]`
10. E. Pettenpaul, H. Kapusta, A. Weisgerber, H. Mampe, J. Luginsland, and I. Wolff, "CAD models of lumped elements on GaAs up to 18 GHz," *IEEE Trans. Microwave Theory Tech.*, vol. 36, no. 2, pp. 294-304, Feb. 1988 DOI: not found `[error]`
11. ASITIC: Analysis of Si Inductors and Transformers for ICs, http://www.eecs.berkeley.edu/~niknejad DOI: not found `[unresolved]`
12. R. Garg and I. J. Bahl, "Characteristics of coupled microstriplines," *IEEE Trans. Microwave Theory Tech.*, vol. MTT-27, pp. 700-705, 1979 DOI: not found `[error]`
## Extraction notes

- Pass 0: scaffold; extract figures/tables; `audit_manifest.json` generated. Note: `paper.pdf` is a 4-page scanned IEEE CICC 1997 raster PDF with an OCR text layer (`raster_image_count: 1` per page); OCR missed the `Table I Qubic 2 BiCMOS Process Parameters` header text on page 2, leaving `audit_manifest.json` `table_caption_count: 0` and `tables_manifest.json: []`. Rendered `tables/table_01.png` and created `tables/table_01.csv` manually from page 2 visual inspection.
- Pass 1: initial draft (UTF-8) with all 19 sections, equations (1)–(3), Table I, Figures 1–6, and cleaned References [1]–[12].

### Pass 2 audit log:

- Page 1: fig_caps=[] table_caps=[] raster_imgs=[1]; Pass 2 — verified title, authors (Ali M. Niknejad, Robert G. Meyer), UC Berkeley affiliation, CICC 1997 session 16.3.1 / p. 375, Abstract, Introduction, and start of Description of Technique (magnetostatic GMD + sub-conductors for $Z_M$, electrostatic MoM + Green function for $Z_C$); Pass 3 — confirmed exact author spelling, IEEE catalog `0-7803-3669-0`, and technical claims against page 1 render.
- Page 2: fig_caps=[1, 2] table_caps=[Table I (OCR missed header)] raster_imgs=[1]; Pass 2 — added Table I (`Qubic 2 BiCMOS Process Parameters`), Equations (1)–(3), footnote 1 on parallel/multi-metal-layer segments, Measurement Results setup (Philips Qubic-2 BiCMOS, 100 MHz–5 GHz, open-pad de-embedding simulation), Fig. 1, and Fig. 2; Pass 3 — verified every cell of Table I against `tables/table_01.png`, fixed OCR `YIi` -> `Y11` in Fig. 1 caption and removed `- - - - - 16.3.2` noise from Fig. 2 caption, re-cropped Fig. 2 (`z_manual`) to right column only.
- Page 3: fig_caps=[3, 4, 5] table_caps=[] raster_imgs=[1]; Pass 2 — captured 5T/9T spiral dimensions ($44\,\mu\text{m}$ inner dim, $7\,\mu\text{m}$ width, $5\,\mu\text{m}$ spacing, Metal 1 bridge), footnotes 2–3, coupled 9T spirals ($100\,\mu\text{m}$ separation, Fig. 3), interwound 5T transformer ($7\,\mu\text{m}$ width, $12\,\mu\text{m}$ spacing, $44\,\mu\text{m}$ inner area, Fig. 4), and Lumped Equivalent Circuit Models section + Fig. 5; Pass 3 — verified Fig. 3 and Fig. 4 plots/captions visually, re-cropped Fig. 5 (`z_manual`) to exclude the three body prose paragraphs above the schematic.
- Page 4: fig_caps=[6] table_caps=[] raster_imgs=[1]; Pass 2 — captured Fig. 6 coupled-inductor/transformer lumped model description ($R_{S1,2}$, $R_G$, $C_S$, $R_S$, $k$, transformer $C$), Optimization (ASITIC), Conclusion, Acknowledgments (Philips, TI, ARO Grant DAAH04-93-G-0200), and all 12 References; Pass 3 — fixed OCR typos in References [1]–[12] (e.g., `Krafcsik`, `~niknejad`, Ref [2] `pp. 179-182`, `Solid-State`, `Microwave`) against `page_04.png` and verified Fig. 6 crop.

### Pass 3 accuracy audit:

- Verified: Title, author names/order, UC Berkeley affiliation, CICC 1997 venue/pages (`375-378`), paper DOI `10.1109/CICC.1997.606650` via Crossref; Equations (1)–(3) against `page_02.png`; all 4 rows of Table I against `tables/table_01.png` (`table_01.csv` matched 100%); all 6 figure captions and visual plots/schematics (`figure_01.png`–`figure_06.png`) against rendered pages `page_02.png`–`page_04.png`; all 12 bibliography entries cleaned against `page_04.png` and DOIs checked via `resolve_dois.py`.
- Corrected: Fig. 1 switched from clipped `e_near_caption_drawing` to full `a_column_vector`; Fig. 2 re-clipped as right-column `z_manual` (removing left-column equations, footnote 1, and `16.3.2` footer, and cleaning caption); Fig. 5 re-clipped as tight `z_manual` (removing three paragraphs of body text above the schematic); Table I `50Ω/sq` and `32 Ω/sq` transcribed verbatim with explanatory note on probable missing `m` prefix ($\text{m}\Omega/\text{sq}$); OCR errors fixed in Ref [2] page range placement, Ref [4] `Krafcsik`, Ref [11] `~niknejad`, and journal titles.

### Pass 3: Figure selection

Reviewed all candidates in `figures/candidates/` against rendered PDF pages (`page_02.png`–`page_04.png`) and confirmed via `select_figure.py`:

- Fig. 1: `a_column_vector` — includes full top Frequency axis, Mag/Phase axes, legend, and caption (`e_near_caption_drawing` clipped the top and right axes).
- Fig. 2: `z_manual` — manual right-column clip (`[314, 534, 575, 704]` with `--white-pad 12`) showing only the resistance/inductance plot and caption without left-column equations or `16.3.2` footer.
- Fig. 3: `a_column_vector` — clean left-column clip with full axes, legend, and caption.
- Fig. 4: `a_column_vector` — clean right-column clip with full axes, legend, and caption.
- Fig. 5: `z_manual` — manual bottom-right clip (`[315, 601, 560, 716]` with `--white-pad 12`) showing only the spiral lumped-model schematic and caption without preceding body paragraphs.
- Fig. 6: `a_column_vector` — clean top-left clip with full schematic, generous headroom, and caption.
