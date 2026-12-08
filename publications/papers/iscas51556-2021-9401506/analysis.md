# A Highly Configurable and Extensible Spiral Capacitor Design for High Density or High Precision Applications

## Bibliographic information

| Field | Value |
|-------|-------|
| Authors | Jiajie Huang, Lulu Wang, Yewangqing Lu, Ting Zhou, Zhiwen Gu, Mingyi Chen, Yongfu Li* |
| Affiliations | Department of Micro-Nano Electronics and MoE Key Lab of Artificial Intelligence, Shanghai Jiao Tong University, China (`yongfu.li@sjtu.edu.cn`) |
| Venue | 2021 IEEE International Symposium on Circuits and Systems (ISCAS) |
| Venue type | conference |
| Year | 2021 |
| Volume / issue / pages | 5 pages (IEEE Xplore document 9401506; ISBN 978-1-7281-9201-7) |
| Paper DOI | [10.1109/ISCAS51556.2021.9401506](https://doi.org/10.1109/ISCAS51556.2021.9401506) |
| arXiv | N/A |
| URL | https://ieeexplore.ieee.org/document/9401506 |
| Keywords | Capacitor, metal-oxide-metal capacitor, optical proximity correction, lithography simulation, parasitic capacitance, fractal capacitance |
| Open access | No (IEEE copyrighted proceedings) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- Standard foundry metal-oxide-metal (MOM) and fractal capacitors suffer from corner rounding, bridging, necking, and line-end pullback in advanced CMOS processes, making layout-based parasitic extraction (PEX) unreliable without lithography awareness.
- The authors decompose single-layer orthogonal MOM layouts into straight-line segments (stable ~90-93 nm post-lithography spacing) and 90-degree corners (highly variable ~134-161 nm diagonal corner-to-corner spacing) to design a parameterized, extensible spiral MOM capacitor controlled by turn iterations ($i_1, i_2$) and group counts ($g_1, g_2$).
- Evaluated on 55 nm CMOS design rules (100 nm width/spacing, 120 nm line-end spacing) using Mentor Graphics nmOPC lithography simulation and PEX, the maximum-iteration configuration (Cap. L: $i_1=13, g_1=1$) achieves 58.36 fF post-OPC capacitance (**1.23x** conventional interdigital MOM's 47.42 fF), while the high-grouping configuration (Cap. A: $i_1=2, i_2=1, g_1=8, g_2=1$) achieves the smallest pre-to-post-OPC variation (**7.26%** / 3.29 fF vs. 8.70% / 3.80 fF for conventional interdigital).
- No lithography hotspots occur under the 120 nm line-end spacing rule, whereas tightening line-end spacing to 100 nm triggers corner hotspots (104 nm), validating manufacturability and showing how a single spiral topology can be tuned for either density or precision.

## Problem statement

As CMOS technology scales and electronic applications diversify, standard foundry-supplied capacitor p-cells no longer satisfy specialized requirements across high-density energy storage and high-precision analog/mixed-signal circuits (such as SAR ADC capacitive DACs). While metal-oxide-metal (MOM) capacitors leverage standard copper interconnect layers without the extra dielectric mask steps of metal-insulator-metal (MIM) capacitors, conventional fractal or dense custom MOM layouts introduce many 90-degree corners. In deep-submicron lithography, those corners experience significant optical distortions—corner rounding, bridging, pinching/necking, and line-end pullback—causing large discrepancies between drawn physical layout capacitance and actual fabricated post-lithography capacitance, as well as potential open/short yield failures.

## Motivation

In advanced CMOS nodes, shrinking horizontal metal pitch increases lateral coupling capacitance ($C_l$), making MOM capacitors an attractive, lower-cost replacement for MIM capacitors. However, increasing periphery density via space-filling/fractal curves simultaneously multiplies corner count and lithography sensitivity, rendering pre-OPC geometric PEX inaccurate. Designers need a systematic, parameterized MOM capacitor architecture whose layout geometry can be configured predictably along a density-versus-precision trade-off while remaining free of lithography hotspots under foundry design rules.

## Prior art

Foundries traditionally provide MIM capacitors [23] (high Q-factor and low ESR, but requiring an extra dielectric layer that increases cost and cycle time) and MOM capacitors [1], [2], [23] formed from standard metal interconnects via parallel-stacked, sandwiched, or cross-connected multi-layer arrangements. To boost MOM capacitance density and reduce ESR, fractal space-filling geometries [22] have been widely adopted across microwave circuits [3], [4], antennas [5], [6], ultrasonic transducers [7], transformers [8], [9], RF/lateral-flux capacitors [10], [11], couplers [12], transmission lines [13], filters [14], MEMS [15], and SAR ADC capacitor arrays [16]–[21]. However, as highlighted in design-for-manufacturing (DFM) literature [24], dense fractal corners induce lithographic hotspots and dimensional shifts after optical proximity correction (OPC) and wafer printing. Prior fractal and interdigital MOM designs did not provide a unified, iteration-and-grouping parameterized spiral structure explicitly engineered from measured post-OPC corner-vs-straight-line spacing behavior to trade off capacitance density against post-lithography capacitance variation.

## Category of work

Primary: `circuit-design`  
Secondary: `circuit-theory`  
Note: Layout topology design, OPC/lithography simulation, and parasitic extraction analysis for configurable and extensible single-layer spiral MOM capacitors in 55 nm CMOS.

## Method / approach

The authors first classify MOM capacitance into three physical components:
- **Area capacitance ($C_a$):** vertical parallel-plate overlap between conductors on adjacent metal layers.
- **Fringe capacitance ($C_f$):** diagonal coupling between non-overlapping conductors across different metal layers.
- **Lateral capacitance ($C_l$):** in-plane side-by-side coupling between adjacent conductors on the same metal layer.

Because high-aspect-ratio interconnects and vias make $C_l$ dominant in scaled CMOS (favoring parallel-stacked and cross-connected multi-layer stacks over sandwiched stacks), the authors simplify the multi-layer optimization into a single-layer lateral-coupling study.

They decompose any orthogonal single-layer MOM layout into two primitives:
1. **Straight line segments** (line-to-line spacing): lithography test-structure simulations show nominal 100 nm spacing compresses stably to ~91-93 nm post-OPC.
2. **90-degree corner segments** (corner-to-corner diagonal spacing): nominal ~140 nm diagonal spacing varies much more widely (~134-161 nm) after OPC, with inner corners tightening toward ~134-137 nm (increasing capacitance) and outermost corners widening toward ~156-161 nm.

Based on this mechanism, the paper proposes a **configurable and extensible spiral MOM capacitor** parameterized by:
- **Iteration count ($i_1, i_2$):** number of spiral turns in two nested/grouped stages (increasing $i$ adds inner corners whose post-OPC diagonal spacing shrinks, boosting capacitance density).
- **Group count ($g_1, g_2$):** number of repeated spiral sub-blocks tiled across the capacitor footprint (increasing $g$ replaces nested spiral turns with uniform straight-line segments and regular outer corners, minimizing post-OPC capacitance deviation).
- **Extensible distance:** geometric length/width scaling of the spiral segments along the enclosing boundary.

## Experimental setup

- **Technology node & design rules:** 55 nm CMOS metal layer design rules (Table I): minimum line width `ME1W` $\le 100\text{ nm}$ (drawn at 100 nm), minimum line spacing `ME1S` $\ge 100\text{ nm}$, and minimum line-end spacing `ME2S` $\ge 120\text{ nm}$ (also tested at 100 nm to verify hotspot sensitivity).
- **Layout footprint:** All variants and the baseline conventional interdigital MOM capacitor are drawn within an identical fixed square footprint—stated as $10\ \mu\text{m} \times 10\ \mu\text{m}$ in Fig. 6 caption and as $100\ \mu\text{m} \times 100\ \mu\text{m}$ in Section III text (see Extraction notes: single-layer capacitance values of 43.62-58.36 fF match $10\ \mu\text{m} \times 10\ \mu\text{m}$).
- **Lithography & OPC toolchain:** Mentor Graphics nmOPC platform using `LITHO DENSEOPC` for optical proximity correction and `LITHO OPCVERIFY` for post-OPC contour simulation and hotspot DRC verification.
- **Capacitance extraction:** Parasitic extraction (PEX) run on both the drawn (original) layout polygons and the post-OPC simulated contours.
- **Evaluated configurations (Table II):** 1 conventional single-layer interdigital MOM capacitor and 12 spiral variants (`Cap. A` through `Cap. L`) sweeping $(i_1, i_2, g_1, g_2)$ from $(2, 1, 8, 1)$ to $(13, 0, 1, 0)$.

## Results summary

- **Pre-OPC vs. Post-OPC capacitance trend:** Original drawn capacitance varies little across the spiral configurations (45.25 fF to 45.85 fF, slightly above the conventional interdigital baseline of 43.62 fF). However, after OPC and lithography contour simulation, capacitance increases significantly with spiral iteration count because inner corner-to-corner diagonal spacings shrink from 140 nm to ~134 nm and straight line spacings tighten from 100 nm to ~91-93 nm.
- **Highest capacitance density (`Cap. L`):** Setting $i_1=13, i_2=0, g_1=1, g_2=0$ yields 58.36 fF post-OPC (vs. 45.73 fF original, +27.61%), achieving **1.23x** the post-OPC capacitance density of the conventional interdigital capacitor (47.42 fF).
- **Highest precision / lowest lithography shift (`Cap. A`):** Maximizing grouping with $i_1=2, i_2=1, g_1=8, g_2=1$ limits the original-to-post-OPC shift to **3.29 fF (7.26%)** (45.25 fF to 48.54 fF), outperforming the conventional interdigital capacitor (3.80 fF / 8.70%) and achieving the smallest variation among all 13 tested layouts.
- **Design rule & hotspot validation:** Under the nominal 120 nm line-end spacing (`ME2S`), zero lithography hotspots are detected across both the conventional interdigital and all proposed spiral capacitors. Reducing line-end spacing to 100 nm produces corner hotspots with 104 nm minimum contour spacing (Fig. 7).

## Contributions

- Analytical study of area ($C_a$), fringe ($C_f$), and lateral ($C_l$) capacitance sources in MOM capacitors alongside post-OPC lithography dimensional shifts on straight-line versus 90-degree corner segments.
- Proposal of a configurable and extensible single-layer spiral MOM capacitor topology tunable via turn iterations ($i_1, i_2$), group counts ($g_1, g_2$), and segment extension length.
- Full physical verification flow combining DRC, Mentor Graphics nmOPC (`LITHO DENSEOPC` / `LITHO OPCVERIFY`) lithography contour simulation, and pre-/post-OPC PEX across 12 spiral variants and an interdigital baseline in 55 nm CMOS rules.
- Demonstration that the same spiral topology covers both high-density (1.23x post-OPC capacitance density in `Cap. L`) and high-precision (lowest 7.26% post-OPC capacitance delta in `Cap. A`) design targets without lithography hotspots.

## Innovations

- Analysis: Unlike prior fixed fractal MOM capacitors [22] that maximize perimeter density indiscriminately at the expense of corner-induced yield and matching degradation, this work decomposes orthogonal MOM patterns into corner-to-corner vs. line-to-line sensitivity primitives and exploits the opposing scaling trends of spiral iteration count $i$ (corner-dominated density gain) and group replication $g$ (line-dominated variation suppression).
- Analysis: Evaluates MOM capacitor performance on simulated post-OPC printed contours rather than ideal drawn polygons, revealing a 7.26% to 27.61% capacitance shift that would otherwise be invisible to standard pre-OPC layout PEX.

## Limitations and future work

- Single-layer simplification: Multi-layer stacked/cross-connected MOM capacitors are simplified to a single-layer lateral-coupling study (Section II-A), leaving vertical via/overlap ($C_a, C_f$) interactions with spiral turns unquantified in Section III.
- Simulation-only validation: Results rely on 55 nm nmOPC lithography simulation and PEX without silicon fabrication or measured capacitance/matching/Q-factor/ESR data.
- Analysis: High-density `Cap. L` trades off precision for density—its +27.61% original-to-post-OPC shift is the largest of all structures, meaning pre-OPC schematic/layout sizing must account for large lithography bias.
- Analysis: No analytical closed-form model is provided to predict capacitance or variation directly from $(i_1, i_2, g_1, g_2)$ without running OPC+PEX, and series resistance / Q-factor degradation from long spiral traces (`Cap. L`) is not reported.

## Research opportunity

- **Gap from prior art:** Prior fractal and lateral-flux capacitors [11], [22] focused on drawn periphery density and matching statistics without systematically modeling how OPC contour deformation alters corner vs. straight-segment capacitance at sub-100 nm pitches.
- **Gap from this paper:** The paper evaluates only single-layer 55 nm layouts via OPC/PEX simulation, omits ESR/Q-factor/self-resonant frequency metrics (especially critical for long 13-turn spirals like `Cap. L`), and does not verify multi-layer cross-connected spiral matching on silicon.
- Analysis: **Multi-layer cross-connected spiral p-cell:** Extend the $(i, g)$ parameterization to cross-connected multi-layer metal stacks (Fig. 2(c)) and quantify via-array resistance, $C_a/C_f/C_l$ breakdown, and Q-factor vs. interdigital and fractal benchmarks in a FinFET or 22/28 nm node.
- Analysis: **Surrogate capacitance & matching predictor:** Train an analytical or ML-based post-OPC PEX surrogate model mapping $(i_1, i_2, g_1, g_2, W, S)$ and local corner count to post-lithography capacitance shift and mismatch ($\sigma_{\Delta C/C}$) so SAR ADC designers can optimize `Cap. A`-like unit cells without running full `LITHO DENSEOPC` per candidate.
- Analysis: **Silicon test-chip validation for SAR ADC DACs:** Tape out `Cap. A` (precision) vs. `Cap. L` (density) vs. conventional interdigital MOM arrays with on-chip CBCM or ring-oscillator capacitance measurement to verify whether the simulated 7.26% vs. 27.61% post-OPC bias correlates with fabricated DNL/INL and Monte Carlo mismatch.
- Analysis: **Joint RF passive co-design:** Since spiral MOM traces behave like distributed RC/RLC transmission structures at GHz frequencies, evaluate `Cap. A` vs. `Cap. L` self-resonant frequency and ESR for LC-tank VCOs and matching networks.

## Pros and cons

### Pros

- Clear physical intuition connecting lithography contour measurements (Fig. 4: ~91 nm line spacing vs. ~134-161 nm corner diagonal spacing) directly to layout parameterization ($i$ vs. $g$).
- Fair same-footprint comparison across 12 systematically swept spiral variants and a conventional interdigital MOM baseline using an industrial Mentor Graphics nmOPC + PEX flow.
- Demonstrates a practical dual-mode capability from one parameterized family—either 1.23x density (`Cap. L`) or lowest variation (`Cap. A`, 7.26%)—while confirming hotspot-free manufacturability at `ME2S` = 120 nm.

### Cons

- Analysis: No silicon measurements, Monte Carlo process/dose/focus corner sweeps (only nominal post-OPC contour comparison vs. drawn layout), or random mismatch data ($\sigma_{\Delta C/C}$) are presented to substantiate the "high precision" claim beyond deterministic OPC bias.
- Analysis: Key electrical metrics for capacitors—ESR, Q-factor, and self-resonant frequency (which likely degrade as spiral turns reach $i_1=13$ in `Cap. L`)—are omitted despite motivating the work with Q-factor/ESR in Section I.
- Analysis: Contains minor editorial inconsistencies in the PDF: Section III states a "$100\ \mu\text{m}$ by $100\ \mu\text{m}$" boundary while Fig. 6 caption states "$10\ \mu\text{m} \times 10\ \mu\text{m}$", Table I lists `ME1W` condition as `≤ 100` without units, and Section III PEX text cites `Fig. 5(a)/(c)` when referring to the `Fig. 6(a)/(c)` layouts.

## Benchmarks and tables

### Table I: A LIST OF DESIGN RULES USED IN THE CAPACITOR

Source page 2. Design rules for the 55 nm CMOS metal layer (units in nm per Sections II-C and III; note that the PDF prints `≤ 100` for `ME1W`).  
Data: [CSV](./tables/table_i.csv) | Image: [table_i.png](./tables/table_i.png)

| Rule Name | Descriptions | condition | value |
| --- | --- | --- | --- |
| ME1W | Minimum Line width | ≤ | 100 |
| ME1S | Minimum Line spacing | ≥ | 100 |
| ME2S | Minimum Line end spacing | ≥ | 120 |

### Table II: COMPARISONS BETWEEN INTERDIGITAL CAPACITOR AND THE PROPOSED CAPACITOR OF DIFFERENT ITERATIONS

Source page 4. Original drawn capacitance, post-OPC simulated capacitance, and absolute/percentage difference across conventional interdigital and 12 spiral variants (`Cap. A`–`Cap. L`).  
Data: [CSV](./tables/table_ii.csv) | Image: [table_ii.png](./tables/table_ii.png)

| Type | Name | $i_1$ | $i_2$ | $g_1$ | $g_2$ | Original Capacitance (fF) | Post-OPC Capacitance (fF) | Difference (fF) | Difference (%) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Interdigital Capacitor | Conventional | - | - | - | - | 43.62 | 47.42 | 3.80 | 8.70 |
| Proposed Configurable and Extensible Spiral Capacitors | Cap. A | 2 | 1 | 8 | 1 | 45.25 | 48.54 | **3.29** | **7.26** |
| Proposed Configurable and Extensible Spiral Capacitors | Cap. B | 3 | 0 | 5 | 0 | 45.49 | 50.84 | 5.35 | 11.75 |
| Proposed Configurable and Extensible Spiral Capacitors | Cap. C | 4 | 2.5 | 2 | 1 | 45.44 | 49.05 | 3.61 | 7.94 |
| Proposed Configurable and Extensible Spiral Capacitors | Cap. D | 5 | 4 | 2 | 1 | 45.54 | 51.63 | 6.09 | 13.36 |
| Proposed Configurable and Extensible Spiral Capacitors | Cap. E | 6 | 2 | 2 | 1 | 45.56 | 55.23 | 9.67 | 21.22 |
| Proposed Configurable and Extensible Spiral Capacitors | Cap. F | 7 | 6.5 | 1 | 1 | 45.65 | 53.39 | 7.74 | 16.96 |
| Proposed Configurable and Extensible Spiral Capacitors | Cap. G | 8 | 5.5 | 1 | 1 | 45.66 | 54.21 | 8.54 | 18.71 |
| Proposed Configurable and Extensible Spiral Capacitors | Cap. H | 9 | 4.5 | 1 | 1 | 45.68 | 53.25 | 7.57 | 16.58 |
| Proposed Configurable and Extensible Spiral Capacitors | Cap. I | 10 | 3.5 | 1 | 1 | 45.66 | 54.65 | 8.99 | 19.69 |
| Proposed Configurable and Extensible Spiral Capacitors | Cap. J | 11 | 2.5 | 1 | 1 | 45.67 | 56.35 | 10.68 | 23.39 |
| Proposed Configurable and Extensible Spiral Capacitors | Cap. K | 12 | 1.5 | 1 | 1 | 45.85 | 56.81 | 10.96 | 23.90 |
| Proposed Configurable and Extensible Spiral Capacitors | Cap. L | 13 | 0 | 1 | 0 | 45.73 | 58.36 | **12.63** | **27.61** |

## Figures

### Figure 1: 3D of a MOM capacitor and sources of its capacitance (a) 3D view, (b) top view, and (c) cross-sectional view.

![Figure 1](./figures/figure_01.png)

*Page 1. Interpretation: Illustrates the three parasitic capacitance components—area ($C_a$), fringe ($C_f$), and lateral ($C_l$)—between top-plate and bottom-plate metal interconnect fingers across 3D, top, and cross-sectional views.*

### Figure 2: Two different methods of implementing multi-layer MOM capacitor (a) parallel-stacked capacitor (b) sandwiched capacitor (c) cross-connected capacitor.

![Figure 2](./figures/figure_02.png)

*Page 1. Interpretation: Compares multi-layer MOM interconnect arrangements showing how parallel-stacked and cross-connected topologies exploit lateral coupling ($C_l$) more effectively than sandwiched plates (note caption says "Two" while depicting three subfigures (a)–(c)).*

### Figure 3: Different types of lithography classification for metal interconnect

![Figure 3](./figures/figure_03.png)

*Page 2. Interpretation: Classifies common lithography hotspot failure modes on metal interconnects—bridging (short), corner rounding, missing island (open), necking/pinching (open), and line-end pullback (open).*

### Figure 4: Diagonal Distances between the corners of the spiral capacitor.

![Figure 4](./figures/figure_04.png)

*Page 2. Interpretation: Post-OPC lithography contour measurements on a spiral test pattern showing stable line-to-line spacing (91–93 nm) versus widely varying diagonal corner-to-corner spacing (134–137 nm on inner turns up to 156–161 nm on outer corners).*

### Figure 5: Examples of Proposed Extensible Spiral Structure Capacitor: (a) spiral capacitor with an iteration of i1=1 with a group of g=1, (b) method #1 is to increase iteration, i1=2 with group of g=1, and (c) method #2 is to increase the number of grouping, i1=2 with group of g=2.

![Figure 5](./figures/figure_05.png)

*Page 3. Interpretation: Schematic unit-cell illustrations of the extensible spiral capacitor showing (a) the baseline 1-iteration spiral ($i_1=1, g=1$), (b) scaling via iteration count ($i_1=2, g=1$), and (c) scaling via group replication ($i_1=2, g=2$).*

### Figure 6: Lithography simulation result on a 10µm × 10µm with 100nm line-width and 100nm line-space (a) Conventional Interdigital MOM Capacitor and Proposed Extensible Spiral Capacitor with (b) highly extensible and repeatable form with i1=0, g1=1; i2=2, g2=12, (c) highly spiral form with i1=13,g1=1.

![Figure 6](./figures/figure_06.png)

*Page 3. Interpretation: Simulated post-OPC lithography contours and zoomed corner insets on a 10 um x 10 um footprint comparing (a) conventional interdigital MOM, (b) high-grouping repeatable spiral ($i_1=0, g_1=1; i_2=2, g_2=12$), and (c) high-iteration spiral ($i_1=13, g_1=1$).*

### Figure 7: Lithography hotspot (marked as ‘Green’ maker) observed at the corner of the MOM capacitor if the line end spacing is 100nm.

![Figure 7](./figures/figure_07.png)

*Page 3. Interpretation: Demonstrates that relaxing the line-end spacing rule from 120 nm down to 100 nm produces lithography hotspots (green markers, 104 nm diagonal gap) at the inner corners of the MOM capacitor.*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported |
| Data | Not reported |
| Supplement | Not reported |

## References

1. R. Aparicio and A. Hajimiri, "Capacity limits and matching properties of integrated capacitors," *IEEE Journal of Solid-State Circuits*, vol. 37, no. 3, pp. 384-393, Mar. 2002 DOI: [10.1109/4.987091](https://doi.org/10.1109/4.987091) `[resolved]`
2. H. Omran, H. Alahmadi, and K. N. Salama, "Matching Properties of Femtofarad and Sub-Femtofarad MOM Capacitors," *IEEE Transactions on Circuits and Systems I: Regular Papers*, vol. 63, no. 6, pp. 763-772, Jun. 2016 DOI: [10.1109/tcsi.2016.2537824](https://doi.org/10.1109/tcsi.2016.2537824) `[resolved]`
3. C. A. Chang, Chih-Cheng Cheng, and J. A. Yeh, "Analysis and modeling of liquid-crystal tunable capacitors," *IEEE Transactions on Electron Devices*, vol. 53, no. 7, pp. 1675-1682, Jul. 2006 DOI: [10.1109/ted.2006.875818](https://doi.org/10.1109/ted.2006.875818) `[resolved]`
4. J. A. Yeh, C. A. Chang et al., "Microwave characteristics of liquid-crystal tunable capacitors," *IEEE Electron Device Letters*, vol. 26, no. 7, pp. 451-453, Jul. 2005 DOI: [10.1109/led.2005.851118](https://doi.org/10.1109/led.2005.851118) `[resolved]`
5. T. Kikkawa, K. Kimoto, and S. Watanabe, "Ultrawideband characteristics of fractal dipole antennas integrated on Si for ULSI wireless interconnects," *IEEE Electron Device Letters*, vol. 26, no. 10, pp. 767-769, Oct. 2005 DOI: [10.1109/led.2005.856012](https://doi.org/10.1109/led.2005.856012) `[resolved]`
6. A. Basim Shaalan, "Design of fractal quadratic Koch antenna," in *International Multi-Conference on Systems, Signals and Devices*, Jun. 2010, pp. 1-4 DOI: [10.1109/ssd.2010.5585511](https://doi.org/10.1109/ssd.2010.5585511) `[resolved]`
7. A. J. Mulholland, J. W. Mackersie et al., "The use of fractal geometry in the design of piezoelectric ultrasonic transducers," in *IEEE International Ultrasonics Symposium*, Oct. 2011, pp. 1559-1562 DOI: [10.1109/ultsym.2011.0387](https://doi.org/10.1109/ultsym.2011.0387) `[resolved]`
8. C. Panchal and J. Lu, "High Frequency Planar Transformer (HFPT) for Universal Contact-Less Battery Charging Platform," *IEEE Transactions on Magnetics*, vol. 47, no. 10, pp. 2764-2767, Oct. 2011 DOI: [10.1109/tmag.2011.2156768](https://doi.org/10.1109/tmag.2011.2156768) `[resolved]`
9. H. Hsu and C. Chien, "Multiple Turn Ratios of On-Chip Transformer With Four Intertwining Coils," *IEEE Transactions on Electron Devices*, vol. 61, no. 1, pp. 44-47, Jan. 2014 DOI: [10.1109/ted.2013.2292855](https://doi.org/10.1109/ted.2013.2292855) `[resolved]`
10. T. E. Kolding, "A Study of Layout Strategies for Lowering RF CMOS Device Tolerances," in *European Microwave Conference*, vol. 2, Oct. 1999, pp. 209-212 DOI: [10.1109/euma.1999.338447](https://doi.org/10.1109/euma.1999.338447) `[resolved]`
11. R. Aparicio and A. Hajimiri, "Capacity limits and matching properties of lateral flux integrated capacitors," in *IEEE Custom Integrated Circuits Conference (CICC)*, May 2001, pp. 365-368 DOI: [10.1109/cicc.2001.929803](https://doi.org/10.1109/cicc.2001.929803) `[resolved]`
12. N. Jagatheesh, P. Muthukumaran, and S. Navin Andrew Prince, "Design and implementation of hybrid ring coupler for 800MHz-1200 MHz," in *IEEE International Conference on Advanced Communications, Control and Computing Technologies*, May 2014, pp. 60-63 DOI: [10.1109/icaccct.2014.7019169](https://doi.org/10.1109/icaccct.2014.7019169) `[resolved]`
13. H. Xu, G. Wang, and Q. Peng, "A composite right/left handed transmission line using fractal-shaped dentiform capacitor and meandered-line short-circuited stub inductor," in *IEEE International Symposium on Microwave, Antenna, Propagation and EMC Technologies for Wireless Communications*, Nov. 2011, pp. 278-281 DOI: [10.1109/mape.2011.6156180](https://doi.org/10.1109/mape.2011.6156180) `[resolved]`
14. M. Esa, D. Thayaparan et al., "Miniaturized microwave modified Koch fractal Hairpin Filter with harmonic suppression," in *IEEE Asia-Pacific Conference on Applied Electromagnetics (APACE)*, Nov. 2010, pp. 1-4 DOI: [10.1109/apace.2010.5719750](https://doi.org/10.1109/apace.2010.5719750) `[resolved]`
15. A. M. Elshurafa, P. H. Ho et al., "Low-voltage puzzle-like fractal microelectromechanial system variable capacitor suppressing pull-in," *Micro Nano Letters*, vol. 7, no. 9, pp. 965-969, Sep. 2012 DOI: [10.1049/mnl.2012.0642](https://doi.org/10.1049/mnl.2012.0642) `[resolved]`
16. Z. Lei, Z. Xiaolin, and J. Wenxin, "A lateral field non-binary split weighted capacitor array based on fractal curve for SAR ADC," *IEICE Electronics Express*, vol. 17, no. 5, pp. 20200034-20200034, 2020 DOI: [10.1587/elex.17.20200034](https://doi.org/10.1587/elex.17.20200034) `[resolved]`
17. Y. Li, Z. Zhang, and Y. Lian, "Energy-efficient charge-recovery switching scheme for dual-capacitive arrays SAR ADC," *Electronics Letters*, vol. 49, no. 5, pp. 330-332, Feb. 2013 DOI: [10.1049/el.2012.3318](https://doi.org/10.1049/el.2012.3318) `[resolved]`
18. Y. Li and Y. Lian, "Improved binary-weighted split-capacitive-array DAC for high-resolution SAR ADCs," *Electronics Letters*, vol. 50, no. 17, pp. 1194-1195, Aug. 2014 DOI: [10.1049/el.2014.1752](https://doi.org/10.1049/el.2014.1752) `[resolved]`
19. W. Mao, Y. Li et al., "Area efficient non-fractional binary-weighted split-capacitive-array DAC for successive-approximation-register ADC," *Electronics Letters*, vol. 53, no. 7, pp. 452-454, Mar. 2017 DOI: [10.1049/el.2016.4043](https://doi.org/10.1049/el.2016.4043) `[resolved]`
20. W. Mao, Y. Li et al., "A Low Power 12-bit 1-kS/s SAR ADC for Biomedical Signal Processing," *IEEE Transactions on Circuits and Systems I: Regular Papers*, vol. 66, no. 2, pp. 477-488, Feb. 2019 DOI: [10.1109/tcsi.2018.2859837](https://doi.org/10.1109/tcsi.2018.2859837) `[resolved]`
21. Y. Li, Z. Zhang et al., "Placement for Binary-Weighted Capacitive Array in SAR ADC Using Multiple Weighting Methods," *IEEE Transactions on Computer-Aided Design of Integrated Circuits and Systems*, vol. 33, no. 9, pp. 1277-1287, Sep. 2014 DOI: [10.1109/tcad.2014.2323217](https://doi.org/10.1109/tcad.2014.2323217) `[resolved]`
22. H. Samavati, A. Hajimiri et al., "Fractal capacitors," *IEEE Journal of Solid-State Circuits*, vol. 33, no. 12, pp. 2035-2041, Dec. 1998 DOI: [10.1109/4.735545](https://doi.org/10.1109/4.735545) `[resolved]`
23. IEEE. (2020) International roadmap for devices and systems. [Online]. Available: https://irds.ieee.org/editions/2020 DOI: not found `[unresolved]`
24. D. Z. Pan, B. Yu, and J.-R. Gao, "Design for manufacturing with emerging nanolithography," *IEEE Transactions on Computer-Aided Design of Integrated Circuits and Systems*, vol. 32, no. 10, pp. 1453-1472, Sep. 2013 DOI: [10.1109/tcad.2013.2276751](https://doi.org/10.1109/tcad.2013.2276751) `[resolved]`
## Extraction notes

- Pass 0: scaffold; extract figures/tables; `audit_manifest.json` generated (5 pages, 7 figures, 2 tables).
- Pass 0.5: initial `verify_caption_crops.py` failed on Fig. 7 (flush top due to `e_near_caption_drawing` cutting top of raster), Table I (body truncated and `Fig. 3` caption bled at top), and Table II (body truncated below `Cap. D`). Fixed via `render_pdf_clip.py --white-pad 12` for `figure_07_z_manual.png`, `table_i.png`, and `table_ii.png` (and `figure_01_z_manual.png` to eliminate title/author bleed and right-edge label clipping), updated `figures_manifest.json` / `tables_manifest.json` / CSV / MD sidecars, and re-ran `verify_caption_crops.py` -> exit 0.
- Pass 1: drafted `analysis.md` in UTF-8 following `paper-analysis.md` template; ran `resolve_dois.py --write-md` to annotate all 24 references and generate `references_enriched.json`.

### Pass 2 audit log:

- Page 1: Checked title, all 7 authors, SJTU affiliation, corresponding author email, ISCAS 2021 venue/DOI (`10.1109/ISCAS51556.2021.9401506`), Abstract, Index Terms, Section I (Introduction), and Figs. 1-2 captions and artwork. Confirmed all bibliographic fields and Fig. 1/2 entries present.
- Page 2: Checked continuation of Section I, Fig. 3 (lithography classification), Table I (design rules ME1W, ME1S, ME2S), Section II-A (Sources of Capacitance: $C_a, C_f, C_l$), Section II-B (Impacts of Lithography), Fig. 4 (diagonal corner-to-corner vs. line-to-line distances: 91-93 nm and 134-161 nm), and start of Section II-C. Confirmed Table I and Figs. 3-4 included.
- Page 3: Checked continuation of Section II-C (spiral capacitor design with iteration $i_1$, grouping $g$, extensible distance), Fig. 5 (3-panel spiral examples), Fig. 6 (10 um x 10 um lithography simulation contours), Fig. 7 (100 nm line-end spacing hotspot at 104 nm), and Section III heading. Confirmed Figs. 5-7 and design parameters captured.
- Page 4: Checked Table II (all 13 rows: Conventional + Cap. A through Cap. L), Section III text (55 nm CMOS rules, Mentor Graphics nmOPC `LITHO DENSEOPC` / `LITHO OPCVERIFY`, PEX results), Section IV (Conclusions), Section V (Acknowledgements), and References [1]-[3]. Confirmed all 13 rows of Table II and key metrics (1.23x, 7.26%, 58.36 fF) captured.
- Page 5: Checked References [4]-[24] against the `## References` list; confirmed all 24 bibliography entries are present in exact numerical order.

### Pass 3 accuracy audit:

- Verified: All 7 author names and order (`Jiajie Huang, Lulu Wang, Yewangqing Lu, Ting Zhou, Zhiwen Gu, Mingyi Chen, Yongfu Li*`), SJTU affiliation, ISCAS 2021 conference venue, and paper DOI `10.1109/ISCAS51556.2021.9401506`.
- Verified: Every numeric cell of Table I (`ME1W ≤ 100`, `ME1S ≥ 100`, `ME2S ≥ 120`) and Table II (all 13 rows and 10 columns, including bold highlights `3.29 / 7.26%` for `Cap. A` and `12.63 / 27.61%` for `Cap. L`, plus `43.62 -> 47.42` for Conventional and `45.73 -> 58.36` for `Cap. L` giving `58.36 / 47.42 = 1.2307x ≈ 1.23x`) against `table_i.png` and `table_ii.png`, with `verify_table_extraction.py` passing (`Table I: 13/13`, `Table II: 83/99` due to split multi-line header formatting).
- Verified: All 7 figure captions match PDF wording verbatim and each canonical `figure_NN.png` visually matches its caption with clean margins and zero neighbor bleed.
- Verified: Key numbers from prose/figures—straight-line spacing 100 nm -> ~90 nm (91-93 nm in Fig. 4), corner-to-corner diagonal spacing 140 nm -> 130-160 nm (134-161 nm in Fig. 4), hotspot spacing 104 nm at 100 nm line-end spacing (Fig. 7).
- Corrected: Re-rendered `table_i.png` (eliminated `Fig. 3` caption bleed and restored all 3 data rows) and `table_ii.png` (restored rows `Cap. E`–`Cap. L`), and rewrote `table_i.csv`/`.md` and `table_ii.csv`/`.md` to match the verified PDF tables.
- Corrected: Expanded Ref. [20] `——` dash to `W. Mao, Y. Li et al.` (same authors as [19]) and removed PDF ligatures (`ﬁ`, `ﬂ`) so `resolve_dois.py` matches bibliography entries cleanly. Noted two author typos in the PDF (Section III `100µm by 100µm` vs. Fig. 6 `10µm × 10µm`; Section III `Fig. 5(a)/(c)` vs. `Fig. 6(a)/(c)`).

### Pass 3: Figure selection

- Fig. 1: `z_manual` — manual clip (`[304.0, 218.0, 580.0, 336.0]`, `--white-pad 12`) removes title/author bleed present in `a_column_vector` and preserves the full `(c) Cross-Sectional View` label clipped on the right in `e_near_caption_drawing`.
- Fig. 2: `e_near_caption_drawing` — tight vector artwork + full caption with clean margins and no bleed.
- Fig. 3: `a_column_vector` — wider left column bound preserves clean margin around `Missing Island` compared to `c_column_raster` (note: `Necking/pinching` and `Line-end Pull Back` are slightly truncated at the column edge in the source PDF itself).
- Fig. 4: `c_column_raster` — complete spiral corner-to-corner spacing raster + full caption with clean margins.
- Fig. 5: `f_near_caption_full_drawing` — complete full-width 3-panel spiral structure diagram + full caption.
- Fig. 6: `f_near_caption_full_drawing` — complete full-width 3-panel lithography simulation contours + full caption.
- Fig. 7: `z_manual` — manual clip (`[306.0, 512.0, 569.0, 676.0]`, `--white-pad 12`) captures full hotspot raster + 104 nm callouts + full caption without `Fig. 6` bleed from `a_column_vector` or top truncation from `e_near_caption_drawing`.
