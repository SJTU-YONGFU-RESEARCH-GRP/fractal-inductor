# Fractal Capacitors

## Bibliographic information

| Field | Value |
|-------|-------|
| Authors | Hirad Samavati, Ali Hajimiri, Arvin R. Shahani, Gitty N. Nasserbakht, and Thomas H. Lee |
| Affiliations | H. Samavati, A. R. Shahani, and T. H. Lee: Stanford University, Stanford, CA 94305-4070 USA. A. Hajimiri: Stanford University (during work); California Institute of Technology, Pasadena, CA 91125 USA (at publication). G. N. Nasserbakht: Texas Instruments, Dallas, TX 75265 USA (during work); Proxim, Mountain View, CA 94043 USA (at publication). |
| Venue | IEEE Journal of Solid-State Circuits |
| Venue type | journal |
| Year | 1998 |
| Volume / issue / pages | Vol. 33, No. 12, pp. 2035–2041 (December 1998; received April 10, 1998; revised July 15, 1998) |
| Paper DOI | [10.1109/4.735545](https://doi.org/10.1109/4.735545) (Publisher Item Identifier S 0018-9200(98)08864-7) |
| arXiv | Not applicable |
| URL | https://doi.org/10.1109/4.735545 |
| Keywords | Not explicitly listed in PDF (topics: fractal capacitors, lateral flux, CMOS passives, bottom-plate parasitic capacitance, wafer matching, CAD layout generation) |
| Open access | No (IEEE Xplore subscription; © 1998 IEEE) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- Standard CMOS processes lack thin-insulator capacitors (double-poly/MIM) without extra mask cost, while conventional metal-to-metal parallel-plate capacitors suffer from low capacitance density that degrades relative to transistor scaling because interlevel oxide thickness barely scales.
- The paper introduces **fractal capacitors**: cross-connected multi-layer metal structures with quasi-fractal boundaries (e.g., Koch-island geometries) that combine vertical flux with high-perimeter lateral fringing flux in standard digital CMOS metal stacks.
- An interactive CAD tool (**LGFC**, Layout Generator for Fractal Capacitors) automates layout generation from design rules and fractal libraries and exports 3-D geometries to electromagnetic field solvers (Ansoft Maxwell).
- A 5-metal-layer prototype ($24{,}000\ \mu\text{m}^2$, $0.6\text{-}\mu\text{m}$ lateral spacing, $0.8\text{-}\mu\text{m}$ metal thickness and vertical spacing, 4 active metal layers + M5 terminal routing) achieves a measured capacitance of $5.5\ \text{pF}$ (vs. $5.4\ \text{pF}$ simulated), a **$2.3\times$ capacitance density boost** over a parallel-plate capacitor, $f_{\text{res}} = 3.7\ \text{GHz}$, $Q \approx 23$ at $1\ \text{GHz}$ ($r_s = 1.3\ \Omega$, $L_s = 0.34\ \text{nH}$), $C_b = 0.3\ \text{pF}$ per terminal, and $<0.2\%$ standard deviation ($9.4\ \text{fF}$) across central $60 \times 60\ \text{mm}^2$ sites on an 8-inch wafer.
- First-order EM simulations predict boost factors exceeding **$10\times$** (up to $\sim 16.5\times$ for fractal dimension $D=1.80$ at $0.1\text{-}\mu\text{m}$ lateral spacing) as lateral lithography scales faster than vertical oxide thickness.

## Problem statement

Integrated capacitors are essential passive components in data converters, sample-and-hold circuits, switched-capacitor filters, RF oscillators, and mixers, where they frequently occupy a large fraction of silicon die area. Existing IC capacitor choices force an undesirable trade-off between area efficiency, linearity, breakdown voltage, quality factor, and process cost:

1. **Gate and junction capacitors** offer high capacitance per unit area (density), but are voltage-dependent (nonlinear), require a dc bias voltage, exhibit low breakdown voltage (thin gate oxide), and suffer from poor-to-medium $Q$ as well as high process/temperature sensitivity (especially junction capacitors).
2. **Conventional metal-to-metal and metal-to-poly parallel-plate capacitors** provide high linearity, high $Q$, high breakdown voltage, and very small temperature coefficients, but suffer from low capacitance density due to thick interlevel dielectric layers. Because vertical oxide spacing $t_{\text{ox}}$ and metal thickness $t$ scale little with CMOS technology generations, parallel-plate capacitors consume an increasingly large die area fraction as active devices shrink.
3. **Thin-insulator capacitors (double-poly and MIM)** achieve high density, linearity, and $Q$ [1], but require additional masks and process steps, making them costly and generally unavailable in standard baseline digital CMOS processes.

The paper addresses the need for a high-density, linear, low-parasitic, well-matched capacitor that can be fabricated using only standard digital CMOS backend metallization—without extra masks—and whose density improves rather than stagnates with technology scaling.

## Motivation

As CMOS channel lengths scale below $0.5\ \mu\text{m}$ toward $0.2\ \mu\text{m}$ and $0.1\ \mu\text{m}$, minimum horizontal metal spacing $s$ shrinks roughly in proportion to lithography scaling, whereas metal thickness $t$ and interlevel oxide thickness $t_{\text{ox}}$ remain relatively constant to keep interconnect RC delay manageable (as documented in [3]–[5] and plotted in Fig. 3, where $t/s$ rises from $\sim 0.4$ at $1.5\ \mu\text{m}$ to $\sim 1.4\text{--}1.7$ at $0.2\text{--}0.25\ \mu\text{m}$). Consequently, lateral fringing electric fields between adjacent conductors on the same metal layer grow rapidly in importance relative to vertical parallel-plate fields. Exploiting this trend turns interconnect scaling from a parasitic nuisance into a capacitance-density asset. Moreover, shifting primary capacitance formation from vertical oxide thickness to lateral lithographic spacing improves wafer-to-wafer and across-wafer matching, while reducing bottom-plate parasitic capacitance to the substrate benefits switched-capacitor and high-frequency analog/RF circuits.

## Prior art

The paper situates fractal capacitors against four established capacitor families and two prior lateral-flux layouts:

- **Thin-insulator MIM and double-poly capacitors** (e.g., Burghartz et al. [1] for SiGe RF passives): linear and high-$Q$ with much higher density than conventional metal-to-metal capacitors (though lower than gate capacitors), but incur mask/process cost overhead and are unavailable in standard digital processes.
- **Cross-connected lateral-flux and interdigitated metal capacitors** (Akcasu [2], Pettenpaul et al. [7]): break plates into cross-connected sections or interdigitated fingers across metal layers to exploit lateral flux alongside vertical flux. However, interdigitated capacitors exhibit higher parasitic series inductance (parallel stubs carry current in the same direction), lack high-field rough edges (yielding 15% lower capacitance than a $D=1.63$ fractal of identical area and perimeter in simulation), and are more vulnerable to systematic etching nonuniformity.
- **Woven (mesh) lateral-flux structures** (Fig. 11): orthogonal Metal 1 and Metal 2 lines with alternating terminal assignments and vias reduce series inductance (raising self-resonant frequency) and simplify via cross-connections relative to interdigitated fingers, but deliver lower capacitance density at the same pitch due to reduced vertical-field contribution.
- **Mathematical fractal geometry** (Mandelbrot [6]): Koch islands and self-similar generators provide finite-area, arbitrarily large-perimeter curves parameterized by fractal dimension $D$, which this work adapts to lithographically bounded quasi-fractal IC capacitor layouts and automated via Ansoft Maxwell 3D [8].

## Category of work

Primary: `circuit-design`  
Secondary: `circuit-theory`  
Note: Fractal lateral-flux integrated capacitor layout, scaling analysis, CAD layout generator (LGFC), and 0.6-μm CMOS silicon characterization.

## Method / approach

### 1. Lateral-Flux Scaling Principle

In a lateral-flux capacitor (Fig. 1), both terminals reside on the same metal layer separated by minimum horizontal spacing $s$ with metal thickness $t$. As technology scales, $s$ decreases while $t$ and vertical oxide spacing $t_{\text{ox}}$ stay nearly constant, increasing lateral capacitance per unit area. Breaking parallel plates into cross-connected sections across multiple metal layers (Fig. 2(b)) combines lateral and vertical electric fields. Because fringing capacitance scales with electrode perimeter, maximizing periphery per unit area maximizes capacitance density.

### 2. Fractal Geometry and Periphery Scaling Laws

A Koch-curve construction starts from an $M$-sided initiator (e.g., a square, $M=4$) of area $A$, whose initial perimeter is:

$$P_0 = k \cdot \sqrt{A} \tag{2}$$

where $k = 4$ for a square and $k = 2 \cdot \sqrt[4]{27}$ for an equilateral triangle. Each side is recursively replaced by an $N$-segment generator whose segment length is a fraction $r$ of the replaced segment (preserving total enclosed area $A$ when the generator is symmetric/area-preserving, e.g., Fig. 4 with $M=4, N=8, r=1/4$, or Fig. 5 with $M=4, N=32, r=1/8$). The fractal dimension $D \in (1, 2)$ of the boundary is:

$$D = \frac{\log(N)}{\log(1/r)} \tag{1}$$

yielding $D = 1.5$ for Fig. 4(c) and $D = 1.667$ for Fig. 5. After $n$ recursion steps, the total periphery $P$ and minimum feature size (resolution) $l$ are:

$$P = k\sqrt{A} \cdot (Nr)^n \tag{3}$$

$$l = \frac{k\sqrt{A}}{M} \cdot r^n \tag{4}$$

Eliminating $n$ between (3) and (4) and substituting (1) gives the periphery scaling law:

$$P = \frac{k^D}{M^{D-1}} \cdot \frac{(\sqrt{A})^D}{l^{D-1}} \tag{5}$$

Equation (5) shows that as lithographic resolution $l \to 0$ for fixed area $A$, $P \to \infty$. Real layouts stop at quasi-fractal orders constrained by minimum metal spacing/width design rules ($l$).

### 3. Quasi-Fractal Capacitor Architecture and Trade-offs

- **Shape flexibility:** Initiators and generators can be chosen (and varied across steps) to fit arbitrary floorplan aspect ratios or square footprints without needing extra routing layers (e.g., Fig. 6 single-layer square fractal).
- **Bottom-plate parasitic reduction:** Two mechanisms reduce bottom-plate capacitance $C_b$: (i) smaller footprint area for a given target capacitance $C$, and (ii) lateral cross-coupling causes electric field lines from a bottom-layer plate to terminate on the adjacent opposite-polarity plate rather than on the silicon substrate (Fig. 7), converting parasitic substrate capacitance into useful plate-to-plate capacitance.
- **Density vs. $Q$ trade-off:** Higher fractal dimension $D$ packs more perimeter and raises density (Fig. 8), while thin fractal fingers are naturally short (a few micrometers), limiting series resistance $r_s$ and keeping $Q$ degradation modest. Lower-$D$ fractals can be selected when lower $r_s$ / higher $Q$ is prioritized.
- **Low parasitic inductance and edge-field enhancement:** Pseudorandom current directions cancel net magnetic flux, lowering effective series inductance $L_s$ compared to aligned interdigitated fingers, while sharp corners/rough edges concentrate electrostatic energy.
- **Matching:** Relying on lateral lithography ($s$) rather than vertical oxide thickness ($t_{\text{ox}}$) reduces wafer-to-wafer and die-to-die sensitivity; pseudorandom edge orientations average out directional etch nonuniformity; unit-cell replication is recommended for precise capacitor ratios.

### 4. CAD Automation (LGFC)

To make fractal layouts predictable and practical, the authors developed **LGFC (Layout Generator for Fractal Capacitors)** (Fig. 12). LGFC interactively accepts:
1. A **Technology File** (process design rules, layer thicknesses/spacings),
2. A **Fractal Library** (extensible family definitions), and
3. **User Input** (target area and layout shape).

LGFC outputs the physical layout, a summary report, and a 3-D geometric description formatted for electromagnetic field solvers (such as Ansoft Maxwell [8]) to extract $C$, $L_s$, and $r_s$.

## Experimental setup

- **First-order EM scaling simulation (Section IV, Fig. 9):** Two fractal families with moderate ($D = 1.63$) and high ($D = 1.80$) fractal dimensions were simulated over minimum horizontal spacing $s \in [0.1, 10]\ \mu\text{m}$ with fixed footprint $\text{Area} = 24{,}000\ \mu\text{m}^2$, vertical metal spacing $t_{\text{ox}} = 0.8\ \mu\text{m}$, and metal thickness $t = 0.8\ \mu\text{m}$.
- **Fractal vs. interdigitated comparison (Section IV):** An interdigitated capacitor and a $D = 1.63$ fractal capacitor with identical area and identical total perimeter were compared via field simulation.
- **Silicon prototype (Section VI, Fig. 13):**
  - **Process:** 5-metal-layer standard IC process with minimum lateral metal spacing $s = 0.6\ \mu\text{m}$, vertical intermetal spacing $t_{\text{ox}} = 0.8\ \mu\text{m}$, and metal thickness $t = 0.8\ \mu\text{m}$.
  - **Geometry & Area:** Koch-island fractal topology occupying $24{,}000\ \mu\text{m}^2$ total area (chosen for aesthetic demonstration despite unused corner/side area), using 4 cross-coupled metal layers for the capacitor body and the 5th metal layer solely for terminal lead-out.
- **RF & Wafer-level Measurement Setup (Section VI, Figs. 14–17):**
  - High-frequency two-port $S$-/$Y$-parameter measurements using Cascade microwave probes with the two capacitor terminals connected as Port 1 and Port 2 relative to ground (series admittance appears as $Y_{12}$; bottom-plate parasitic extracted from $Y_{11} - Y_{12}$), swept from $\sim 200\ \text{MHz}$ to $10\ \text{GHz}$.
  - Best-fit lumped $\pi$/RLC equivalent circuit ($C$, $r_s$, $L_s$, and shunt $C_b$ at each port) fitted to $|Y_{12}(f)|$ and compared against Ansoft Maxwell 3D field-solver predictions.
  - Wafer-scale uniformity measured across 15 test sites distributed across an 8-inch wafer (minimum site pitch $22\ \text{mm}$), including 5 central sites within a $60 \times 60\ \text{mm}^2$ region.

## Results summary

- **Capacitance and Density Boost:** Field-solver simulation predicted $C = 5.4\ \text{pF}$; mean measured capacitance across the 8-inch wafer was $5.5\ \text{pF}$ (2.3× higher capacitance per unit area than a conventional parallel-plate capacitor of the same area in the same stack). Extrapolating via Fig. 9, boost factors exceed $10\times$ as lateral spacing scales toward $0.1\text{--}0.15\ \mu\text{m}$ (e.g., $\sim 16.5\times$ for $D=1.80$ at $s = 0.1\ \mu\text{m}$).
- **High-Frequency Impedance and Parasitics (Figs. 14–15):**
  - Self-resonant frequency: $f_{\text{res}} = 3.7\ \text{GHz}$.
  - Series inductance: $L_s = 0.34\ \text{nH}$, of which $0.3\ \text{nH}$ ($\sim 90\%$) is simulated to come from the pad-connecting stubs rather than the fractal core itself.
  - Series resistance and $Q$: $r_s = 1.3\ \Omega$, yielding $Q \approx 23$ at $1\ \text{GHz}$; $\sim 80\%$ of $r_s$ originates in vias and connecting stubs, indicating substantial headroom for higher $Q$ and higher $f_{\text{res}}$ with optimized via placement and shorter feeds.
  - Bottom-plate parasitic capacitance: $C_b = 0.3\ \text{pF}$ per terminal ($\sim 5.5\%$ of main capacitance $C = 5.5\ \text{pF}$).
- **Fractal vs. Interdigitated (equal area and perimeter):** At identical area and perimeter, the interdigitated capacitor produced $15\%$ less capacitance than the $D=1.63$ fractal due to reduced corner/edge electric-field concentration.
- **Wafer-Level Matching (Figs. 16–17):** Across 15 sites spanning the 8-inch wafer (spaced $\ge 22\ \text{mm}$ apart), mean $m = 5.5\ \text{pF}$ with $\sigma = 83\ \text{fF}$ ($\sim 1.5\%$). Across the 5 central sites ($60 \times 60\ \text{mm}^2$), measured values cluster tightly around $5.4\ \text{pF}$ with $\sigma_{\text{central}} = 9.4\ \text{fF}$ ($<0.2\%$), with outer-wafer drift attributed mainly to systematic radial oxide-thickness variation.

## Contributions

- Proposed fractal geometries (quasi-fractals constrained by lithography) combined with cross-connected multi-layer metallization to create high-density, linear capacitors in standard digital CMOS processes without extra masks.
- Derived analytical scaling relations (Eqs. (1)–(5)) linking fractal dimension $D$, area $A$, and lithographic resolution $l$ to total electrode perimeter $P$, showing capacitance density grows with lateral technology scaling.
- Demonstrated via field-solver simulations and physical analysis that fractal capacitors reduce bottom-plate parasitic capacitance $C_b$, lower series inductance $L_s$ compared to interdigitated structures, and improve capacitance density ($15\%$ higher than equal-area, equal-perimeter interdigitated layout).
- Developed **LGFC**, an automated interactive layout generator coupled to 3-D EM field solvers (Ansoft Maxwell) for custom shapes and design rules.
- Fabricated and characterized a 5-metal-layer $0.6\text{-}\mu\text{m}$-spacing Koch-island prototype ($24{,}000\ \mu\text{m}^2$, $5.5\ \text{pF}$, $2.3\times$ boost, $Q \approx 23$ at $1\ \text{GHz}$, $f_{\text{res}} = 3.7\ \text{GHz}$, $C_b = 0.3\ \text{pF}$, and $<0.2\%$ central-wafer $\sigma$).

## Innovations

- **Lithography-driven scaling inversion for passives:** Unlike conventional MIM/parallel-plate capacitors whose density stagnates with CMOS scaling, lateral-flux fractal capacitors invert the scaling penalty so density grows superlinearly as $l^{1-D}$ with shrinking lateral spacing $s$.
- **Analysis:** By combining cross-connected vertical layers with high-dimension fractal borders ($D=1.63\text{--}1.80$), the design simultaneously exploits vertical fields, lateral inter-wire fields, and corner/rough-edge field enhancement ($+15\%$ over equal-perimeter interdigitated fingers) while canceling magnetic flux in meandering current paths.
- **Analysis:** Shifting matching sensitivity from poorly controlled vertical interlevel oxide thickness ($t_{\text{ox}}$) to well-controlled photolithographic spacing ($s$) plus pseudorandom edge orientation provides inherent immunity to directional etch gradients.
- **Tool-driven passive synthesis:** Integrating a parameterized fractal library and design-rule technology file directly with 3-D EM extraction (LGFC $\to$ Maxwell) bridges irregular fractal geometry with repeatable IC design workflows.

## Limitations and future work

- **Lithographic resolution limit:** Ideal mathematical fractals have infinite perimeter, but physical implementations are strictly limited to finite quasi-fractal orders by minimum metal width/spacing rules $l$ and process design-rule checks (DRC).
- **Prototype layout inefficiency and 5th-metal overhead:** The fabricated Koch-island prototype wasted perimeter/area around its irregular outer boundary (chosen for aesthetics) and required a 5th metal layer solely for terminal connections; practical square/rectangular fractals (e.g., Fig. 6) avoid both drawbacks.
- **Parasitics dominated by interconnects/vias:** In the prototype, $\sim 90\%$ of the $0.34\ \text{nH}$ series inductance and $\sim 80\%$ of the $1.3\ \Omega$ series resistance came from connecting stubs and vias rather than the fractal structure itself, pointing to via-placement optimization and feed-stub minimization as immediate improvements.
- **Systematic wafer-edge oxide variation:** Although central $60 \times 60\ \text{mm}^2$ matching is $<0.2\%$, radial oxide thickness variation across the 8-inch wafer still causes capacitance to rise toward the wafer edge ($\sigma = 83\ \text{fF}$ full-wafer), and accurate ratio matching requires replicating unit cells.
- **Analysis (missing characterization):** The paper does not report measured dc voltage linearity coefficients (VCC), temperature coefficient of capacitance (TCC), breakdown voltage, or direct experimental silicon comparisons against co-fabricated interdigitated, woven, and parallel-plate test structures on the same die.

## Research opportunity

<!-- Agent synthesis: gaps from prior art, gaps from this paper, concrete follow-on ideas for our lab -->

1. **Gap from prior art:** Earlier lateral-flux proposals ([2], [7]) used uniform interdigitated or simple cross-connected plates that suffer from high series inductance, directional etch sensitivity, and unautomated custom layout, while thin-oxide MIM/double-poly capacitors ([1]) require extra process masks unavailable in pure digital CMOS.
2. **Gap from this paper:** The prototype validated a single $0.6\text{-}\mu\text{m}$ Koch-island test structure whose $Q$ and $f_{\text{res}}$ were heavily bottlenecked by pad stubs ($90\%$ of $L_s$) and vias ($80\%$ of $r_s$), without experimental measurements of linearity (VCC), breakdown, local die-to-die unit-cell matching, or non-Koch space-filling topologies (e.g., Hilbert/Peano/woven hybrids) in deep-submicron nodes.
3. **Concrete opportunities for our lab:**
   - **Analysis (Via- and feed-optimized fractal unit cells):** Design and simulate compact square fractal unit cells (following Fig. 6 rather than Fig. 13's Koch island) with distributed multi-via arrays and zero-stub coplanar feeds to verify how much $Q$ (above $23$ at $1\ \text{GHz}$) and $f_{\text{res}}$ (above $3.7\ \text{GHz}$) improve when the $80\%$ via/stub $r_s$ and $90\%$ stub $L_s$ overheads are eliminated.
   - **Analysis (Modern FinFET/advanced-node MOM vs. fractal comparison):** Evaluate Eq. (5) and 3-D EM extraction in modern PDKs (e.g., 28-nm/16-nm/SG13G2 stacks where metal aspect ratios $t/s > 2$ and CMP dummy-fill/DRC rules restrict $90^\circ$ fractal turns and minimum-area islands), comparing DRC-clean Manhattan space-filling fractals against standard fingered MOM capacitors.
   - **Analysis (High-frequency RF/mm-wave distributed RC/RLC modeling):** Extend Fig. 15's 4-element lumped model to a broadband distributed network model valid past $f_{\text{res}}$ ($>10\ \text{GHz}$) for VCO tank and matching-network co-design, and test hybrid fractal-shielded structures for coupled inductors/transformers.
   - **Analysis (Local mismatch & linearity testbench):** Tape out matched unit-cell arrays (fractal vs. interdigitated vs. woven on the same reticle) to measure Pelgrom-style local mismatch ($\sigma_{\Delta C / C}$), voltage coefficients, and breakdown voltage rather than only macro-scale $22\text{-mm}$ wafer site variation (Fig. 16).

## Pros and cons

<!-- Agent assessment — not author claims. Distinct from Contributions and Limitations. -->

### Pros

- **Mask-free, CMOS-compatible density scaling:** Exploits standard digital backend metal layers and turns interconnect aspect-ratio scaling ($t/s$ growth in Fig. 3) into a $2.3\times$ measured (and $>10\times$ projected) density advantage over parallel-plate capacitors.
- **Clear physical insight and analytical scaling law:** Equations (1)–(5) cleanly connect fractal dimension $D$ and lithography resolution $l$ to perimeter growth, explaining both density scaling and the density-vs.-$Q$ design knob.
- **Comprehensive workflow from theory to silicon:** Combines scaling theory, 3-D EM simulations, an automated CAD layout generator (LGFC), RF two-port probe measurements up to $10\ \text{GHz}$, and wafer-level uniformity mapping across 15 sites on an 8-inch wafer.
- **Balanced parasitic advantages:** Demonstrates both low bottom-plate parasitic ($C_b = 0.3\ \text{pF}$, $\sim 5.5\%$ of $C$) and lower inductance / higher capacitance ($+15\%$) than equal-perimeter interdigitated capacitors.

### Cons

- **Suboptimal prototype geometry & de-embedding:** Choosing an aesthetic Koch island wasted significant bounding-box area and forced a 5th metal layer for routing, while un-de-embedded pad/stub parasitics accounted for $\sim 90\%$ of $L_s$ and $\sim 80\%$ of $r_s$, obscuring the intrinsic $Q$ and $f_{\text{res}}$ of the fractal core.
- **Analysis (Missing experimental baselines and reliability metrics):** Although Section IV compares fractals to interdigitated and woven capacitors in theory/simulation, no co-fabricated silicon benchmarks for interdigitated/woven/MIM controls, local unit-cell ratio mismatch, voltage linearity (VCC), temperature coefficient, or dielectric breakdown/reliability are reported.
- **Analysis (DRC/CMP manufacturability risks in scaled nodes):** Deep recursive fractal notches and varying metal widths can violate modern CMP density-uniformity, minimum-enclosed-area, and optical proximity correction (OPC) rules in sub-100-nm processes unless heavily regularized into uniform-pitch Manhattan variants.

## Benchmarks and tables

No numbered tables appear in the source PDF (`tables_manifest.json` is empty). The table below compiles the quantitative prototype measurements, simulation results, and qualitative topology comparisons reported across Sections I, IV, and VI of the paper.

| Structure / Metric | Technology / Setup | Density / Capacitance | Quality Factor / $r_s$ | Inductance / $f_{\text{res}}$ | Parasitic / Matching / Notes |
|---|---|---|---|---|---|
| **Fabricated Fractal Prototype** (Koch island, 4 active layers + M5 routing, Fig. 13–17) | 5-metal process, $s = 0.6\ \mu\text{m}$, $t = 0.8\ \mu\text{m}$, $t_{\text{ox}} = 0.8\ \mu\text{m}$, Area $= 24{,}000\ \mu\text{m}^2$ | $C_{\text{meas}} = 5.5\ \text{pF}$ (mean), $C_{\text{sim}} = 5.4\ \text{pF}$; **$2.3\times$** boost over parallel-plate | $Q \approx 23$ @ $1\ \text{GHz}$; $r_s = 1.3\ \Omega$ ($\sim 80\%$ from vias/stubs) | $L_s = 0.34\ \text{nH}$ ($0.3\ \text{nH}$ / $90\%$ from stubs); $f_{\text{res}} = 3.7\ \text{GHz}$ | $C_b = 0.3\ \text{pF}$/terminal; wafer $\sigma = 83\ \text{fF}$ (15 sites, 8" wafer); central 5 sites ($60 \times 60\ \text{mm}^2$): $\sigma = 9.4\ \text{fF}$ ($<0.2\%$) |
| **Simulated Fractal ($D = 1.63$)** (Fig. 9) | Area $= 24{,}000\ \mu\text{m}^2$, $t = t_{\text{ox}} = 0.8\ \mu\text{m}$, $s = 0.1\text{--}10\ \mu\text{m}$ | $2.3\times$ at $s=0.6\ \mu\text{m}$; $\sim 5.3\times$ at $s=0.1\ \mu\text{m}$ | Modest $Q$ degradation (short thin fingers) | Low $L_s$ (randomized current flow) | $+15\%$ higher $C$ than equal-area, equal-perimeter interdigitated capacitor |
| **Simulated Fractal ($D = 1.80$)** (Fig. 9) | Area $= 24{,}000\ \mu\text{m}^2$, $t = t_{\text{ox}} = 0.8\ \mu\text{m}$, $s = 0.1\text{--}10\ \mu\text{m}$ | $>10\times$ at $s \lesssim 0.2\ \mu\text{m}$; $\sim 16.5\times$ at $s=0.1\ \mu\text{m}$ | Higher $r_s$ vs. $D=1.63$ (density vs. $Q$ trade-off) | Low $L_s$ | Higher perimeter density via larger fractal dimension $D$ |
| **Interdigitated Capacitor** (Fig. 10, [2], [7]) | Simulated at equal area & perimeter to $D=1.63$ fractal | $15\%$ lower $C$ than $D=1.63$ fractal | Higher via $r_s$ vs. woven | Higher $L_s$ (unidirectional stub currents) | More vulnerable to directional etching nonuniformity |
| **Woven Structure** (Fig. 11) | Orthogonal M1/M2 lines + vias | Lower density than interdigitated at same pitch (less vertical flux) | Lower via $r_s$ than interdigitated | Lower $L_s$, higher $f_{\text{res}}$ than interdigitated | Alternating current directions cancel magnetic flux; easier cross-connection |
| **Conventional Metal-to-Metal Parallel-Plate** | Standard digital CMOS (baseline) | $1.0\times$ baseline (low density, worsens with scaling) | High $Q$ | Low | Larger bottom-plate area/parasitic; relies on poorly controlled vertical $t_{\text{ox}}$ |

## Figures

### Figure 1: Effect of scaling on lateral flux capacitors (a) before scaling and (b) after scaling.

![Figure 1](./figures/figure_01.png)

*Page 2. Interpretation: Cross-sectional schematic showing that reducing horizontal metal spacing $s$ while keeping metal thickness $t$ roughly constant substantially increases lateral electric-field flux and capacitance per unit area.*

### Figure 2: Vertical flux versus lateral flux. (a) A standard parallel-plate structure and (b) cross-connected metal layers.

![Figure 2](./figures/figure_02.png)

*Page 2. Interpretation: Illustrates how partitioning parallel plates into cross-connected alternating segments across two metal layers adds lateral fringing flux to vertical flux to increase total capacitance density.*

### Figure 3: Ratio of metal thickness to horizontal metal spacing versus technology (channel length).

![Figure 3](./figures/figure_03.png)

*Page 2. Interpretation: Empirical technology trend (from [3]–[5]) showing $t/s$ increasing from roughly $0.4$ at $1.5\ \mu\text{m}$ to $1.4\text{--}1.7$ at $0.2\text{--}0.25\ \mu\text{m}$, confirming that lateral flux dominates in scaled CMOS.*

### Figure 4: Construction of a Koch curve. (a) An initiator, (b) a generator, and (c) the first step of the process.

![Figure 4](./figures/figure_04.png)

*Page 2. Interpretation: Shows recursive fractal boundary generation starting from an $M=4$ square initiator and an $N=8$, $r=1/4$ generator ($D = 1.5$), preserving enclosed area while multiplying perimeter.*

### Figure 5: A Koch island with $M = 4$, $N = 32$, and $r = 1/8$.

![Figure 5](./figures/figure_05.png)

*Page 3. Interpretation: Higher-complexity self-similar Koch island ($D = 1.667$) demonstrating how recursive boundary refinement packs a very large perimeter into a bounded two-dimensional footprint.*

### Figure 6: Three-dimensional representation of a fractal capacitor using a single metal layer.

![Figure 6](./figures/figure_06.png)

*Page 3. Interpretation: 3-D view of a square-footprint single-metal-layer fractal capacitor whose two terminals interlock across a fractal gap without requiring an extra metal layer for terminal routing.*

### Figure 7: Reduction of the bottom-plate parasitic capacitance.

![Figure 7](./figures/figure_07.png)

*Page 4. Interpretation: Cross-section showing electric field lines from a lower-layer plate terminating on the adjacent opposite-polarity plate rather than the substrate, converting bottom-plate parasitics into useful capacitance.*

### Figure 8: Fractal dimension of (a) is smaller than that of (b).

![Figure 8](./figures/figure_08.png)

*Page 4. Interpretation: Visual comparison of two interlocked fractal layouts illustrating that higher fractal dimension (b) achieves denser boundary folding and higher capacitance per unit area than lower fractal dimension (a).*

### Figure 9: Boost factor versus lateral spacing.

![Figure 9](./figures/figure_09.png)

*Page 4. Interpretation: Simulated capacitance boost factor $C_{\text{total}}/C_{\text{parallel}}$ versus minimum horizontal spacing ($0.1\text{--}10\ \mu\text{m}$) for $D=1.63$ and $D=1.80$ ($\text{Area}=24{,}000\ \mu\text{m}^2$, $t=t_{\text{ox}}=0.8\ \mu\text{m}$), highlighting the fabricated point at $(0.6\ \mu\text{m}, 2.3\times)$ and $>10\times$ potential below $0.2\ \mu\text{m}$.*

### Figure 10: An interdigitated capacitor.

![Figure 10](./figures/figure_10.png)

*Page 5. Interpretation: Planar interdigitated finger capacitor layout used as a baseline; unidirectional finger currents increase series inductance and smooth edges yield $15\%$ lower capacitance than an equal-perimeter $D=1.63$ fractal.*

### Figure 11: A woven structure.

![Figure 11](./figures/figure_11.png)

*Page 5. Interpretation: Orthogonal Metal 1 / Metal 2 woven mesh with alternating terminal stripes and vias that cancels series inductance and eases via routing, at the cost of lower capacitance density than interdigitated fingers.*

### Figure 12: Overview of LGFC, the layout generator for fractal capacitors.

![Figure 12](./figures/figure_12.png)

*Page 5. Interpretation: CAD workflow diagram showing LGFC combining a technology file, fractal library, and user input to generate layouts, reports, and 3-D field-solver inputs for extracting $C$, $L_s$, and $r_s$.*

### Figure 13: Die micrograph of a prototype fractal capacitor.

![Figure 13](./figures/figure_13.png)

*Page 5. Interpretation: Optical die photograph of the fabricated 5-metal-layer Koch-island fractal capacitor ($24{,}000\ \mu\text{m}^2$, $0.6\ \mu\text{m}$ spacing, 4 cross-coupled body layers plus M5 feed lines).*

### Figure 14: Two-port network measurements.

![Figure 14](./figures/figure_14.png)

*Page 6. Interpretation: Measured $|Y_{12}|$ from $0.2\text{--}10\ \text{GHz}$ using Cascade probes alongside the best-fit RLC curve, showing capacitive $1/\omega$-like rise and self-resonance at $f_{\text{res}} = 3.7\ \text{GHz}$.*

### Figure 15: Best fit parameters.

![Figure 15](./figures/figure_15.png)

*Page 6. Interpretation: Extracted two-port lumped equivalent circuit for the prototype fractal capacitor with $C = 5.5\ \text{pF}$, $C_b = 0.3\ \text{pF}$ per terminal, $L_s = 0.34\ \text{nH}$, and $r_s = 1.3\ \Omega$.*

### Figure 16: Measurement sites across the wafer.

![Figure 16](./figures/figure_16.png)

*Page 6. Interpretation: Map of an 8-inch wafer showing the 15 probed die locations (minimum site spacing $22\ \text{mm}$) and identifying the 5 central sites within a $60 \times 60\ \text{mm}^2$ area.*

### Figure 17: Capacitance distribution across the wafer.

![Figure 17](./figures/figure_17.png)

*Page 6. Interpretation: Histogram of measured capacitance across the 15 wafer sites ($m = 5.5\ \text{pF}$, $\sigma = 83\ \text{fF}$ overall), showing the 5 central sites tightly clustered around $5.4\ \text{pF}$ with $\sigma_{\text{central}} = 9.4\ \text{fF}$ ($<0.2\%$) and higher values toward the wafer perimeter.*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | LGFC CAD tool described (inputs: technology file, fractal library, user area/shape; exports layout, report, and Maxwell 3-D file); source code not publicly released |
| Data | Measured $Y_{12}$ curves and 15-site wafer histogram shown in Figs. 14 and 17; raw S-parameter / wafer data files not reported |
| Supplement | Not reported |

## References

1. J. N. Burghartz, M. Soyeur, K. A. Jenkins, M. Kies, M. Dolan, K. J. Stein, J. Malinowski, and D. L. Harame, "Integrated RF components in a SiGe bipolar technology," *IEEE J. Solid-State Circuits*, vol. 32, pp. 1440–1445, Sept. 1997 DOI: not found `[error]`
2. O. E. Akcasu, "High capacitance structures in a semiconductor device," U.S. Patent 5 208 725, May 1993 DOI: not found `[error]`
3. M. Bohr, "Interconnect scaling—The real limiter to high performance ULSI," in *Int. Electron Devices Meeting Tech. Dig.*, 1995, pp. 241–244 DOI: not found `[error]`
4. M. Bohr, S. S. Ahmed, S. U. Ahmed, M. Bost, T. Ghani, J. Greason, R. Hainsey, C. Jan, P. Packan, S. Sivakumar, S. Thompson, J. Tsai, and S. Yang, "A high performance 0.25 μm logic technology optimized for 1.8 V operation," in *Int. Electron Devices Meeting Tech. Dig.*, 1996, pp. 847–850 DOI: [10.1109/iedm.1996.554112](https://doi.org/10.1109/iedm.1996.554112) `[resolved]`
5. S. Venkatesan, A. V. Gelatos, V. Misra, B. Smith, R. Islam, J. Cope, B. Wilson, D. Tuttle, R. Cardwell, S. Anderson, M. Angyal, R. Bajaj, C. Capasso, P. Crabtree, S. Das, J. Farkas, S. Filipiak, B. Fiordalice, M. Freeman, P. V. Gilbert, M. Herrick, A. Jain, H. Kawasaki, C. King, J. Klein, T. Lii, K. Reid, T. Saaranen, C. Simpson, T. Sparks, P. Tsui, R. Venkatraman, D. Watts, E. J. Witzman, R. Woodruff, I. Yang, N. Bhat, G. Hamilton, and Y. Yu, "A high performance 1.8 V, 0.20 μm CMOS technology with copper metallization," *Int. Electron Devices Meeting Tech. Dig.*, 1997, pp. 769–772 DOI: [10.1109/iedm.1997.650495](https://doi.org/10.1109/iedm.1997.650495) `[resolved]`
6. B. B. Mandelbrot, *The Fractal Geometry of Nature*. New York: Freeman, 1983 DOI: not found `[error]`
7. E. Pettenpaul, H. Kapusta, A. Weisgerber, H. Mampe, J. Luginsland, and I. Wolff, "Models of lumped elements on GaAs up to 18 GHz," *IEEE Trans. Microwave Theory Tech.*, vol. 36, pp. 294–304, Feb. 1988 DOI: not found `[error]`
8. Ansoft Corp., *Maxwell 3D Parameter Extractor*, 1997 DOI: not found `[error]`
## Extraction notes

- Pass 0: scaffold; extract figures/tables; `audit_manifest.json` generated (7 pages, 17 figures, 0 tables).
- Pass 0.5: `verify_caption_crops.py` passed with exit code 0 (`Caption-crop verification OK`).
- Pass 1: initial draft (UTF-8) written from PDF text and full-page PNG renders (`audit_pages/page01_render.png`–`page07_render.png`) to recover math symbols/equations dropped in raw PDF text extraction.

### Pass 2 audit log:

- Page 1: fig_caps=[] table_caps=[] raster_imgs=[]; Pass 2 — captured title, full author list/IEEE grades, Stanford/Caltech/TI/Proxim affiliations, JSSC Vol. 33 No. 12 pp. 2035–2041 (Dec. 1998), PII `S 0018-9200(98)08864-7`, Abstract (`0.6-μm` spacing, `2.3x` boost, `>10x` scaling potential, CAD tool), Section I comparison of 4 capacitor types (double-poly/MIM [1]), and Section II start ($s$, $t$, $t_{\text{ox}}$).
- Page 2: fig_caps=[1, 2, 3, 4] table_caps=[] raster_imgs=6; Pass 2 — added Figs. 1–4 embeddings and captions, lateral-vs-vertical flux discussion ([2]), $t/s$ technology trend ([3]–[5]), Section III fractal initiator/generator definitions ($M=4, N=8, r=1/4$), and Eq. (1) $D = \log(N)/\log(1/r)$ (plus [6]).
- Page 3: fig_caps=[5, 6] table_caps=[] raster_imgs=2; Pass 2 — added Figs. 5–6 embeddings and captions, $D=1.5$ (Fig. 4c) and $D=1.667$ (Fig. 5), Eqs. (2)–(5) ($P_0 = k\sqrt{A}$, $k=4$ / $2\sqrt[4]{27}$, $P = k\sqrt{A}(Nr)^n$, $l = (k\sqrt{A}/M)r^n$, $P = (k^D / M^{D-1})(\sqrt{A})^D / l^{D-1}$), and Section IV start (shape flexibility, single-layer 3-D fractal, two mechanisms for bottom-plate parasitic reduction).
- Page 4: fig_caps=[7, 8, 9] table_caps=[] raster_imgs=4; Pass 2 — added Figs. 7–9 embeddings and captions, Fig. 9 EM simulation parameters ($D=1.63$ vs. $D=1.80$, Area $= 24{,}000\ \mu\text{m}^2$, $t = t_{\text{ox}} = 0.8\ \mu\text{m}$), $Q$ vs. density trade-off, lateral lithography matching vs. oxide thickness, and Section IV comparisons vs. interdigitated ([2], [7], $15\%$ lower $C$) and woven structures.
- Page 5: fig_caps=[10, 11, 12, 13] table_caps=[] raster_imgs=4; Pass 2 — added Figs. 10–13 embeddings and captions, woven vs. interdigitated via/density trade-off, Section V LGFC CAD flow ([8]), Section VI 5-metal-layer prototype details ($0.6\ \mu\text{m}$ lateral spacing, $0.8\ \mu\text{m}$ thickness/vertical spacing, $24{,}000\ \mu\text{m}^2$, 4 active layers + M5 routing), and Cascade two-port $Y_{12}$ measurement setup.
- Page 6: fig_caps=[14, 15, 16, 17] table_caps=[] raster_imgs=4; Pass 2 — added Figs. 14–17 embeddings and captions, $f_{\text{res}} = 3.7\ \text{GHz}$, best-fit RLC parameters ($C = 5.5\ \text{pF}$ vs. $5.4\ \text{pF}$ simulated, $L_s = 0.34\ \text{nH}$ with $0.3\ \text{nH}$ / $90\%$ stub inductance, $r_s = 1.3\ \Omega$ with $Q \approx 23$ at $1\ \text{GHz}$ and $80\%$ from vias/stubs, $C_b = 0.3\ \text{pF}$ from $Y_{11}-Y_{12}$, $2.3\times$ density boost), 8-inch wafer distribution across 15 sites ($\ge 22\ \text{mm}$ pitch, $m=5.5\ \text{pF}$, $\sigma=83\ \text{fF}$; 5 central sites in $60\times 60\ \text{mm}^2$ with $\sigma_{\text{central}} = 9.4\ \text{fF} < 0.2\%$), and Section VII Conclusion.
- Page 7: fig_caps=[] table_caps=[] raster_imgs=5; Pass 2 — captured Acknowledgment (D. K. Shaeffer, H. Rategh) and all 8 bibliography entries [1]–[8] (5 author biography portraits on page 7 account for `raster_image_count: 5`).

### Pass 3 accuracy audit:

- Verified: Checked every page render (`page01_render.png`–`page07_render.png`) against `analysis.md` to restore symbols dropped in PDF text extraction ($Q$, $s$, $t$, $t_{\text{ox}}$, $\mu\text{m}$, $\Omega$, $Y_{12}$, $Y_{11}$, and Eqs. (1)–(5)); verified author names, order, and affiliations against Page 1; verified paper DOI `10.1109/4.735545` via Crossref; verified all 17 figure captions verbatim against `audit_manifest.json` and page renders; verified all numeric measurements ($5.5\ \text{pF}$, $5.4\ \text{pF}$, $0.3\ \text{pF}$, $0.34\ \text{nH}$, $0.3\ \text{nH}$, $1.3\ \Omega$, $Q \approx 23$ @ $1\ \text{GHz}$, $f_{\text{res}} = 3.7\ \text{GHz}$, $2.3\times$ boost, $24{,}000\ \mu\text{m}^2$, $0.6\ \mu\text{m}$/$0.8\ \mu\text{m}$, $15\%$ interdigitated penalty, $\sigma = 83\ \text{fF}$, $\sigma_{\text{central}} = 9.4\ \text{fF} < 0.2\%$, $22\ \text{mm}$ site spacing, $60 \times 60\ \text{mm}^2$ central zone) directly against Pages 4–6 and Figs. 9, 14–17; verified `tables_manifest.json` is empty (`verify_table_extraction.py` returned 0 tables) and documented compiled metrics in Benchmarks and tables.
- Corrected: Cleaned PDF ligature artifacts (`ﬁ` -> `fi`, `ﬂ` -> `fl`), fixed Reference [5] PDF OCR/typo `N> Bhat` to `N. Bhat`, and replaced broken extracted equation blanks with exact LaTeX equations read from the page 2–3 renders.

### Pass 3: Figure selection

Reviewed every candidate under `figures/candidates/` against `audit_pages/page02_render.png`–`page06_render.png` and confirmed `c_column_raster` via `select_figure.py` for all 17 figures (no `auto_heuristic_pending_agent_review` remaining):

- Fig. 1: `c_column_raster` — crisp single-column schematic + full caption `(a)` and `(b)` with clean margins.
- Fig. 2: `c_column_raster` — complete cross-connected layers diagram + caption, tighter horizontal crop than `a_column_vector`.
- Fig. 3: `c_column_raster` — complete $t/s$ vs. technology plot + legend + full caption.
- Fig. 4: `c_column_raster` — complete Koch initiator/generator/step-1 diagram + caption.
- Fig. 5: `c_column_raster` — full Koch island artwork + caption; slightly more top headroom than `e_near_caption_drawing` (`y0=40.0` vs. `41.58`).
- Fig. 6: `c_column_raster` — full 3-D single-layer fractal diagram + caption; slightly more top headroom than `e_near_caption_drawing`.
- Fig. 7: `c_column_raster` — complete bottom-plate parasitic reduction diagram + caption.
- Fig. 8: `c_column_raster` — both `(a)` and `(b)` fractal dimension panels + caption, clean column crop.
- Fig. 9: `c_column_raster` — complete boost-factor plot + legend + callout + caption.
- Fig. 10: `c_column_raster` — complete interdigitated capacitor diagram + caption; slightly more top headroom than `e_near_caption_drawing`.
- Fig. 11: `c_column_raster` — complete woven structure + Metal 1/2 labels + Terminal 1/2/Via legend + caption.
- Fig. 12: `c_column_raster` — complete LGFC flowchart + caption; slightly more top headroom than `e_near_caption_drawing`.
- Fig. 13: `c_column_raster` — full die micrograph + caption, tight horizontal fit.
- Fig. 14: `c_column_raster` — complete $|Y_{12}|$ measurement & RLC fit plot + $f_{\text{res}}=3.7\ \text{GHz}$ label + caption.
- Fig. 15: `c_column_raster` — complete RLC equivalent circuit + all four fitted values + caption.
- Fig. 16: `c_column_raster` — complete 8-inch wafer map + `Central Sites` callouts + `22mm`/`8"` dimensions + caption.
- Fig. 17: `c_column_raster` — complete wafer capacitance histogram + `m=5.5pF`/`\sigma=83fF` annotations + caption.
