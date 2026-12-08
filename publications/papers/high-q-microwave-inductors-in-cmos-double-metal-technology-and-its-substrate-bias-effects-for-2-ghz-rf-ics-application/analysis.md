# High Q Microwave Inductors in CMOS Double-Metal Technology and Its Substrate Bias Effects for 2 GHz RF ICs Application

## Bibliographic information

| Field | Value |
|-------|-------|
| Authors | Min Park, Cheon Soo Kim, Jong Moon Park, Hyun Kyu Yu, and Kee Soo Nam |
| Affiliations | Semiconductor Technology Division, Electronics and Telecommunications Research Institute, 161 Kajong-Dong, Yusong-Gu, Taejon 305-350, KOREA |
| Venue | IEEE International Electron Devices Meeting (IEDM) Technical Digest |
| Venue type | conference |
| Year | 1997 |
| Volume / issue / pages | Session 3.3 (3.3.1–3.3.4), pp. 59–62 |
| Paper DOI | Not listed in PDF |
| arXiv | Not applicable |
| URL | Not listed in PDF |
| Keywords | Microwave inductors, CMOS double-metal, thick metal, high-resistivity silicon, substrate bias, quality factor |
| Open access | No (IEEE copyrighted: 0-7803-4100-7/97/$10.00 © 1997 IEEE) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- Demonstrates high-$Q$ microwave spiral inductors (up to $Q = 20.1$ at 3.25 GHz for an 11.9 nH circular spiral) fabricated using only standard CMOS double-metal (TiW/Al-1%Si/TiW) interconnection technology.
- Combines a thick Metal 2 (M2) process (1.1 to 4.1 um, etched using an oxide hard mask with >10:1 selectivity) with a high-resistivity (2 kOhm.cm) p-type silicon substrate.
- Introduces a reverse substrate bias technique applied to an n+ region surrounding a rectangular spiral inductor, widening the depletion region (~34 um at $V_{\text{rev}} = 5\text{ V}$) and enhancing $Q_{\max}$ by >30% on high-resistivity substrates (from 5.6 at 0 V to 7.1 at 12 V).
- Validates measured two-port S-parameters (up to 20 GHz) against a 7-element lumped equivalent circuit ($L, R, C_f, C_1, R_1, C_2, R_2$), showing that increased substrate resistances ($R_1, R_2$) are the dominant mechanism behind bias-induced $Q$ improvement.

## Problem statement

Integrating high-quality-factor ($Q$) microwave inductors on silicon in standard CMOS technology is difficult because of severe conductor series resistance and substrate eddy-current / dielectric losses, which degrade $Q$ at 2 GHz and above. Existing high-$Q$ solutions typically deviate from conventional CMOS double-metal integration by requiring specialized multi-metal Al stacks or Cu-damascene VLSI interconnect processes.

## Motivation

The rapid growth of wireless communications drives demand for fully integrated 2 GHz RF ICs on silicon. Achieving $Q$ values high enough to enter the performance domain of discrete inductors—without abandoning standard CMOS double-metal technology—is essential to enable low-cost, high-performance monolithic RF front-ends.

## Prior art

- **Early silicon RF/microwave inductors** [1–3]: Addressed silicon substrate losses and basic spiral inductor integration in CMOS/bipolar processes, establishing the baseline $Q$ bottleneck.
- **Multi-level Al and Cu-damascene interconnects** [4, 5]: Burghartz et al. used multi-metal Al interconnects and Cu-damascene VLSI processes to achieve high $Q$ values, typically favoring large-area inductors with fewer turns.
- **Authors' earlier high-resistivity and geometric studies** [6–8]: Demonstrated that high-resistivity silicon substrates (2 kOhm.cm) reduce substrate losses [6] and characterized geometric dependencies of $Q$ and $L$ at 2 GHz [7] in CMOS double-metal technology [8].
- **De-embedding methodology** [9]: van Wijnen et al. established open-pad Y-parameter subtraction for accurate on-wafer RF characterization.

## Category of work

Primary: `circuit-design`  
Secondary: `measurement-characterization`  
Note: Thick-metal CMOS double-metal spiral inductors on high-resistivity silicon with reverse substrate bias and lumped-element modeling for 2 GHz RF ICs.

## Method / approach

1. **Thick-metal CMOS double-metal process:** Fabricates spiral coils in Metal 2 (M2) using TiW/Al-1%Si/TiW interconnects with thicknesses of 1.1 um ($T_1$), 2.1 um ($T_2$), 3.1 um ($T_3$), and 4.1 um on 625-um-thick p-type silicon wafers. An oxide layer is used as a hard photomask during metal etching, achieving >10:1 etch selectivity between metal and oxide. Metal I / substrate spacing ($H_1$) is 1.2 um, and Metal II / substrate spacing ($H_2$) is 2.0 um.
2. **High-resistivity vs. low-resistivity substrates:** Compares 2 kOhm.cm high-resistivity p-Si substrates against conventional 16–22 Ohm.cm low-resistivity p-Si substrates.
3. **Geometric test suite:** Evaluates two inductor classes: `IND_A` (wide metal $W = 20$–$30\text{ um}$, fewer turns $N = 4$: C3006c, B2002c) and `IND_B` (narrower metal $W = 10\text{ um}$, more turns $N = 6$–$8$: C1002d, B1002e, C1002e), plus a circular spiral variant (`SC1002e`).
4. **Substrate bias technique:** Applies a reverse bias voltage ($V_{\text{rev}} = 0$ to $12\text{ V}$) to an $n^+$ guard/bias region surrounding a conventional rectangular spiral inductor (1.1-um-thick metal) to expand the depletion region under the coil (~34 um depletion width at $V_{\text{rev}} = 5\text{ V}$ on 2 kOhm.cm Si) and suppress substrate loss.
5. **Lumped-element equivalent circuit modeling:** Models two-port S-parameters using a 7-element pi-network (Fig. 5) consisting of series inductance $L$ and series resistance $R$, parallel fringing capacitance $C_f$, and shunt substrate branches $(C_1 \parallel R_1)$ and $(C_2 \parallel R_2)$ to ground.

## Experimental setup

- **Wafers / Technology:** 625-um-thick p-type Si wafers (16–22 Ohm.cm and 2 kOhm.cm) in standard CMOS double-metal TiW/Al-1%Si/TiW technology.
- **Measurement equipment:** On-wafer RF probes with an HP8510B Network Analyzer, two-port S-parameter measurements up to 20 GHz (Smith chart plotted 0.75 to 10.0 GHz).
- **De-embedding:** Y-parameter subtraction of an "open" pad pattern [7, 9].
- **Metrics:** Quality factor $Q$ vs. frequency, maximum quality factor $Q_{\max}$ and its frequency $f_{Q_{\max}}$, self-resonant frequency $f_{\text{res}}$, inductance $L$ (nH), series resistance $R$ (Ohm), and extracted lumped-element parameters ($C_f, C_1, C_2, R_1, R_2$).

## Results summary

- **Peak thick-metal performance:** For the circular spiral inductor `SC1002e` ($\alpha = 100\text{ um}, N = 8, W = 10\text{ um}, S = 2\text{ um}$) on 2 kOhm.cm Si, increasing M2 thickness from 1.1 um to 4.1 um boosts $Q_{\max}$ from 8.4 to 20.1 at 3.25 GHz (with $L \approx 11.9\text{ nH}$), matching Cu-damascene results while using only CMOS double-metal.
- **Thickness and geometry trends (Table III, Fig. 4):** Increasing M2 thickness from $T_1$ (1.1 um) to $T_3$ (3.1 um) consistently reduces $R$ and increases $Q_{\max}$ across all geometries (e.g., C1002e $R$ drops from 22.75 Ohm to 10.10 Ohm, raising $Q_{\max}$ from 6.5 to 15.9 at 3.25 GHz; B2002c reaches $Q_{\max} = 17.6$ at 11.25 GHz for $L = 1.96\text{ nH}$). At 2 GHz with 3.1-um M2, $Q$ ranges from 9.3 to 14.0 for $L = 2.98$ to $13.19\text{ nH}$ (excluding the 1.96 nH B2002c which peaks at 11.25 GHz and has $Q = 3.4$ at 2 GHz). Small-inductance, wide-metal `IND_A` structures show steep $Q_{\max}$ variation with $L$, whereas `IND_B` structures maintain flatter $Q_{\max}$ across 6.9–13.2 nH.
- **Substrate bias effect (Fig. 8, Table IV):** On the 2 kOhm.cm substrate with 1.1-um metal, increasing reverse bias $V_{\text{rev}}$ from 0 V to 12 V improves $Q_{\max}$ from 5.6 to 7.1 (>26.8% in Table IV; authors report "up to 30 %" / "more than 30 %" enhancement in text/Fig. 8), with the steepest gain at low bias (0–5 V). On the 16–22 Ohm.cm substrate, $Q_{\max}$ improves only slightly (around ~2.7 to ~3.1) because the depletion width is much smaller.
- **Equivalent circuit insight (Table IV):** As $V_{\text{rev}}$ increases from 0 V to 12 V, $L$ stays nearly constant (13.3 to 13.2 nH) and $f_{\text{res}}$ stays at 6.25 GHz, while substrate resistances $R_1$ (4.47 to 10.82 kOhm) and $R_2$ (1.93 to 6.51 kOhm) increase substantially, confirming that reduced substrate loss via depletion widening is the dominant mechanism.

## Contributions

- Fabricated high-$Q$ microwave spiral inductors (up to $Q = 20.1$ at 3.25 GHz for $L = 11.9\text{ nH}$) using only standard CMOS double-metal (TiW/Al-1%Si/TiW) interconnection technology by combining a thick-metal (up to 4.1 um) oxide-hard-mask process with a 2 kOhm.cm high-resistivity silicon substrate.
- Characterized the trade-off between metal thickness ($1.1$–$4.1\text{ um}$), spiral geometry (`IND_A`, `IND_B`, circular `SC1002e`), inductance ($1.94$–$13.20\text{ nH}$), and $Q$ from DC to 20 GHz.
- First reported the low-loss reverse substrate bias technique ($n^+$ bias ring around the spiral) to improve inductor $Q$ by up to ~30% on high-resistivity substrates.
- Extracted and verified a 7-element lumped equivalent circuit across bias voltages ($0$–$12\text{ V}$), isolating substrate resistance ($R_1, R_2$) enhancement as the primary physical cause of the $Q$ gain.

## Innovations

- **Oxide hard-mask thick-metal etching in standard double-metal CMOS:** Achieves >10:1 metal-to-oxide etch selectivity to pattern 3.1–4.1 um Al-1%Si coils without moving to Cu damascene or 3+ metal layers.
- **Active depletion-widening via $n^+$ substrate bias ring:** Uses a reverse-biased $n^+$ junction around the inductor on a 2 kOhm.cm p-Si substrate to extend the depletion layer (~34 um at 5 V) underneath the coil, dynamically increasing effective substrate resistance ($R_1, R_2$) by >2.4x–3.3x.
- Analysis: Combining high-resistivity substrates with active reverse biasing decouples substrate loss from oxide thickness ($H_2 = 2.0\text{ um}$), offering a CMOS-compatible alternative to deep trench isolation or micromachined air-bridges.

## Limitations and future work

- **High bias voltage requirement:** Peak bias enhancement is evaluated up to $V_{\text{rev}} = 12\text{ V}$, which exceeds typical low-voltage CMOS supply rails (though most of the gain occurs by 3–5 V: $Q_{\max}$ rises from 5.6 to 6.5 at 3 V and 6.7 at 5 V).
- **Substrate bias tested only on 1.1-um metal rectangular inductor:** The paper evaluates substrate bias on the 1.1-um-thick rectangular spiral ($Q_{\max} = 5.6 \to 7.1$) rather than combining substrate bias with the 4.1-um-thick circular `SC1002e` coil.
- **High-resistivity wafer requirement:** The substrate bias technique provides minimal benefit on standard low-resistivity 16–22 Ohm.cm CMOS substrates (Fig. 8), limiting applicability when 2 kOhm.cm wafers are unavailable.
- **Process details omitted:** Exact process parameters for the 4.1-um M2 run are not tabulated in Table I (which stops at $T_3 = 3.1\text{ um}$), and no active RF circuit (e.g., LNA or VCO) demonstration is included.

## Research opportunity

<!-- Agent synthesis: gaps from prior art, gaps from this paper, concrete follow-on ideas for our lab -->

- **Gap from prior art:** Prior multi-level Al and Cu-damascene works [4, 5] required non-standard back-end-of-line (BEOL) metallization, while earlier high-resistivity CMOS work [6, 7] was limited by thin metal resistance.
- **Gap from this paper:** The authors tested thick metal (up to 4.1 um) and substrate biasing (on 1.1 um metal) separately, without demonstrating their combined effect or evaluating 2-port differential / symmetric inductors.
- Analysis: **Combine 4.1-um thick M2 circular spirals (`SC1002e`) with $n^+$ reverse substrate bias (3–5 V)** to quantify whether $Q_{\max}$ at 2–3.25 GHz can exceed 25 in a 2-metal CMOS process.
- Analysis: **Evaluate patterned ground shields (PGS) vs. reverse-biased $n^+$ depletion rings** on both 16–22 Ohm.cm and 2 kOhm.cm substrates to determine whether bias-induced depletion avoids the $C_{\text{ox}}$ self-resonance penalty of PGS.
- Analysis: **Integrate the biased/thick-metal inductor into a 2 GHz VCO or LNA** and measure phase noise / noise figure sensitivity to $V_{\text{rev}}$ noise coupling through $C_1, C_2$.

## Pros and cons

<!-- Agent assessment — not author claims. Distinct from Contributions and Limitations. -->

### Pros

- Clear, systematic experimental matrix spanning 4 metal thicknesses (1.1, 2.1, 3.1, 4.1 um), 6 inductor geometries, and 2 substrate resistivities with full de-embedded S-parameter measurements up to 20 GHz.
- Strong physical insight backed by extracted 7-element lumped-element parameters (Table IV), clearly showing $R_1$ and $R_2$ rising with $V_{\text{rev}}$ while $L$ and $f_{\text{res}}$ remain invariant.
- Practical CMOS double-metal process compatibility using an oxide hard mask (>10:1 selectivity) rather than exotic Cu-damascene or MEMS post-processing.

### Cons

- Table I omits the 4.1-um thickness entry despite reporting 4.1-um results in Abstract, Figs. 2, 3, and 6.
- Substrate bias experiments (Figs. 7–9, Table IV) are only shown for a 1.1-um-thick rectangular spiral ($Q_{\max} \le 7.1$), leaving the combined thick-metal + substrate-bias $Q$ unmeasured.
- Minor discrepancy between text/abstract ("up to 30 %" / "more than 30 %" $Q$ enhancement) and Table IV values ($5.6 \to 7.1$, which is +26.8%), and the $V_{\text{rev}} = 12\text{ V}$ bias is impractical for modern low-voltage RF CMOS without an on-chip charge pump.

## Benchmarks and tables

### Table I: Process parameters of the metal interconnection. Metal structure (TiW/Al1%Si/TiW)

Source page 1.  
Image: [table_i.png](./tables/table_i.png) | Data: [CSV](./tables/table_i.csv)

| Metal layers in Coil | Total Metal Thickness (T) | Substrate Resistivity | Metal I / Substrate Spacing (H1) | Metal II / Substrate Spacing (H2) |
|---|---|---|---|---|
| M2 | 1.1 um (T1) | 2 kOhm.cm | 1.2 um | 2.0 um |
| M2 | 2.1 um (T2) | 16 ~ 22 Ohm.cm | 1.2 um | 2.0 um |
| M2 | 3.1 um (T3) | | | |

### Table II: Layout dimension of the test Inductors.

Source page 1. (Transcribed from PDF page 1; not separately indexed in `tables_manifest.json` due to OCR rendering `II` as `I1`).

| Parameter | IND_A: C3006c | IND_A: B2002c | IND_B: C1002d | IND_B: B1002e | IND_B: C1002e |
|---|---|---|---|---|---|
| Area (um^2) | 376x376 | 232x232 | 240x240 | 248x248 | 288x288 |
| Inner Diameters ($\alpha$) | 100 um | 60 um | 100 um | 60 um | 100 um |
| No. of turns ($N$) | 4 | 4 | 6 | 8 | 8 |
| Metal width ($W$) | 30 um | 20 um | 10 um | 10 um | 10 um |
| Metal spacing ($S$) | 6 um | 2 um | 2 um | 2 um | 2 um |

### Table III: Electrical characteristics of the inductors.

Source page 3. (Transcribed from PDF page 3; not separately indexed in `tables_manifest.json` due to OCR rendering `III` as `I11`).

| Inductor | Thickness | $Q_{\max}$ at $f$ (GHz) | $L$ (nH) | $R$ (Ohm) | $Q$ ($f = 2\text{ GHz}$) |
|---|---|---|---|---|---|
| C3006c | T1 (1.1 um) | 9.1 / 5.25 | 2.99 | 5.70 | 5.8 |
| C3006c | T2 (2.1 um) | 12.9 / 5.25 | 2.97 | 3.87 | 8.0 |
| C3006c | T3 (3.1 um) | 13.5 / 5.25 | 2.98 | 2.60 | 9.3 |
| B2002c | T1 (1.1 um) | 10.6 / 11.25 | 1.94 | 4.68 | 4.4 |
| B2002c | T2 (2.1 um) | 14.1 / 11.25 | 1.94 | 4.58 | 4.2 |
| B2002c | T3 (3.1 um) | 17.6 / 11.25 | 1.96 | 4.34 | 3.4 |
| B1002e | T1 (1.1 um) | 6.8 / 3.5 | 9.1 | 19.03 | 5.4 |
| B1002e | T2 (2.1 um) | 10.7 / 3.25 | 8.94 | 10.96 | 8.9 |
| B1002e | T3 (3.1 um) | 14.5 / 3.25 | 8.88 | 8.90 | 11.2 |
| C1002e | T1 (1.1 um) | 6.5 / 2.75 | 13.17 | 22.75 | 5.8 |
| C1002e | T2 (2.1 um) | 10.2 / 3.0 | 13.20 | 14.54 | 9.1 |
| C1002e | T3 (3.1 um) | 15.9 / 3.25 | 13.19 | 10.10 | 12.9 |
| C1002d | T1 (1.1 um) | 7.4 / 5.0 | 6.86 | 14.62 | 5.2 |
| C1002d | T2 (2.1 um) | 10.5 / 5.5 | 6.90 | 12.4 | 6.3 |
| C1002d | T3 (3.1 um) | 12.2 / 3.75 | 6.92 | 6.55 | 9.9 |
| SC1002e (Circular type) | T1 (1.1 um) | 8.4 / 3.25 | 12.30 | 20.91 | 6.7 |
| SC1002e (Circular type) | T2 (2.1 um) | 11.8 / 2.75 | 11.97 | 10.94 | 10.5 |
| SC1002e (Circular type) | T3 (3.1 um) | 15.3 / 3.25 | 11.98 | 7.89 | 14.0 |

### Table IV: Summary of performance parameters and equivalent circuit lumped-element data for inductors with various bias condition.

Source page 4.  
Image: [table_iv.png](./tables/table_iv.png) | Data: [CSV](./tables/table_iv.csv)

| Bias (Volt) | $Q_{\max}$ | $f_{Q_{\max}}$ (GHz) | $f_{\text{res}}$ (GHz) | $L$ (nH) | $R$ (Ohm) | $C_f$ (fF) | $C_1$ (fF) | $C_2$ (fF) | $R_1$ (kOhm) | $R_2$ (kOhm) |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 5.6 | 2.75 | 6.25 | 13.3 | 22.8 | 30.6 | 17.0 | 52.5 | 4.47 | 1.93 |
| 3 | 6.5 | 2.5 | 6.25 | 13.2 | 17.4 | 29.1 | 18.7 | 54.4 | 5.27 | 2.13 |
| 5 | 6.7 | 2.5 | 6.25 | 13.2 | 17.5 | 28.8 | 18.9 | 55.1 | 5.73 | 2.46 |
| 10 | 7.0 | 3.0 | 6.25 | 13.2 | 18.1 | 27.9 | 19.5 | 56.9 | 8.94 | 4.44 |
| 12 | 7.1 | 3.0 | 6.25 | 13.2 | 18.7 | 27.5 | 19.6 | 57.9 | 10.82 | 6.51 |

## Figures

### Figure 1: Thick-metal inductor fabrication process scheme.

![Figure 1](./figures/figure_01.png)

*Page 1. Interpretation: Cross-sectional process flow showing standard CMOS PMOS/NMOS devices (n-well, p-well, poly, M1) on high-resistivity p-Si (>2000 Ohm.cm), followed by thick M2 deposition and patterning using an oxide hard photomask for the spiral inductor.*

### Figure 2: Smith chart with measured and simulated $S_{11}$, $S_{21}$ parameters of circular spiral inductor (SC1002e) fabricated on 2 kOhm.cm Si substrate with 4.1 um-thick metal.

![Figure 2](./figures/figure_02.png)

*Page 2. Interpretation: Smith chart from 0.75 to 10.0 GHz demonstrating close agreement between measured two-port S-parameters and equivalent-circuit simulations for the 4.1-um-thick SC1002e circular spiral.*

### Figure 3: The $Q$ as a function of frequency for circular spiral inductors fabricated on 2 kOhm.cm Si substrate with various kinds of metal thickness.

![Figure 3](./figures/figure_03.png)

*Page 2. Interpretation: Measured $Q$ vs. frequency (0–8 GHz) for SC1002e ($\alpha = 100\text{ um}, N = 8, W = 10\text{ um}, S = 2\text{ um}$) across M2 thicknesses of 1.1, 2.1, 3.1, and 4.1 um, peaking at $Q_{\max} = 20.1$ at 3.25 GHz for 4.1 um.*

### Figure 4: Maximum quality factor ($Q_{\max}$) drawn versus the inductance of different spiral inductors. IND_A-type inductors have a wide metal width and lower number of turns.

![Figure 4](./figures/figure_04.png)

*Page 2. Interpretation: $Q_{\max}$ vs. inductance (0–14 nH) for 1.1, 2.1, and 3.1 um metal thicknesses, contrasting the steep $L$-dependence of wide-metal `IND_A` coils against the nearly flat $Q_{\max}$ of multi-turn `IND_B` coils.*

### Figure 5: Lumped equivalent circuit for inductor modeling.

![Figure 5](./figures/figure_05.png)

*Page 2. Interpretation: Seven-element two-port pi-equivalent circuit with series $L$ and $R$, parallel fringing capacitance $C_f$, and shunt substrate RC networks $(C_1 \parallel R_1)$ and $(C_2 \parallel R_2)$.*

### Figure 6: Measured and modeled $Q$ as a function of frequency using the equivalent circuit for the 4.1 um-thick metal circular spiral inductor.

![Figure 6](./figures/figure_06.png)

*Page 3. Interpretation: Comparison of measured and lumped-circuit-modeled $Q$ from 0 to 8 GHz for the 4.1-um-thick SC1002e inductor on 2 kOhm.cm Si, showing accurate tracking across the 3.25 GHz peak and 8 GHz self-resonance.*

### Figure 7: Micro photo images of inductor for the evaluation of substrate conversion effects. Bias voltage are connected in the region of n+.

![Figure 7](./figures/figure_07.png)

*Page 3. Interpretation: Die micrographs comparing (a) a conventional rectangular spiral inductor and (b) a substrate-bias rectangular spiral inductor with GSG probe pads, $p^+$ ground rings, and an $n^+$ bias ring around the coil.*

### Figure 8: Maximum quality factor ($Q_{\max}$) drawn versus the bias voltage with two kinds of spiral inductor.

![Figure 8](./figures/figure_08.png)

*Page 4. Interpretation: $Q_{\max}$ vs. reverse bias voltage (0–12 V) comparing 2 kOhm.cm and 16–22 Ohm.cm Si substrates; high-resistivity Si exhibits a ~30% $Q_{\max}$ rise (most sensitive at low bias), whereas low-resistivity Si shows minimal change.*

### Figure 9: Measured and modeled $Q$ of rectangular spiral inductor as a function of frequency using the equivalent circuit for the 1.1 um-thick metal.

![Figure 9](./figures/figure_09.png)

*Page 4. Interpretation: Measured vs. modeled $Q$ and inductance $L$ (0–7 GHz) for the 1.1-um-thick rectangular spiral on 2 kOhm.cm Si at $V_{\text{rev}} = 12\text{ V}$, showing close model agreement up to self-resonance (~6.25 GHz).*

## Reproducibility

| Artifact | Link / status |
|---|---|
| Code | Not reported |
| Data | Not reported |
| Supplement | Not reported |

## References

1. N. Camiller et al., IEEE MTT-S Int. Microwave Symp. Dig., 1993, pp. 545-548 DOI: not found `[unresolved]`
2. R. Schneiderman, Microwaves & RF, pp. 31-36, Oct. 1994 DOI: not found `[unresolved]`
3. N. M. Nguyen et al., IEEE J. Sol. St. Circuits, pp. 123-127, Vol. 27, 1992 DOI: not found `[error]`
4. J. N. Burghartz et al., IEEE Trans. Microwave and Theory Tech., Vol. 44, No. 1, pp. 100-104, 1996 DOI: not found `[error]`
5. J. N. Burghartz et al., Techn. Dig. IEDM, 1996, pp. 99-102 DOI: not found `[unresolved]`
6. M. Park et al., IEEE Microwave and Guided Wave Lett., Vol. 7, No. 2, pp. 45-47, Feb. 1997 DOI: not found `[unresolved]`
7. M. Park et al., IEEE MTT-S Int. Microwave Symp. Dig., June 1997, pp. 129-132 DOI: not found `[unresolved]`
8. M. Park et al., Electronics Lett., Vol. 32, No. 18, pp. 1731-1732, Aug. 1996 DOI: not found `[error]`
9. P. J. van Wijnen et al., IEEE Bipolar Circuits and Technol. Meet., 1987, pp. 70-73 DOI: not found `[unresolved]`
## Extraction notes

- Pass 0: scaffold; extract figures/tables; `audit_manifest.json` generated
- Pass 1: initial draft (UTF-8)

### Pass 2 audit log:

- Page 1: Verified title, all 5 authors, ETRI affiliation, IEDM 97-59 (3.3.1) venue/pages, abstract, introduction, Fig. 1, Table I, and Table II (missed by automated table parser due to OCR `I1`—transcribed manually).
- Page 2: Verified fabrication details (625-um p-Si, >10:1 oxide/metal etch selectivity, HP8510B, open-pad Y-parameter de-embedding), Figs. 2, 3, 4, and 5, and peak $Q = 20.1$ at 3.25 GHz for 4.1-um SC1002e.
- Page 3: Verified Fig. 6, Fig. 7, and Table III (missed by automated table parser due to OCR `I11`—all 18 rows across 6 inductors transcribed manually), plus $n^+$ reverse bias description (~34 um depletion width at $V_{\text{rev}} = 5\text{ V}$).
- Page 4: Verified Fig. 8, Fig. 9, Table IV (all 5 bias rows and 11 columns), Conclusion, Acknowledgment, and all 9 References.

### Pass 3 accuracy audit:

- Verified: Author names, order, ETRI affiliation, IEDM 1997 conference venue, all 9 figure captions and visual PNG pairings, Table I and Table IV CSVs against PDF page renders, manually transcribed Table II and Table III cell-by-cell against pages 1 and 3, and all 9 references.
- Corrected: Transcribed Table II and Table III manually because `tables_manifest.json` missed them; noted exact Table IV $Q_{\max}$ increase ($5.6 \to 7.1$, +26.8%) alongside the authors' "~30 %" / "more than 30 %" wording.

### Pass 3: Figure selection

Review `figures/candidates/` for each figure; confirm or update via `select_figure.py`.

- Fig. 1: `z_manual` — manual_clip excluding paper title/authors above diagram
- Fig. 2: `z_manual` — manual_clip excluding body prose mentioning Table I/II above Smith chart
- Fig. 3: `a_column_vector` — clean column-bounded plot and caption
- Fig. 4: `z_manual` — manual_clip excluding Results prose above and capturing full y-axis (24)
- Fig. 5: `a_column_vector` — clean column-bounded schematic and caption
- Fig. 6: `a_column_vector` — clean column-bounded plot and caption
- Fig. 7: `z_manual` — manual_clip excluding body prose mentioning Fig. 5/6 above microphotos
- Fig. 8: `a_column_vector` — clean column-bounded plot and caption
- Fig. 9: `a_column_vector` — clean column-bounded plot and caption
