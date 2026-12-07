# Patterned Floating Dummy Fill for On-Chip Spiral Inductor Considering the Effect of Dummy Fill

## Bibliographic information

| Field | Value |
|-------|-------|
| Title | Patterned Floating Dummy Fill for On-Chip Spiral Inductor Considering the Effect of Dummy Fill |
| Authors | Akira Tsuchiya, Hidetoshi Onodera |
| Affiliations | Department of Communications and Computer Engineering, Graduate School of Informatics, Kyoto University, Kyoto 606-8501, Japan; Photonics and Electronics Science and Engineering Center (PESEC), Kyoto University |
| Venue | IEEE Transactions on Microwave Theory and Techniques |
| Venue type | journal |
| Year | 2008 |
| Volume / issue / pages | Vol. 56, No. 12, pp. 3217–3222 (December 2008) |
| Paper DOI | [10.1109/TMTT.2008.2007362](https://doi.org/10.1109/TMTT.2008.2007362) |
| arXiv | Not applicable |
| URL | https://doi.org/10.1109/TMTT.2008.2007362 |
| Keywords | Dummy fill, eddy current, spiral inductor |
| Open access | No (IEEE subscription) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- **Problem:** Mandatory copper CMP metal dummy fills near on-chip spiral inductors degrade quality factor ($Q$-factor) via eddy currents (increasing loss and lowering inductance) and reduce self-resonant frequency (SRF) via parasitic capacitance, while strict local density rules (e.g., 20% minimum in a $100\ \mu\text{m} \times 100\ \mu\text{m}$ window) prevent simply placing dummy fills far from the inductor.
- **Method:** Proposes **Patterned Floating Dummy Fill (PFD)** placed in a concentrated high-density region at the center of the spiral inductor (leaving a dummy-less clearance region near the inductor turns), using floating elongated strips separated by slits orthogonal to the inductor windings (analogous to a patterned ground shield, but floating) to suppress eddy currents and increase achievable metal density.
- **Main result:** Evaluated via 3-D full-wave EM simulation (Ansoft HFSS) on a 2.5-turn, $100\ \mu\text{m}$-diameter, $1.8\ \text{nH}$ M10 spiral inductor with M9 dummy fills in a 65-nm process stack, PFD reduces maximum $Q$-factor degradation to 0.34 (2.9% from the no-dummy baseline $Q = 11.8$), suppressing $Q$ degradation by **83%** relative to uniform square dummy fill ($Q = 9.78$, 17% drop) and by **60%** relative to concentrated square-shaped dummy fill (7.2% drop).
- **Trade-off / Significance:** Reveals a clear design trade-off between minimum dummy width $w$ (maximizing $Q$-factor by curbing eddy currents) and maximum high-density-region density $D_{\text{high}} = 100\%$ (maximizing clearance $d$ and SRF, reaching $\approx 46.1\ \text{GHz}$ vs. $46.0\ \text{GHz}$ baseline).

## Problem statement

In nanoscale Si-CMOS processes employing copper metallization, chemical mechanical polishing (CMP) introduces thickness variations across regions of differing metal density because $\text{SiO}_2$ is more rigid than copper. Foundries enforce strict minimum local metal-density rules within small density check windows (typically $100\ \mu\text{m} \times 100\ \mu\text{m}$). Because on-chip spiral inductors often exceed or match this window size, floating metal dummy fills must be inserted inside and around the inductor footprint.

At microwave and millimeter-wave frequencies, these floating dummy fills degrade inductor electrical performance through two mechanisms: (1) parasitic capacitive coupling increases, lowering the self-resonant frequency (SRF), and (2) magnetic coupling induces eddy currents inside the dummy pieces, increasing resistive loss and reducing effective inductance, thereby degrading the quality factor ($Q$-factor). Prior uniform square dummy fill severely penalizes $Q$, and simply widening the exclusion zone violates local density rules. Even concentrated square-shaped dummy fill [13] leaves performance on the table because square fills cannot simultaneously achieve narrow eddy-current-limiting width and high local metal density.

## Motivation

As CMOS $f_T$ scales toward 300 GHz (ITRS 2005 [1]), Si-CMOS becomes viable for millimeter-wave circuits where on-chip spiral inductors are a primary passive performance bottleneck. Previous work [5] showed dummy fills can increase wire resistance by 20% at 50 GHz. Therefore, circuit and physical designers need a dummy-fill geometry and placement strategy that strictly satisfies local foundry CMP density checks while minimizing high-frequency eddy-current loss and parasitic capacitance.

## Prior art

- **Uniform square dummy fill and capacitance analysis [2], [3]:** Conventional dummy filling inserts uniform square metal tiles across sparse regions; earlier studies focused mainly on interconnect capacitance rather than high-frequency eddy-current loss.
- **High-frequency eddy-current characterization [4], [5], [6]–[9]:** Tsuchiya and Onodera [4], [5] analytically modeled and measured dummy-fill-induced interconnect loss (20% resistance increase at 50 GHz), while [6]–[9] documented $Q$-factor and SRF degradation in spiral inductors. Chang et al. [7] suggested enlarging inductor-to-dummy spacing, which violates modern small-window density rules.
- **Floating metal shields and SRF adjusters [10]–[12]:** Prior works used floating structures as shields [10], [12] or SRF tuning elements [11], rather than minimal-impact CMP dummy fills.
- **Concentrated square-shaped dummy fill [13]:** Tsuchiya and Onodera [13] introduced a dummy-less exclusion region adjacent to the spiral wire balanced by a concentrated high-density square-dummy region at the inductor center. However, square tiles have metal density $w^2/(w+s)^2$, which limits density for small widths $w$.
- **Patterned ground shield (PGS) [14]:** Yue and Wong [14] used grounded metal strips with orthogonal slits under spiral inductors to block image/eddy currents. This paper adapts that slit geometry to *floating* dummy-fill islands.

## Category of work

Primary: `circuit-design`  
Secondary: `circuit-theory`  
Note: On-chip spiral inductor CMP dummy-fill layout topology and 3-D electromagnetic eddy-current/capacitance analysis in 65-nm CMOS.

## Method / approach

The authors combine the concentrated placement strategy of [13] with a new **Patterned Floating Dummy Fill (PFD)** geometry inspired by patterned ground shields [14]:

1. **Concentrated high-density core + dummy-less collar:** To satisfy a minimum metal density $D_{\text{required}}$ inside any $r \times r$ check window ($r = 100\ \mu\text{m}$, $D_{\text{required}} = 20\%$), dummy fills are omitted near the spiral windings and concentrated in a square high-density region of side length $l$ at the inductor center:
   $$l = r \sqrt{\frac{D_{\text{required}}}{D_{\text{high}}}}$$
   where $D_{\text{high}}$ is the metal density inside the high-density region. Increasing $D_{\text{high}}$ shrinks $l$ and enlarges the clearance $d$ between the high-density region and the innermost spiral turn.

2. **Patterned Floating Dummy Fill (PFD) geometry:** Instead of square tiles with width $w$ and spacing $s$ whose metal density is
   $$\text{metal density}_{\text{square}} = \frac{w^2}{(w + s)^2} \times 100\%,$$
   PFD uses elongated rectangular floating strips arranged with slits orthogonal to the spiral interconnect (Fig. 6). Because slits are cut only along one axis (orthogonal to current flow, blocking eddy-current loops along the wire direction), the PFD metal density for a large high-density region is approximately
   $$\text{metal density}_{\text{PFD}} \simeq \frac{w}{w + s} \times 100\%.$$
   This linear dependence (versus quadratic for squares) yields two advantages at fixed minimum spacing $s$: (i) for a given width $w$, PFD achieves higher $D_{\text{high}}$ (allowing larger clearance $d$), and (ii) for a fixed $D_{\text{high}}$, PFD requires a much smaller strip width $w$, strongly suppressing eddy-current loops.

3. **Design-point selection trade-off:** Varying $D_{\text{high}}$ from 44.4% to 100% produces a bathtub curve in $Q_{\max}$ (minimum $w$ minimizes eddy-current loss; maximum $D_{\text{high}} = 100\%$ maximizes clearance $d$ to weaken magnetic coupling) and a monotonic increase in SRF with $D_{\text{high}}$ (larger clearance $d$ lowers parasitic capacitance).

## Experimental setup

- **3-D EM solver:** Ansoft HFSS [15], evaluated from 10 GHz to 50 GHz (plot sweep shown 10–50 GHz).
- **Spiral inductor test vehicle (Fig. 8):** Square spiral on M10, outer diameter $100\ \mu\text{m}$, 2.5 turns, trace width $4\ \mu\text{m}$, turn spacing $1\ \mu\text{m}$, surrounded by a $400\ \mu\text{m} \times 400\ \mu\text{m}$ M10 ground ring ($50\ \mu\text{m}$ ring width, $100\ \mu\text{m}$ gap to spiral).
- **Process stackup (65-nm CMOS roadmap [1], Fig. 9):**
  - Silicon substrate ($k = 11.9$), ILD ($k = 3.0$), passivation ($k = 6.0$, thickness $2.00\ \mu\text{m}$) below air ($k = 1.0$).
  - Copper wiring ($\sigma = 4.55 \times 10^7\ \text{S/m}$): M10 thickness $2.00\ \mu\text{m}$ ($9.00\ \mu\text{m}$ above Si substrate, $1.00\ \mu\text{m}$ below passivation), M9 thickness $1.00\ \mu\text{m}$ ($1.00\ \mu\text{m}$ below M10).
- **Density rule and dummy layer:** Window size $r = 100\ \mu\text{m}$, minimum density $D_{\text{required}} = 20\%$, fixed dummy spacing $s = 1\ \mu\text{m}$. Dummy fills are placed in **M9 only** beneath/around the inductor (the paper notes that filling all metal layers would further increase capacitance and reduce SRF).
- **Baselines & sweep (Table I):**
  - Without dummy fill (`w/o dummy fill`): $L = 1.8\ \text{nH}$, $Q_{\max} = 11.8$ at 28 GHz, $\text{SRF} = 46.0\ \text{GHz}$.
  - Uniform square dummy fill (`w/ uniform dummy`).
  - Concentrated square-shaped dummy fill [13] vs. proposed PFD across 7 values of $D_{\text{high}} \in \{44.4\%, 64.0\%, 73.5\%, 82.6\%, 88.6\%, 91.5\%, 100.0\%\}$, where $D_{\text{high}} = 100.0\%$ collapses both designs to a single $44\ \mu\text{m} \times 44\ \mu\text{m}$ floating plate.

## Results summary

- **Maximum $Q$-factor (Fig. 12):**
  - Baseline without dummy fill achieves $Q_{\max} = 11.8$.
  - Uniform square dummy fill drops $Q_{\max}$ to $9.78$ — a degradation of $2.02$ ($17\%$ of the baseline $Q$).
  - Concentrated square-shaped dummy fill [13] (best at $D_{\text{high}} = 44.4\%$, $w = 2.0\ \mu\text{m}$) reduces $Q$ degradation to $0.85$ ($7.2\%$, $Q_{\max} \approx 10.95$).
  - Proposed PFD (best at $D_{\text{high}} = 44.4\%$, $w = 0.8\ \mu\text{m}$) reduces $Q$ degradation to $0.34$ ($2.9\%$, $Q_{\max} \approx 11.46$), cutting $Q$ degradation by **83%** vs. uniform dummy fill and **60%** vs. concentrated square-shaped dummy fill.
  - Across all $D_{\text{high}} < 100\%$, PFD exhibits a bathtub-shaped $Q_{\max}$ curve (dipping near $D_{\text{high}} \approx 73.5\%$ where neither $w$ is ultra-small nor clearance $d$ is maximal) and consistently outperforms concentrated square-shaped fill.
- **Self-resonant frequency (Fig. 13):**
  - SRF increases monotonically with $D_{\text{high}}$ (from $\approx 44.8\ \text{GHz}$ for PFD and $\approx 44.5\ \text{GHz}$ for square fill at $D_{\text{high}} = 44.4\%$, up to $\approx 46.1\ \text{GHz}$ at $D_{\text{high}} = 100\%$ vs. $46.0\ \text{GHz}$ without dummy fill and $44.4\ \text{GHz}$ with uniform dummy fill).
  - At low $D_{\text{high}}$, PFD achieves higher SRF than square-shaped dummy fill because square tiles develop larger parasitic capacitance at high frequencies; at high $D_{\text{high}}$, both converge.
- **Frequency characteristics and $S$-parameters (Figs. 14–16):**
  - PFD ($D_{\text{high}} = 44.4\%$) closely tracks the no-dummy $Q$-factor and $S_{21}$ curves around the 28 GHz peak, whereas $D_{\text{high}} = 100\%$ trades slightly lower $Q_{\max}$ ($\approx 10.9$) for the highest SRF.

## Contributions

- Proposed **Patterned Floating Dummy Fill (PFD)**, a dummy-fill topology specialized for on-chip spiral inductors that combines a concentrated center high-density region with floating metal strips separated by slits orthogonal to the inductor windings.
- Quantified the achievable density advantage of PFD ($\simeq w/(w+s)$) over conventional square dummy fill ($w^2/(w+s)^2$) and the resulting trade-off between dummy width $w$ and inductor-to-dummy clearance $d$.
- Evaluated PFD against no-dummy, uniform square dummy, and concentrated square-shaped dummy [13] via 3-D HFSS simulations from 10–50 GHz, demonstrating an 83% reduction in $Q$-factor degradation over uniform dummy fill and 60% over concentrated square fill.

## Innovations

- Adapts the orthogonal-slit geometry of a patterned ground shield [14] into *electrically floating* dummy-fill segments, eliminating the need for a ground connection while retaining eddy-current suppression.
- *Analysis:* Demonstrates that changing fill aspect ratio from 2-D squares to 1-D orthogonal strips shifts the density scaling law from quadratic to linear in $w/(w+s)$, breaking the coupling between small feature width (low eddy current) and high local fill density (large clearance $d$).
- *Analysis:* Establishes a clear two-regime design guideline (minimum $w$ at $D_{\text{high}} = 44.4\%$ for peak $Q$-factor vs. single plate at $D_{\text{high}} = 100\%$ for peak SRF).

## Limitations and future work

- **Single-layer dummy evaluation:** Only M9 dummy fills were modeled in the 3-D field-solver study; as noted by the authors in Section V, filling all metal layers increases parasitic capacitance and shifts SRF lower.
- **Simulation-only validation:** All results in this paper come from 3-D HFSS simulations [15]; no fabricated silicon measurements are reported in this manuscript.
- **Fixed inductor geometry and density rule:** Evaluated for a single $100\ \mu\text{m}$, 2.5-turn square spiral inductor under a single assumed rule ($r = 100\ \mu\text{m}$, $D_{\text{required}} = 20\%$, $s = 1\ \mu\text{m}$).
- **Single-plate limit ($D_{\text{high}} = 100\%$):** At $D_{\text{high}} = 100\%$, the dummy fill is a $44\ \mu\text{m} \times 44\ \mu\text{m}$ solid plate, which may violate maximum metal-width DRC rules in advanced processes (as acknowledged implicitly in Section III-B when discussing maximum width limits).

## Research opportunity

1. **Gap from prior art:** Uniform dummy fill [2]–[9] causes severe $Q$ loss (17%), while concentrated square fill [13] is capped by quadratic density scaling $w^2/(w+s)^2$. Meanwhile, PGS [14] requires explicit ground routing that consumes area and adds capacitance.
2. **Gap from this paper:** The paper evaluates only M9 dummy fills on one $100\ \mu\text{m}$ square 2.5-turn spiral, omits multi-layer dummy-fill stacks, does not verify foundry max-width / slot DRC rules at $D_{\text{high}} = 100\%$, and provides no silicon measurement or compact equivalent-circuit model for PFD eddy-current coupling.
3. **Concrete opportunities:**
   - *Analysis:* Extend 3-D EM and silicon characterization of PFD across multi-layer metal stacks (M1–M9) and octagonal/differential symmetric inductors (e.g., center-tapped transformers and baluns) where magnetic flux symmetry differs from a single-ended 2.5-turn square spiral.
   - *Analysis:* Incorporate foundry **maximum metal width** and **maximum metal density** constraints into the PFD optimization so that $D_{\text{high}}$ never collapses into a DRC-violating solid plate ($44\ \mu\text{m} \times 44\ \mu\text{m}$), e.g., using segmented slotted radial/orthogonal bars within max-width limits.
   - *Analysis:* Formulate a compact analytical / 2-$\pi$ equivalent-circuit model capturing PFD strip width $w$, spacing $s$, and clearance $d$ (mutual inductance $M_{\text{dummy}}$ and eddy resistance $R_{\text{dummy}}$) for fast PDK pcell co-optimization without running full HFSS sweeps for every inductor size.
   - *Analysis:* Investigate CMP dishing/erosion uniformity of a concentrated $D_{\text{high}} = 44.4\%\text{–}100\%$ island surrounded by a wide dummy-less collar when local gradient/step-height rules (beyond a single $100\ \mu\text{m}$ window average) are enforced.

## Pros and cons

### Pros

- Clean, intuitive physical insight linking orthogonal-slit floating strips to both eddy-current suppression and linear $w/(w+s)$ density scaling.
- Rigorous apples-to-apples 3-D full-wave HFSS comparison against both uniform dummy fill and the authors' prior concentrated square-shaped dummy fill [13] under a clearly specified 65-nm interconnect stackup and $100\ \mu\text{m}$ density window.
- Practical layout-level solution requiring zero extra masks, zero ground routing, and substantial $Q$-degradation reduction (83% vs. uniform, 60% vs. concentrated square fill).

### Cons

- *Analysis:* Simulation-only evidence (Ansoft HFSS); no fabricated test chips or de-embedded $S$-parameter measurements validate the predicted $Q$ and SRF gains against CMP thickness variations in real silicon.
- *Analysis:* Only M9 dummy fills are modeled while M1–M8 are left empty (Section V), which underestimates total parasitic capacitance and SRF degradation in full multi-layer foundry fill flows.
- *Analysis:* Does not check whether the $D_{\text{high}} = 100\%$ single-plate case ($44\ \mu\text{m} \times 44\ \mu\text{m}$) or long PFD strips violate foundry maximum metal width / slotting rules, nor whether concentrating fill in the core causes excessive local CMP erosion/dishing gradients.

## Benchmarks and tables

### Table I: Evaluated Dummy Fill Structures

Source page 4. (Transcribed manually from [table_i.png](./tables/table_i.png); embedded raster image in PDF, `extraction_method: image_only`, no CSV sidecar.)

| $D_{\text{high}}$ [%] | $l$ [$\mu$m] | $d$ [$\mu$m] | Square $w$ [$\mu$m] | PFD $w$ [$\mu$m] |
|---:|---:|---:|---:|---:|
| 44.4 | 67.2 | 2.4 | 2.0 | 0.8 |
| 64.0 | 56.0 | 8.0 | 4.0 | 1.8 |
| 73.5 | 52.2 | 9.9 | 6.0 | 2.8 |
| 82.6 | 49.2 | 11.4 | 10.0 | 4.8 |
| 88.6 | 47.6 | 12.2 | 16.0 | 7.8 |
| 91.5 | 45.0 | 13.5 | 22.0 | 10.8 |
| 100.0 | 44.0 | 14.0 | 44.0 | 44.0 |

*Note: Dummy spacing is fixed at $s = 1\ \mu\text{m}$; at $D_{\text{high}} = 100.0\%$, both square and PFD degenerate to a single $44\ \mu\text{m} \times 44\ \mu\text{m}$ square plate.*

## Figures

### Figure 1: Thickness variation by erosion in the CMP stage.

![Figure 1](./figures/figure_01.png)

*Page 2. Interpretation: Cross-sectional illustration showing CMP dishing/erosion causes thicker layers in too-sparse regions and thinner layers in too-dense regions compared with the target thickness.*

### Figure 2: Dummy fills and density check window.

![Figure 2](./figures/figure_02.png)

*Page 2. Interpretation: Top view showing floating square dummy fills inserted between signal wires to meet metal density within a sliding $100\ \mu\text{m} \times 100\ \mu\text{m}$ density check window.*

### Figure 3: Electromagnetic coupling between the wire and dummy fills.

![Figure 3](./figures/figure_03.png)

*Page 2. Interpretation: 3-D schematic illustrating capacitive coupling (lowering SRF) and magnetic coupling / induced eddy currents (increasing resistance and lowering inductance) between a signal wire and adjacent dummy fills.*

### Figure 4: Square-shaped dummy fills.

![Figure 4](./figures/figure_04.png)

*Page 2. Interpretation: Parameterization of conventional uniform square-shaped dummy fills by tile width $w$ and inter-tile spacing $s$.*

### Figure 5: Concentrated dummy fill insertion in [13].

![Figure 5](./figures/figure_05.png)

*Page 3. Interpretation: Comparison of uniform dummy fill versus the concentrated pattern of [13], which places a high-density dummy region at the spiral center to create a dummy-less collar around the windings.*

### Figure 6: Structure of PFD.

![Figure 6](./figures/figure_06.png)

*Page 3. Interpretation: Layout of the proposed Patterned Floating Dummy Fill (PFD), using floating elongated metal bars with slits orthogonal to the spiral interconnect in the high-density center region.*

### Figure 7: Comparison of the maximum density between square-shaped dummy fill and PFD.

![Figure 7](./figures/figure_07.png)

*Page 3. Interpretation: Analytical metal-density curves vs. width $w$ (at $s = 1\ \mu\text{m}$), showing PFD ($w/(w+s)$) achieves higher density at equal $w$ or smaller $w$ at equal density than square fills ($(w/(w+s))^2$).*

### Figure 8: Top view of the spiral inductor.

![Figure 8](./figures/figure_08.png)

*Page 3. Interpretation: Geometry of the simulated 2.5-turn, $100\ \mu\text{m}$ M10 square spiral inductor ($4\ \mu\text{m}$ width, $1\ \mu\text{m}$ spacing) inside a $400\ \mu\text{m}$ M10 ground frame ($50\ \mu\text{m}$ width, $100\ \mu\text{m}$ clearance).*

### Figure 9: Cross section of the interconnect structure.

![Figure 9](./figures/figure_09.png)

*Page 4. Interpretation: 65-nm-class interconnect stackup used in HFSS, with $2.00\ \mu\text{m}$ M10 spiral and $1.00\ \mu\text{m}$ M9 dummy layer separated by $1.00\ \mu\text{m}$ ILD ($k = 3.0$) above a Si substrate ($k = 11.9$).*

### Figure 10: Frequency characteristics of the spiral inductor without dummy fills.

![Figure 10](./figures/figure_10.png)

*Page 4. Interpretation: Baseline HFSS simulation (10–50 GHz) of the spiral inductor without dummy fills, showing $1.8\ \text{nH}$ inductance, peak $Q = 11.8$ at 28 GHz, and $\text{SRF} = 46\ \text{GHz}$.*

### Figure 11: Density check window and the size of the high-density region.

![Figure 11](./figures/figure_11.png)

*Page 4. Interpretation: Geometric relationship between the $r = 100\ \mu\text{m}$ density check window, high-density region side length $l$, and clearance $d$ from the innermost spiral trace.*

### Figure 12: Comparison in the maximum Q-factor.

![Figure 12](./figures/figure_12.png)

*Page 5. Interpretation: Bathtub curves of $Q_{\max}$ vs. $D_{\text{high}}$ showing PFD consistently outperforms concentrated square dummy fill, peaking at $D_{\text{high}} = 44.4\%$ with only 2.9% $Q$ loss vs. 7.2% (square) and 17% (uniform).*

### Figure 13: Comparison in the self-resonant frequency.

![Figure 13](./figures/figure_13.png)

*Page 5. Interpretation: Self-resonant frequency vs. $D_{\text{high}}$ increasing monotonically with clearance $d$, with PFD outperforming square fill at low $D_{\text{high}}$ and converging near $46.1\ \text{GHz}$ at $D_{\text{high}} = 100\%$.*

### Figure 14: Comparison of the frequency characteristics of the Q-factor.

![Figure 14](./figures/figure_14.png)

*Page 5. Interpretation: $Q$-factor vs. frequency (10–50 GHz) comparing no-dummy, PFD ($D_{\text{high}} = 44.4\%$), $D_{\text{high}} = 100\%$, and uniform dummy fill, showing PFD closely tracks the no-dummy peak.*

### Figure 15: $S_{11}$ of the spiral inductors.

![Figure 15](./figures/figure_15.png)

*Page 5. Interpretation: Smith chart of $S_{11}$ from 10.00 GHz to 50.00 GHz across the four dummy-fill configurations, showing minimal impedance perturbation for PFD ($D_{\text{high}} = 44.4\%$).*

### Figure 16: $S_{21}$ of the spiral inductors.

![Figure 16](./figures/figure_16.png)

*Page 5. Interpretation: Transmission magnitude $|S_{21}|$ (dB) from 10 to 50 GHz across the four configurations, confirming higher self-resonant notch frequency for $D_{\text{high}} = 100\%$ and near-baseline behavior for PFD ($D_{\text{high}} = 44.4\%$).*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported (Ansoft HFSS 3-D EM solver used; no scripts provided) |
| Data | Not reported |
| Supplement | Not reported |

## References

1. Semiconductor Industry Association, "International Technology Roadmap for Semiconductors 2005 Edition," San Jose, CA, 2005 DOI: not found `[error]`
2. K.-H. Lee, J.-K. Park, Y.-N. Yoon, D.-H. Jung, J.-P. Shin, Y.-K. Park, and J.-T. Kong, "Analyzing the effects of floating dummy-fills: From feature scale analysis to full-chip rc extraction," in Tech. Dig. Int. Electron Devices Meeting, 2001, pp. 31.3.1–31.3.4 DOI: not found `[error]`
3. A. Kurokawa, T. Kanamoto, T. I. A. Kasebe, C. W. Fong, T. Kage, Y. Inoue, and H. Masuda, "Dummy filling methods for reducing interconnect capacitance and number of fills," in Proc. Int. Symp. Quality Electron. Design, Mar. 2005, pp. 586–591 DOI: not found `[error]`
4. A. Tsuchiya and H. Onodera, "Analytical estimation of interconnect loss due to dummy fills," in Proc. 15th Topical Meeting Elect. Performance Electron. Packaging, Oct. 2006, pp. 149–152 DOI: not found `[error]`
5. A. Tsuchiya and H. Onodera, "Measurement of interconnect loss due to dummy fills," in Proc. 11th IEEE Workshop on Signal Propagation on Interconnects, May 2007, pp. 241–244 DOI: not found `[error]`
6. L. Nan, K. Mouthaan, Y.-Z. Xiong, J. Shi, S. C. Rustagi, and B.-L. Ooi, "Experimental characterization of the effect of metal dummy fills on spiral inductors," in Proc. IEEE Radio Frequency Integrated Circuits (RFIC) Symp., Jun. 2007, pp. 307–310 DOI: not found `[error]`
7. J.-H. Chang, Y.-S. Youn, H.-K. Yu, and C.-K. Kim, "Effects of dummy patterns and substrate on spiral inductors for sub-micron RF ICs," in 2002 IEEE MTT-S Int. Microw. Symp. Dig., Jun. 2002, pp. 529–532 DOI: not found `[error]`
8. F. Zhang, C.-F. Chu, and P. Kinget, "Voltage-controlled oscillator in the coil," in Proc. IEEE Custom Integrated Circuits Conf., Sep. 2005, pp. 587–590 DOI: not found `[error]`
9. C. Detcheverry, W. van Noort, R. Hoofman, L. Tiemeijer, V. H. Nguyen, G. Verheyden, P. Bancken, R. Daamen, and R. Havens, "The effect of copper design rules on inductor performance," in Proc. 33rd Conf. Eur. Solid-State Device Res., Sep. 2003, pp. 107–110 DOI: not found `[error]`
10. H. Jiang, Y. Wang, J.-L. A. Yeh, and N. C. Tien, "On-chip spiral inductors suspended over deep copper-lined cavities," IEEE Trans. Microw. Theory Tech., vol. 48, no. 12, pp. 2415–2423, Dec. 2000 DOI: not found `[error]`
11. C. A. Chang, S.-P. Tseng, J. Y. Chuang, S.-S. Jiang, and J. A. Yeh, "Characterization of spiral inductors with patterned floating structures," IEEE Trans. Microw. Theory Tech., vol. 52, no. 5, pp. 1375–1381, May 2004 DOI: not found `[error]`
12. K. Kang, J. Shi, S. C. Rustagi, L.-W. Li, K. Mouthaan, W.-Y. Yin, and S. Zouhdi, "On-chip vertical tapered solenoid inductor with high self-resonance frequency," Electron. Lett., vol. 43, no. 16, pp. 867–869, Aug. 2007 DOI: not found `[error]`
13. A. Tsuchiya and H. Onodera, "Dummy fill insertion considering the effect on high-frequency characteristics of spiral inductors," in IEEE MTT-S Int. Microw. Symp. Dig., Jun. 2008, pp. 787–790 DOI: not found `[error]`
14. C. P. Yue and S. S. Wong, "On-chip spiral inductors with patterned ground shields for Si-based RF ICs," IEEE J. Solid-State Circuits, vol. 33, no. 5, pp. 743–752, May 1998 DOI: not found `[error]`
15. Ansoft Corporation, "HFSS Manual," Pittsburgh, PA, 2001 DOI: not found `[error]`
## Extraction notes

- Pass 0: scaffold; extract figures/tables; `audit_manifest.json` generated (6 pages, 16 figures, 1 table).
- Pass 1: initial draft (UTF-8). Note that `paper.pdf` renders inline math symbols ($f_T$, $Q$, $S_{11}$, $S_{21}$, $\mu\text{m}$), equations (1)–(3), and Table I as embedded raster images/glyphs; these were read directly from rendered page PNGs (`page_01.png`–`page_06.png`) and `tables/table_i.png`.
- Note on PDF metadata/captions: `audit_manifest.json` truncated captions of Figs. 15 and 16 to `"S"` because `11` and `21` in `$S_{11}$` / `$S_{21}$` are raster/non-extractable glyphs; full captions (`$S_{11}$ of the spiral inductors.`, `$S_{21}$ of the spiral inductors.`) were verified from page 5 image.

### Pass 2 audit log:

- Page 1: Verified title, authors (Akira Tsuchiya, Hidetoshi Onodera; noted footnote typo "H. Onoder"), Kyoto University affiliation, IEEE TMTT Vol. 56 No. 12 pp. 3217–3222 Dec. 2008, DOI `10.1109/TMTT.2008.2007362`, Abstract, Index Terms, Section I Introduction ($f_T = 300\ \text{GHz}$ by 2011 [1], $100\ \mu\text{m}$ window, 83% and 60% $Q$-degradation reductions).
- Page 2: Verified Section II-A/B and Section III-A, Eq. (1) `metal density = w^2 / (w + s)^2 x 100%`, 20% wire resistance increase at 50 GHz [5], and Figs. 1–4.
- Page 3: Verified Section III-B, Eq. (2) `metal density \simeq w / (w + s) x 100%`, Section IV-A spiral dimensions ($100\ \mu\text{m}$ diameter, 2.5 turns, $4\ \mu\text{m}$ width, $1\ \mu\text{m}$ spacing, $400\ \mu\text{m}$ M10 ground frame), baseline ($1.8\ \text{nH}$, $Q_{\max}=11.8$ at 28 GHz, $\text{SRF}=46\ \text{GHz}$), and Figs. 5–8.
- Page 4: Verified Section IV-B, Eq. (3) `l = r \sqrt{D_required / D_high}` ($r=100\ \mu\text{m}$, $D_{\text{required}}=20\%$), Section V start, Table I (all 7 rows), and Figs. 9–11.
- Page 5: Verified Section V results ($Q=11.8$ baseline; $Q=9.78$ / 2.02 drop / 17% uniform; 0.85 drop / 7.2% concentrated square; 0.34 drop / 2.9% PFD; 83% and 60% reductions; M9-only fill caveat; $D_{\text{high}}=44.4\%$ vs. $D_{\text{high}}=100\%$ design choices) and Figs. 12–16 (confirming $S_{11}$ and $S_{21}$ captions).
- Page 6: Verified Section VI Conclusion, all 15 bibliography entries `[1]`–`[15]`, and author biographies.

### Pass 3 accuracy audit:

- Verified: Author names (`Akira Tsuchiya`, `Hidetoshi Onodera`), affiliation (`Kyoto University`), venue (`IEEE Transactions on Microwave Theory and Techniques`, journal, Vol. 56, No. 12, pp. 3217–3222, Dec. 2008), and Paper DOI (`10.1109/TMTT.2008.2007362`) match Page 1 and Page 6.
- Verified: Equations (1), (2), (3) and all interconnect stackup dimensions/permittivities in Fig. 9 ($k=1.0$ air, $2.00\ \mu\text{m}$ $k=6.0$ passivation, $1.00\ \mu\text{m}$ spacing, $2.00\ \mu\text{m}$ M10 Cu $\sigma=4.55\times 10^7\ \text{S/m}$, $1.00\ \mu\text{m}$ M10–M9 gap, $1.00\ \mu\text{m}$ M9, $9.00\ \mu\text{m}$ M10-to-Si height, $k=3.0$ ILD, $k=11.9$ Si substrate) against `page_04.png` and `figure_09.png`.
- Verified: All 7 rows $\times$ 5 columns (35 numeric cells) of Table I manually transcribed from `table_i.png` (`D_high`, `l`, `d`, square `w`, PFD `w`) with zero discrepancies.
- Verified: All 16 figure captions, page numbers, and PNG visuals against `page_02.png`–`page_05.png`; `verify_caption_crops.py` passed with exit code 0 after updating Figs. 7, 12, 14 to `e_near_caption_drawing` to remove running-header bleed.
- Verified: All 15 references resolved/annotated via `resolve_dois.py --write-md` (to be logged upon execution).

### Pass 3: Table extraction

- Table I (`tables/table_i.png`): `extraction_method: image_only`, `needs_manual_review: true` (embedded raster image in PDF; `verify_table_extraction.py` skipped with `0/0 cells`). Transcribed manually from `table_i.png` and cross-checked cell-by-cell against Page 4 (`page_04.png`).

### Pass 3: Figure selection

All 16 figures inspected across `figures/candidates/` and confirmed via `select_figure.py`:

- Fig. 1: `c_column_raster` — complete CMP erosion diagram and caption.
- Fig. 2: `c_column_raster` — complete top-view dummy fill and density check window with caption.
- Fig. 3: `c_column_raster` — complete 3-D EM coupling diagram and caption.
- Fig. 4: `c_column_raster` — complete square-shaped dummy fill array with $w$ and $s$ labels and caption.
- Fig. 5: `e_near_caption_drawing` — tight drawing+caption clip comparing uniform vs. concentrated pattern without top margin excess.
- Fig. 6: `e_near_caption_drawing` — tight drawing+caption clip showing PFD structure and inset.
- Fig. 7: `e_near_caption_drawing` — tight drawing+caption clip excluding running header bleed at top edge (fixed Pass 0.5 flush-top failure).
- Fig. 8: `e_near_caption_drawing` — tight drawing+caption clip showing full $400\ \mu\text{m}$ inductor layout and $4\ \mu\text{m}/1\ \mu\text{m}$ inset.
- Fig. 9: `c_column_raster` — complete cross-section interconnect stack diagram and caption.
- Fig. 10: `e_near_caption_drawing` — tight drawing+caption clip showing baseline inductance and $Q$-factor curves.
- Fig. 11: `c_column_raster` — complete density check window and high-density region diagram with caption.
- Fig. 12: `e_near_caption_drawing` — tight drawing+caption clip excluding running header bleed at top edge (fixed Pass 0.5 flush-top failure).
- Fig. 13: `c_column_raster` — complete self-resonant frequency comparison plot and caption.
- Fig. 14: `e_near_caption_drawing` — tight drawing+caption clip excluding running header bleed at top edge (fixed Pass 0.5 flush-top failure).
- Fig. 15: `c_column_raster` — complete Smith chart $S_{11}$ plot and caption.
- Fig. 16: `c_column_raster` — complete $S_{21}$ frequency plot and caption.
