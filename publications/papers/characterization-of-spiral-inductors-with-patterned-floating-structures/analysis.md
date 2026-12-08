# Characterization of Spiral Inductors With Patterned Floating Structures

## Bibliographic information

| Field | Value |
|-------|-------|
| Title | Characterization of Spiral Inductors With Patterned Floating Structures |
| Authors | Chiaming Alex Chang, Sung-Pi Tseng, Jun Yi Chuang, Shiue-Shr Jiang, and J. Andrew Yeh |
| Affiliations | Chiaming Alex Chang, Sung-Pi Tseng: Institute of Electronics Engineering, National Tsing Hua University, Hsinchu, Taiwan 300, R.O.C.; Jun Yi Chuang, Shiue-Shr Jiang, J. Andrew Yeh: Institute of Microelectromechanical Systems, National Tsing Hua University, Hsinchu, Taiwan 300, R.O.C. |
| Venue | IEEE Transactions on Microwave Theory and Techniques (IEEE TMTT) |
| Venue type | journal |
| Year | 2004 |
| Volume / issue / pages | Vol. 52, No. 5, pp. 1375–1381 (May 2004) |
| Paper DOI | [10.1109/TMTT.2004.827002](https://doi.org/10.1109/TMTT.2004.827002) |
| arXiv | Not applicable |
| URL | https://ieeexplore.ieee.org/document/1294891 |
| Keywords | Floating structures, inductor, metal pole, model, patterned trench isolation |
| Open access | No (IEEE subscription / licensed download) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- **Problem:** On-chip spiral inductors in standard RF CMOS technologies suffer from low quality factor ($Q$) due to resistive metal-line losses (including skin effect) and magnetic eddy-current/parasitic losses in the conductive silicon substrate, while conventional substrate-isolation fixes often require non-CMOS-compatible processes or suffer from potential uncertainty if grounded shields are poorly terminated.
- **Method:** Fabricate three identical 4.5-turn Metal 5/Metal 4 square spiral inductors in TSMC 0.25-$\mu$m 1P5M CMOS mixed-signal technology—a reference inductor (`Ind-R`), an inductor with underneath Metal 1 + VIA12 floating metal poles (`Ind-M`), and an inductor with patterned trench isolation plus alternating floating p-well/n-well p/n junctions (`Ind-T`)—measure deembedded S-parameters on-wafer, and extract physical parameters using a fourth-order ladder-type lumped-element model.
- **Main result:** Patterned trench isolation with floating p/n junctions (`Ind-T`) increases $Q_{\max}$ by 17% (from 6.43 to 7.50 at 3.2 GHz) and boosts $f_{\text{res}}$ slightly (11.3 to 11.5 GHz) by increasing effective substrate resistance $R_{\text{sub}}$ (+24.7%, 600 to 748 $\Omega$) and reducing $C_{\text{sub}}$ (-33.1%, 100 to 66.9 fF). Floating metal poles (`Ind-M`) shift $f_{\max}$ from 3.20 to 3.00 GHz and $f_{\text{res}}$ from 11.3 to 10.5 GHz without degrading $Q_{\max}$ (6.59 vs. 6.43) by nearly doubling oxide coupling capacitance $C_{\text{ox}}$ (127 to 204 fF).
- **Why it matters:** Both floating structures are fully compatible with standard CMOS processes (requiring no post-processing MEMS etching, non-standard substrates, or ground-shield return routing) and offer independent physical knobs for tuning peak-$Q$/self-resonant frequency (`Ind-M`) or improving $Q$ via shallow trench isolation (`Ind-T`), while HFSS field simulations reveal that 90% of magnetic energy dissipates within 10 $\mu$m of the substrate surface (vs. ~2-$\mu$m trench depth).

## Problem statement

On-chip spiral inductors are indispensable passive components in RF front-end modules such as low-noise amplifiers (LNAs) and voltage-controlled oscillators (VCOs), yet their integration on standard silicon CMOS substrates is severely limited by low quality factor ($Q$). Low-$Q$ inductors dissipate excess energy and degrade circuit noise performance. Two dominant mechanisms degrade $Q$ in CMOS spiral inductors: (1) ohmic and skin-effect resistive loss in thin foundry metallization (typically 1–2 $\mu$m thick, thinner than twice the copper/gold skin depth below 6 GHz), and (2) substrate loss caused by magnetically induced eddy currents and capacitive/displacement coupling in the lossy silicon substrate.

Although prior solutions—such as replacing aluminum with thick copper/gold, using high-resistivity silicon/sapphire/SOI/glass/quartz substrates, MEMS substrate removal, low-$\kappa$ dielectrics (BCB, SiLK, polyimide), and patterned ground shields (PGS)—can improve $Q$, many of those approaches break compatibility with standard CMOS foundry flows, compromise mechanical robustness against vibration, or introduce ground-return routing and potential-uncertainty constraints. This paper investigates whether purely **floating** sub-inductor structures—completely compatible with standard 0.25-$\mu$m mixed-signal CMOS—can suppress substrate eddy-current loss or tune frequency response without altering the spiral geometry itself.

## Motivation

In RF CMOS integrated circuits, inductors occupy large silicon area and often bottleneck VCO phase noise, LNA noise figure, and transceiver power efficiency. Because standard foundry processes restrict available metal thicknesses and substrate resistivity, designers need passive-enhancement and frequency-tuning techniques that require zero process modifications or post-CMOS micromachining. Understanding the distinct physical mechanisms of floating metal poles versus patterned trench isolation with floating p/n junctions—and quantifying their impact on equivalent-circuit parameters ($C_{\text{ox}}$, $R_{\text{sub}}$, $C_{\text{sub}}$) and magnetic-field penetration depth—provides actionable CMOS layout guidance for RF passive design.

## Prior art

The paper surveys five categories of $Q$-enhancement techniques in RF ICs:

1. **Low-resistivity / thicker metallization:** Replacing aluminum with copper or gold [3]–[7] increases $Q$ from the 5–10 range to 15–25, and specialized thick-Cu add-on processes [8], [18], [19] mitigate skin-effect resistance when standard 1–2 $\mu$m foundry metals are thinner than double the skin depth below 6 GHz.
2. **High-resistivity or insulating substrates:** Highly resistive silicon, sapphire, glass, quartz, silicon-on-glass (SOG), silicon-on-quartz (SOQ), and silicon-on-insulator (SOI) [5], [9]–[13] raise substrate resistivity, but are often incompatible or costly relative to standard bulk CMOS.
3. **Substrate removal and bulky n-wells:** Post-process substrate etching/cavities [3], [4], [14] reduce substrate loss and parasitics, at the cost of poor vibration resistance and CMOS integration complexity. Bulky n-wells in grounded p-substrates [15] reduce loss partially, though eddy currents still circulate within the n-well and p-substrate.
4. **Patterned ground shields (PGS) and low-$\kappa$ dielectrics:** Patterned ground planes [2], [16], [17] interrupt substrate eddy currents, while low-$\kappa$ intermetal dielectrics such as polyimide, SiLK, and BCB [6], [8], [19] cut oxide/inter-layer parasitics.
5. **Equivalent-circuit and deembedding foundations:** The authors adopt the quality-factor formulation of O [20], reference 4.5-turn spiral geometry from Park et al. [21], open-pad $Y$-parameter deembedding from Vandamme et al. [22], and the fourth-order ladder skin-effect network of Kim and Neikirk [23]. Unlike grounded PGS [16], [17], the proposed structures are electrically **floating** (characterized by potential uncertainty relative to ground planes) and do not require an explicit low-impedance ground return path.

## Category of work

Primary: `circuit-design`  
Secondary: `measurement-characterization`  
Note: On-chip RF CMOS spiral inductor passive design with patterned floating structures (metal poles and trench-isolated p/n wells) plus S-parameter deembedding and fourth-order ladder equivalent-circuit parameter extraction.

## Method / approach

The authors design, fabricate, measure, and model three spiral inductors with identical top-metal spiral geometry in TSMC 0.25-$\mu$m 1P5M CMOS mixed-signal technology:

1. **Reference inductor (`Ind-R`):** A standard 4.5-turn square spiral inductor implemented in Metal 5 ($1.5\,\mu\text{m}$ Al) with an underpass interconnection in Metal 4 ($0.57\,\mu\text{m}$ Al), separated from the p-type silicon substrate by approximately $7.1\,\mu\text{m}$ of $\text{SiO}_2$ ($0.8\,\mu\text{m}$ + $4 \times 1.57\,\mu\text{m}$ in Fig. 4). Spiral dimensions: $N = 4.5$ turns, strip width $w = 14\,\mu\text{m}$, turn spacing $s = 3\,\mu\text{m}$, outermost strip length $a = 200\,\mu\text{m}$, Metal 5 thickness $t = 1.5\,\mu\text{m}$.
2. **Floating metal poles (`Ind-M`):** Identical spiral above an array of electrically floating metal poles formed using Metal 1 ($0.5\,\mu\text{m}$ thick per Fig. 4 caption; $0.57\,\mu\text{m}$ labeled in Fig. 4 drawing) and VIA12 ($1\,\mu\text{m}$ thick per caption). Each pole is $3\,\mu\text{m} \times 3\,\mu\text{m}$ in plan view, arrayed with $2\,\mu\text{m}$ spacing. The poles confine induced eddy currents to small closed loops within individual poles, reducing eddy-current loss while simultaneously increasing capacitive coupling ($C_{\text{ox}}$) between the spiral and substrate.
3. **Patterned trench isolation with floating p/n junctions (`Ind-T`):** Identical spiral above alternating $1.5\,\mu\text{m}$-wide p-well and n-well strips separated by $1.5\,\mu\text{m}$-wide $\text{SiO}_2$ trench isolation, patterned perpendicular to the eddy-current flow path (Fig. 3). In the p-type substrate, the p-well and n-well form vertical $\text{p}^+\text{--p}$ potential droppers and $\text{n}^+\text{--p}$ junctions that block displacement current and slice eddy-current loops, increasing effective substrate resistance ($R_{\text{sub}}$) and lowering substrate shunt capacitance ($C_{\text{sub}}$).

**Quality factor and resonant frequency definitions:**

$$Q = -\frac{\text{Im}(Y_{11})}{\text{Re}(Y_{11})} = 2\omega \frac{|W_m| - |W_e|}{P_{\text{diss}}}$$

$$f_{\text{res}} \approx \frac{1}{2\pi \sqrt{L_{\text{eff}} C_{\text{eff}}}}$$

where $Y_{11}$ is the short-circuit input admittance, $W_m$ is average magnetic energy, $W_e$ is average electric energy, $P_{\text{diss}}$ is power dissipation, and $L_{\text{eff}}$, $C_{\text{eff}}$ are effective inductance and capacitance.

**Deembedding and fourth-order ladder-type equivalent circuit:**

- On-wafer $S$-parameters of the DUT and an identical open-pad dummy structure are converted to $Y$-parameters ($Y_{\text{DUT}}$ and $Y_{\text{PAD}}$), and pad parasitics are removed via $Y_{\text{ind}} = Y_{\text{DUT}} - Y_{\text{PAD}}$ (Fig. 5).
- Because a single-$\pi$ model cannot capture high-frequency skin effect, a **fourth-order ladder-type lumped-element model** (Fig. 8, following [23]) is fitted to the deembedded data: series elements $R_p$, $L_p$ with parallel ladder branches $(L_1, R_1)$, $(L_2, R_2)$, $(L_3, R_3)$ capture frequency-dependent skin-effect impedance; shunt-to-port parallel capacitance $C_p$ models inter-turn/underpass electric energy; and symmetric substrate networks at both ports model oxide coupling ($C_{\text{ox}}$) in series with parallel substrate $C_{\text{sub}} \parallel R_{\text{sub}}$.
- **3D EM verification:** Ansoft *Maxwell3D* simulates DC coupling capacitance $C_{\text{ox}}$ for `Ind-M` and `Ind-R`, while Ansoft *HFSS* simulates magnetic-field intensity ($H$) depth profile into the silicon substrate ($10\,\mu\text{m}$ and $100\,\mu\text{m}$ depths).

## Experimental setup

- **Process node & stack:** TSMC 0.25-$\mu$m 1P5M CMOS mixed-signal technology (1 polysilicon, 5 aluminum layers, $\text{SiO}_2$ intermetal dielectric). Total oxide height under Metal 5 $\approx 7.1\,\mu\text{m}$ (Fig. 4 shows $0.8\,\mu\text{m} + 4 \times 1.57\,\mu\text{m} = 7.08\,\mu\text{m}$).
- **Test structures (DUTs):** `Ind-R` (reference), `Ind-M` (Metal 1 + VIA12 floating poles, $3\,\mu\text{m} \times 3\,\mu\text{m}$, $2\,\mu\text{m}$ spacing), and `Ind-T` ($1.5\,\mu\text{m}$ p-well / $1.5\,\mu\text{m}$ n-well strips separated by $1.5\,\mu\text{m}$ trench isolation, ~2 $\mu$m estimated trench depth). Open probing pad dummy for deembedding.
- **Measurement equipment:** On-wafer probing with an HP8510C vector network analyzer (VNA) and coplanar ground–signal–ground (GSG) probes over 0.1–10+ GHz (Fig. 7 plots $Q$ from near 0.1 to 10.1 GHz).
- **EM simulators:** Ansoft *Maxwell3D* (DC oxide coupling capacitance $C_{\text{ox}}$ extraction) and Ansoft *HFSS* (3D magnetic-field depth profile in substrate).
- **Metrics:** $S_{11}$ and $S_{21}$ Smith-chart model-to-measurement correlation, $Q(f)$, $Q|_{3.2\text{ GHz}}$, $Q_{\max}$, frequency at peak quality factor ($f_{\max}$), self-resonant frequency ($f_{\text{res}}$), and extracted ladder-model parameters ($L_p$, $R_p$, $C_p$, $C_{\text{ox}}$, $R_{\text{sub}}$, $C_{\text{sub}}$).

## Results summary

- **Quality factor & resonant frequency (measured, Fig. 7 and Table II):**
  - `Ind-R`: $Q_{\max} = 6.43$ at $f_{\max} = 3.20\,\text{GHz}$, $f_{\text{res}} = 11.3\,\text{GHz}$.
  - `Ind-M`: $Q_{\max} = 6.59$ at $f_{\max} = 3.00\,\text{GHz}$ ($Q|_{3.2\text{ GHz}} = 6.47$), $f_{\text{res}} = 10.5\,\text{GHz}$. Thus floating metal poles shift $f_{\max}$ down by 0.20 GHz (-6.25%) and $f_{\text{res}}$ down by 0.8 GHz (-7.1%) while keeping $Q_{\max}$ slightly higher/comparable (+2.5% relative to `Ind-R`).
  - `Ind-T`: $Q_{\max} = 7.50$ at $f_{\max} = 3.20\,\text{GHz}$, $f_{\text{res}} = 11.5\,\text{GHz}$. This represents an absolute $Q_{\max}$ gain of +1.07 (+16.6%, reported as ~17%) over `Ind-R`, with virtually unchanged $f_{\max}$ and a slight +0.2 GHz increase in $f_{\text{res}}$.
- **Ladder-model parameter extraction (Table II & Fig. 6):**
  - Intrinsic spiral parameters are identical across all three inductors ($L_p = 4.12\,\text{nH}$, $R_p = 6.77\,\Omega$, $C_p = 10.0\,\text{fF}$; rounded in Section IV-D text as 4 nH, 6.8 $\Omega$, 10 fF), confirming that neither floating structure perturbs the spiral metal impedance itself, and Smith-chart $S_{11}/S_{21}$ fits closely match measurement.
  - For `Ind-M`, $C_{\text{ox}}$ increases from 127 fF (`Ind-R`) to 204 fF (+60.6%), while $R_{\text{sub}}$ remains 600 $\Omega$ and $C_{\text{sub}}$ changes minimally (100 to 94.0 fF). Ansoft *Maxwell3D* DC simulations give $C_{\text{ox}} = 214.7\,\text{fF}$ (`Ind-M`) vs. $123.6\,\text{fF}$ (`Ind-R`), closely corroborating the extracted values.
  - For `Ind-T`, $R_{\text{sub}}$ rises from 600 to 748 $\Omega$ (+24.7%, stated as 24% in Section V-B) and $C_{\text{sub}}$ drops from 100 to 66.9 fF (-33.1%, stated as 33%), while $C_{\text{ox}}$ rises modestly (127 to 144 fF).
- **Magnetic-field penetration (HFSS):** Simulated magnetic field intensity drops from 700 A/m at 10 $\mu$m substrate depth to 0.1 A/m at 100 $\mu$m depth, showing that approximately 90% of magnetic energy is dissipated within the top 10 $\mu$m of the substrate—far deeper than the estimated ~2-$\mu$m trench isolation depth, explaining why the $Q$ improvement is bounded at 17%.

## Contributions

- Implemented and experimentally characterized two CMOS-compatible floating sub-inductor patterns—floating metal poles (`Ind-M`) and patterned trench isolation with floating p/n junctions (`Ind-T`)—underneath identical 4.5-turn spiral inductors in TSMC 0.25-$\mu$m CMOS.
- Demonstrated that patterned trench isolation with floating p/n junctions increases $Q_{\max}$ by ~17% (6.43 to 7.50) by raising effective substrate resistance ($R_{\text{sub}}$) and reducing substrate capacitance ($C_{\text{sub}}$) without degrading $f_{\text{res}}$.
- Demonstrated that floating metal poles allow downward tuning of $f_{\max}$ (3.20 to 3.00 GHz) and $f_{\text{res}}$ (11.3 to 10.5 GHz) without hampering $Q_{\max}$ (6.59 vs. 6.43).
- Applied a fourth-order ladder-type lumped-element model to achieve close Smith-chart correlation with measured $S_{11}/S_{21}$ across all three topologies and isolated the physical parameter shifts ($C_{\text{ox}}$, $R_{\text{sub}}$, $C_{\text{sub}}$).
- Quantified via HFSS that ~90% of substrate magnetic-energy dissipation occurs within 10 $\mu$m of the silicon surface, identifying shallow (~2 $\mu$m) trench depth as the primary physical bottleneck limiting `Ind-T` $Q$ enhancement.

## Innovations

- **Decoupled floating-structure effects (Analysis):** Unlike patterned ground shields [16], [17] that require low-resistance ground connections and act solely as eddy-current/electric shields, this work demonstrates that electrically floating structures can serve two orthogonal roles depending on vertical placement: inter-metal floating poles (`Ind-M`) primarily modulate $C_{\text{ox}}$ to shift $f_{\max}$/$f_{\text{res}}$ while balancing eddy-current loss reduction against $W_e$ increase, whereas substrate-level trench/p-n-well grids (`Ind-T`) modulate $R_{\text{sub}}$ and $C_{\text{sub}}$ to raise $Q_{\max}$.
- **Dual eddy-current + displacement-current slicing in standard CMOS:** Combining $\text{SiO}_2$ trench isolation perpendicular to eddy-current loops with alternating floating p-well/n-well $\text{p}^+\text{--p}$ and $\text{n}^+\text{--p}$ junctions suppresses both lateral eddy-current circulation and vertical displacement current without requiring non-standard substrates or post-CMOS etching.
- **Skin-effect-aware physical attribution (Analysis):** Using a fourth-order ladder model rather than a single-$\pi$ model prevents skin-effect metal-loss errors from contaminating extracted substrate parameters ($R_{\text{sub}}$, $C_{\text{sub}}$, $C_{\text{ox}}$), enabling clean cross-topology comparison across identical spirals.

## Limitations and future work

- **Shallow trench depth:** Estimated trench isolation depth is only ~2 $\mu$m, whereas HFSS simulations show ~90% of magnetic energy is dissipated within 10 $\mu$m beneath the substrate surface; consequently, the ~2-$\mu$m trench cannot block deep substrate eddy currents. The authors state that deeper trench isolation combined with floating p/n junctions will enable higher inductor $Q$.
- **Unreported ladder skin-effect branch values (Analysis):** Although Fig. 8 shows branches $(L_1, R_1)$–$(L_3, R_3)$, Table II only lists $L_p$, $R_p$, $C_p$, $C_{\text{ox}}$, $R_{\text{sub}}$, and $C_{\text{sub}}$, omitting the extracted $(L_i, R_i)$ values and frequency-dependent fitting residuals.
- **Single spiral geometry and process node (Analysis):** Only one fixed 4.5-turn, $200\,\mu\text{m}$ aluminum spiral geometry in 0.25-$\mu$m CMOS is tested; scaling trends across inductance values, pole pitch/fill factor, well pitch, and modern copper BEOL processes are not explored.
- **Potential uncertainty and active-circuit coupling (Analysis):** The Introduction notes "potential uncertainty" as the key distinction between floating structures and ground planes, yet the paper does not test sensitivity to nearby aggressor signals, substrate bias, or large-signal VCO/LNA swing.

## Research opportunity

1. **Gap from prior art:** Patterned ground shields [16], [17] require explicit ground returns and introduce extra capacitive loading that lowers $f_{\text{res}}$, while bulky n-wells [15] still permit eddy currents inside the wells. Thick-Cu/MEMS cavity processes [3], [4], [8] achieve high $Q$ ($15\text{--}25$) but break standard CMOS compatibility.
2. **Gap from this paper:** The paper tests only one fixed pole geometry ($3 \times 3\,\mu\text{m}$, $2\,\mu\text{m}$ spacing on M1/VIA12) and one shallow (~2 $\mu$m) trench/well pitch ($1.5\,\mu\text{m}$), without combining `Ind-M` and `Ind-T`, without evaluating deep trench isolation (DTI) processes (e.g., BiCMOS/SiGe or SOI/CMOS with DTI > 5–10 $\mu$m), and without publishing full ladder $(L_i, R_i)$ extraction or 3D EM (openEMS/HFSS) parametric sweeps.
3. **Concrete opportunities:**
   - **Analysis (Deep-trench vs. shallow-trench parametric EM study):** Build a parametric 3D EM model (e.g., in openEMS) sweeping trench depth from 2 $\mu$m to 15 $\mu$m and well/trench pitch perpendicular to spiral turns to map the $Q_{\max}$ saturation curve against the 10-$\mu$m skin/penetration depth identified in Section V-B.
   - **Analysis (Hybrid `Ind-M` + `Ind-T` and multi-layer floating poles):** Evaluate whether multi-layer floating metal poles (e.g., M1+M2+M3) combined with patterned trench isolation can independently co-optimize $f_{\text{res}}$ (or $f_{\max}$ alignment to a target VCO band) while retaining the +17% $Q$ gain of `Ind-T`, and quantify whether floating metal poles on higher metal layers hurt $Q$ when $C_{\text{ox}}$ becomes excessive.
   - **Analysis (2-$\pi$ / ladder-model fitting for `inductor_pcell`):** Incorporate the fourth-order skin-effect ladder topology (Fig. 8) alongside standard 2-$\pi$ equivalent-circuit fitting in our `inductor_pcell` / openEMS extraction pipeline to improve wideband $S$-parameter accuracy above $f_{\max}$ where single-$\pi$ models diverge.
   - **Analysis (Floating potential & common-mode/substrate-noise isolation):** Simulate and measure substrate-noise coupling and common-mode rejection between adjacent inductors or active stages over patterned floating p/n trenches versus grounded PGS (extending [16], [17]).

## Pros and cons

### Pros

- **Clean controlled experiment:** All three inductors (`Ind-R`, `Ind-M`, `Ind-T`) share identical spiral geometry ($N=4.5$, $w=14\,\mu\text{m}$, $s=3\,\mu\text{m}$, $a=200\,\mu\text{m}$, Metal 5/Metal 4) on the same TSMC 0.25-$\mu$m CMOS run and use open-pad deembedding, isolating the effect of each floating structure cleanly.
- **100% standard-CMOS compatibility:** Both metal poles and STI/well patterning use standard foundry mask layers with no post-processing etching or exotic substrates.
- **Independent physical validation:** Lumped-element ladder extractions ($C_{\text{ox}} = 127\,\text{fF}$ vs. $204\,\text{fF}$) are corroborated against independent 3D electrostatic simulation (*Maxwell3D*: $123.6\,\text{fF}$ vs. $214.7\,\text{fF}$), and the `Ind-T` $Q$ ceiling is explained physically via *HFSS* magnetic-field depth profiling (90% dissipation within 10 $\mu$m vs. 2-$\mu$m trench).
- **Clear Smith-chart model-to-measurement fit:** Fourth-order ladder modeling reproduces measured $S_{11}$ and $S_{21}$ closely across all three topologies (Fig. 6).

### Cons

- **Analysis (Incomplete model transparency):** Table II omits the extracted ladder skin-effect parameters ($L_1, L_2, L_3, R_1, R_2, R_3$) and does not specify the exact optimization/extraction procedure used to fit Fig. 8, limiting direct SPICE reproduction of Fig. 6.
- **Analysis (Missing $L_{\text{eff}}(f)$ and $Q$ uncertainty/deembedding details):** The paper uses only open-pad deembedding ($Y_{\text{DUT}} - Y_{\text{PAD}}$) despite citing Vandamme's three-step deembedding paper [22] (which includes short/thru series parasitics), and does not plot extracted inductance $L_{\text{eff}}(f)$ vs. frequency or report wafer-to-wafer variation across multiple dies.
- **Analysis (Modest $Q$ improvement and unclear `Ind-M` tuning advantage):** A 17% $Q_{\max}$ gain (6.43 to 7.50) is helpful for Al CMOS spirals, but `Ind-M` only shifts $f_{\max}$ by 200 MHz (3.20 to 3.00 GHz) at the expense of lowering $f_{\text{res}}$ (11.3 to 10.5 GHz) and adding oxide capacitance—and tuning $f_{\max}$ downward by adding $C_{\text{ox}}$ is rarely desirable compared to resizing the spiral or adding MIM/varactor capacitance directly.
- **Analysis (Minor text inconsistencies in manuscript):** Section V-B says `Ind-T` improves by 17% "compared to the reference inductor Ind-M" (a typographical error for `Ind-R`, since 7.50/6.43 = +16.6% whereas 7.50/6.59 = +13.8%), and Fig. 4 labels Metal 1 as `0.57µm` in the diagram while its caption says `0.5-µm thick`.

## Benchmarks and tables

### Table I: LISTED PARAMETERS OF SPIRAL GEOMETRY

Source page 3.  
Data: [Image clip](./tables/table_i.png) (image-only table in source PDF; transcribed manually from `table_i.png`).  
Describes the fixed 4.5-turn square spiral geometry shared by `Ind-R`, `Ind-M`, and `Ind-T`.

| Parameters | Inductor |
|------------|----------|
| N | 4.5 |
| w ($\mu$m) | 14 |
| s ($\mu$m) | 3 |
| a ($\mu$m) | 200 |
| t ($\mu$m) | 1.5 |

*Table I footnotes:* `N`: number of turns; `w`: width of the metal strip; `s`: spacing between adjacent metal strip; `a`: outmost strip of the inductor; `t`: thickness of the metal strip.

### Table II: COMPARISON OF EXTRACTED VALUES OF INDUCTOR PARAMETERS FOR REFERENCE INDUCTOR (Ind-R), INDUCTOR WITH FLOATING METAL POLES (Ind-M), AND INDUCTOR WITH TRENCH ISOLATION (Ind-T)

Source page 5.  
Data: [Image clip](./tables/table_ii.png) (image-only table in source PDF; transcribed manually from `table_ii.png`).  
Compares extracted fourth-order ladder-model parameters and measured RF figures of merit across `Ind-R`, `Ind-M`, and `Ind-T`.

| Parameters | *Ind-R* | *Ind-M* | *Ind-T* |
|------------|---------|---------|---------|
| $L_p$ (nH) | 4.12 | 4.12 | 4.12 |
| $R_p$ ($\Omega$) | 6.77 | 6.77 | 6.77 |
| $C_p$ (fF) | 10.0 | 10.0 | 10.0 |
| $C_{\text{ox}}$ (fF) | 127 | 204 | 144 |
| $R_{\text{sub}}$ ($\Omega$) | 600 | 600 | 748 |
| $C_{\text{sub}}$ (fF) | 100 | 94.0 | 66.9 |
| $Q\rvert_{3.2\text{GHz}}$ | 6.43 | 6.47 | 7.50 |
| $Q_{\max}$ | 6.43 | 6.59 | 7.50 |
| $f_{\max}$ (GHz) | 3.20 | 3.00 | 3.20 |
| $f_{\text{res}}$ (GHz) | 11.3 | 10.5 | 11.5 |

## Figures

### Figure 1: Schematic of loss mechanism of magnetic energy due to the eddy current induced in a silicon substrate.

![Figure 1](./figures/figure_01.png)

*Page 2. Interpretation: Illustrates time-varying magnetic flux $B$ generated by the spiral inductor inducing circular eddy currents inside the finite-conductivity silicon substrate, causing resistive energy dissipation.*

### Figure 2: Schematic of floating metal poles and eddy current flowing within the metal poles.

![Figure 2](./figures/figure_02.png)

*Page 2. Interpretation: Shows the $3\,\mu\text{m} \times 3\,\mu\text{m}$ floating metal poles beneath the spiral windings constraining induced eddy currents into localized small closed loops within individual poles.*

### Figure 3: Schematic of patterned trench isolation with both p-wells and n-wells.

![Figure 3](./figures/figure_03.png)

*Page 2. Interpretation: Depicts alternating p-well and n-well strips separated by $\text{SiO}_2$ trench isolation oriented perpendicular to the eddy-current path so lateral current loops are sliced section by section.*

### Figure 4: Schematic of layers definitions of fabrication in this paper (not to scale) Metal 5 (1.5-$\mu$m thick) and Metal 4 (0.57-$\mu$m thick) are used in spiral inductors. Metal 1 (0.5-$\mu$m thick) and via12 (1-$\mu$m thick) are used in metal poles. Trench isolation inside silicon substrates is formed between the p-well and n-well.

![Figure 4](./figures/figure_04.png)

*Page 3. Interpretation: Cross-sectional stackup of the TSMC 0.25-$\mu$m 1P5M CMOS process showing Metal 5/Metal 4 spiral layers (~7.1 $\mu$m above substrate), Metal 1/Via12 floating poles, and P-well/N-well trench isolation in the p-type substrate (note diagram labels Metal 1 as 0.57 $\mu$m while caption states 0.5 $\mu$m).*

### Figure 5: Deembedding procedure: the DUT with pads minus open probing pads equals to the DUT itself.

![Figure 5](./figures/figure_05.png)

*Page 3. Interpretation: Visualizes the two-step open-pad $Y$-parameter deembedding subtraction ($Y_{\text{DUT}} - Y_{\text{PAD}}$) used to isolate the intrinsic spiral inductor response from GSG pad parasitics.*

### Figure 6: Correlation between modeling and measurement for the inductors. (a) Ind-R, (b) Ind-M, and (c) Ind-T in a Smith chart. The results shown in the upper half-plane and lower half-plane are $S_{11}$ and $S_{21}$, respectively.

![Figure 6](./figures/figure_06.png)

*Page 4. Interpretation: Smith-chart comparison demonstrating close agreement between measured $S_{11}$/$S_{21}$ and the fitted fourth-order ladder-type lumped-element model for all three inductors.*

### Figure 7: Measured quality factors ($Q$) of the reference inductor (Ind-R), inductor with floating metal poles (Ind-M), and inductor with trench isolation (Ind-T).

![Figure 7](./figures/figure_07.png)

*Page 4. Interpretation: Plots measured $Q$ versus frequency (0.1–10.1 GHz), showing `Ind-T` achieving $Q_{\max} = 7.50$ at 3.20 GHz (+17% over `Ind-R`'s 6.43) while `Ind-M` shifts $f_{\max}$ down to 3.00 GHz with $Q_{\max} = 6.59$.*

### Figure 8: Fourth-order ladder-type model for inductors.

![Figure 8](./figures/figure_08.png)

*Page 5. Interpretation: Circuit schematic of the symmetric fourth-order ladder-type equivalent circuit incorporating skin-effect ladder branches ($L_1\text{--}L_3$, $R_1\text{--}R_3$) alongside $R_p$, $L_p$, $C_p$, $C_{\text{ox}}$, $C_{\text{sub}}$, and $R_{\text{sub}}$.*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported |
| Data | Not reported (extracted model parameters for $L_p, R_p, C_p, C_{\text{ox}}, R_{\text{sub}}, C_{\text{sub}}$ reported in Table II; ladder branches $L_{1\text{--}3}, R_{1\text{--}3}$ not reported) |
| Supplement | Not reported |

## References

1. P. R. Gray and R. G. Meyer. "Future directions in silicon IC's for RF personal communications." *Proc. IEEE Custom Integrated Circuits Conf.*, pp. 83–90 (1995) DOI: not found `[error]`
2. J. N. Burghartz. "Progress in RF inductors on silicon—Understanding substrate losses." *Proc. IEEE Int. Electron Devices Meeting*, pp. 523–526 (1998) DOI: not found `[error]`
3. H. Jiang, Y. Wang, J.-L. A. Yeh, and N. C. Tien. "On-chip spiral inductors suspended over deep copper-lined cavities." *IEEE Trans. Microwave Theory Tech.*, vol. 48, pp. 2415–2423 (Dec. 2000) DOI: not found `[error]`
4. H. Jiang, J.-L. A. Yeh, Y. Wang, and N. C. Tien. "Electromagnetically shielded high-Q CMOS-compatible copper inductors." *IEEE Int. Solid-State Circuits Conf.*, pp. 330–331 (2000) DOI: not found `[error]`
5. J. N. Burghartz, D. C. Edelstein, K. A. Jenkins, and Y. H. Kwart. "Spiral inductors and transmission lines in silicon technology using copper-damascene interconnects and low-loss substrates." *IEEE Trans. Microwave Theory Tech.*, vol. 45, pp. 1961–1968 (Oct. 1997) DOI: not found `[error]`
6. X. Huo, K. J. Chen, and P. C. H. Chan. "Silicon-based high-Q inductors incorporating electroplated copper and low-K BCB dielectric." *IEEE Electron Device Lett.*, vol. 23, pp. 520–522 (Sept. 2002) DOI: not found `[error]`
7. K. Kamogawa, K. Nishikawa, I. Toyoda, T. Tokumitsu, and M. Tanaka. "A novel high-Q and wide-frequency-range inductor using Si 3-D MMIC technology." *IEEE Microwave Guided Wave Lett.*, vol. 9, pp. 16–18 (Jan. 1999) DOI: [10.1109/75.752110](https://doi.org/10.1109/75.752110) `[resolved]`
8. S. Jenei, S. Decoutere, K. Maex, and B. Nauwelaers. "Add-on Cu/SiLK module for high-Q inductors." *IEEE Electron Device Lett.*, vol. 23, pp. 173–175 (Apr. 2002) DOI: not found `[error]`
9. K. Benaissa, J.-Y. Yang, D. Crenshaw, B. Williams, S. Sridhar, J. Ai, G. Boselli, S. Zhao, S. Tang, S. Ashburn, P. Madhani, T. Blythe, N. Mahalingam, and H. Shichijo. "RF CMOS on high-resistivity substrates for system-on-chip applications." *IEEE Trans. Electron Devices*, vol. 50, pp. 567–576 (Mar. 2003) DOI: not found `[error]`
10. R. Dekker, P. Baltus, M. van Deurzen, W. v. d. Einden, H. Maas, and A. Wagemans. "An ultra low-power RF bipolar technology on glass." *Proc. IEEE Int. Electron Devices Meeting*, pp. 921–923 (1997) DOI: [10.1109/iedm.1997.650531](https://doi.org/10.1109/iedm.1997.650531) `[resolved]`
11. J. Burghartz, D. Edelstein, M. Soyuer, H. Ainspan, and K. Jenkins. "RF circuit design aspects of spiral inductors on silicon." *IEEE Int. Solid-State Circuits Conf.*, pp. 246–247 (1998) DOI: not found `[error]`
12. D. Hisamoto, S. Tanaka, T. Tanimoto, and S. I. Kimura. "Suspended SOI structure for advanced 0.1-um CMOS RF devices." *IEEE Trans. Electron Devices*, vol. 45, pp. 1039–1046 (May 1998) DOI: not found `[error]`
13. J. Kim, J.-O. Plouchart, N. Zamdmer, N. Fong, L.-H. Lu, Y. Tan, K. A. Jenkins, M. Shcrony, R. Groves, M. Kumar, and A. Ray. "High-performance three-dimensional on-chip inductors in SOI CMOS technology for monolithic RF circuit applications." *IEEE MTT-S Int. Microwave Symp. Dig.*, pp. 77–80 (2003) DOI: not found `[error]`
14. J. Y.-C. Chang, A. A. Abidi, and M. Gaitan. "Large suspended inductors on silicon and their use in a 2-um CMOS RF amplifier." *IEEE Electron Device Lett.*, vol. 14, pp. 246–248 (May 1993) DOI: [10.1109/55.215182](https://doi.org/10.1109/55.215182) `[resolved]`
15. C.-J. Chao, S.-C. Wong, C.-H. Kao, M.-J. Chen, L.-Y. Leu, and K.-Y. Chiu. "Characterization and modeling of on-chip spiral inductors for Si RFICs." *IEEE Trans. Semiconduct. Manufact.*, vol. 15, pp. 19–29 (Feb. 2002) DOI: [10.1109/tsm.2002.983440](https://doi.org/10.1109/tsm.2002.983440) `[resolved]`
16. C. P. Yue and S. S. Wong. "On-chip spiral inductors with patterned ground shields for Si-based RF IC's." *IEEE J. Solid-State Circuits*, vol. 33, pp. 743–752 (May 1998) DOI: not found `[error]`
17. S.-M. Yim, T. Chen, and K. K. O. "The effects of a ground shield on the characteristics and performance of spiral inductors." *IEEE J. Solid-State Circuits*, vol. 37, pp. 237–244 (Feb. 2002) DOI: not found `[error]`
18. J. Rogers, T. Liang, T. Smy, N. Tait, and G. Tarr. "A high Q on-chip Cu inductor post process for Si integrated circuits." *Proc. IEEE Int. Interconnect Technology Conf.*, pp. 239–241 (1999) DOI: not found `[error]`
19. S. Jenei, S. Decoutere, G. Winderickx, H. Struyf, Z. Tokei, I. Vervoort, I. Vos, P. Jaenen, L. Carbonell, B. De Jaeger, R. A. Donaton, S. Vanhaelemeersch, K. Maex, and B. Nauwelaers. "High-Q inductor add-on module in thick Cu/SILK single damascene." *Proc. IEEE Int. Interconnect Technology Conf.*, pp. 107–109 (2001) DOI: not found `[error]`
20. K. O. "Estimation methods for quality factors of inductors fabricated in silicon integrated circuit process technologies." *IEEE J. Solid-State Circuits*, vol. 33, pp. 1249–1252 (Aug. 1998) DOI: not found `[error]`
21. M. Park, S. Lee, C. S. Kim, H. K. Yu, and K. S. Nam. "The detailed analysis of high Q CMOS-compatible microwave spiral inductors in silicon technology." *IEEE Trans. Electron Devices*, vol. 45, pp. 1953–1959 (Sept. 1998) DOI: not found `[error]`
22. E. P. Vandamme, D. M. M. P. Schreurs, and C. van Dinther. "Improved three-step de-embedding method to accurately account for the influence of pad parasitics in silicon on-wafer RF test-structures." *IEEE Trans. Electron Devices*, vol. 48, pp. 737–742 (Apr. 2001) DOI: not found `[error]`
23. S. Kim and D. P. Neikirk. "Compact equivalent circuit model for the skin effect." *IEEE MTT-S Int. Microwave Symp. Dig.*, pp. 1815–1816 (1996) DOI: not found `[error]`
## Extraction notes

- Pass 0: scaffold; extracted 8 figures and 2 image-only tables (`table_i.png`, `table_ii.png`); `audit_manifest.json` generated (7 pages).
- Pass 0.5: `verify_caption_crops.py` initially failed on Fig. 7 (`c_column_raster` included last line of Fig. 6 caption at top edge); switched Fig. 7 to `e_near_caption_drawing` via `select_figure.py` and re-verified (`Caption-crop verification OK`).
- Pass 1: initial UTF-8 draft written with all 19 required sections, manual transcription of image-only Tables I and II, and 23 bibliographic references. Note that this 2004 IEEE PDF embeds inline math variables/subscripts (e.g., $Q_{\max}$, $f_{\max}$, $S_{11}$, $S_{21}$, $\mu\text{m}$, $L_p$, $R_p$, $C_p$, $C_{\text{ox}}$, $R_{\text{sub}}$, $C_{\text{sub}}$) as tiny raster bitmaps, so all math symbols and equations were read directly from `audit_pages/page*_render.png`.

### Pass 2 audit log:

- Page 1: Pending Pass 2 page-by-page audit.
- Page 2: Pending Pass 2 page-by-page audit.
- Page 3: Pending Pass 2 page-by-page audit.
- Page 4: Pending Pass 2 page-by-page audit.
- Page 5: Pending Pass 2 page-by-page audit.
- Page 6: Pending Pass 2 page-by-page audit.
- Page 7: Pending Pass 2 page-by-page audit.

### Pass 3 accuracy audit:

- Verified: Pending Pass 3 audit.
- Corrected: Pending Pass 3 audit.

### Pass 3: Figure selection

- Fig. 1 (`figure_01.png`): `c_column_raster` — clean single-column schematic and full caption with tight horizontal bounds.
- Fig. 2 (`figure_02.png`): `c_column_raster` — clean single-column schematic and full caption with tight horizontal bounds.
- Fig. 3 (`figure_03.png`): `c_column_raster` — clean single-column schematic and full caption with tight horizontal bounds.
- Fig. 4 (`figure_04.png`): `e_near_caption_drawing` — clean single-column layer schematic and full caption with tightest top margin.
- Fig. 5 (`figure_05.png`): `e_near_caption_drawing` — clean single-column deembedding diagram and full caption with tightest top margin.
- Fig. 6 (`figure_06.png`): `f_near_caption_full_drawing` — clean full-width 3-panel Smith chart and full caption with tight horizontal bounds.
- Fig. 7 (`figure_07.png`): `e_near_caption_drawing` — tight drawing near caption excludes Fig. 6 caption bleed at top.
- Fig. 8 (`figure_08.png`): `e_near_caption_drawing` — clean single-column ladder model schematic and full caption with tightest top margin.
