# Optimization of High Q Integrated Inductors for Multi-Level Metal CMOS

## Bibliographic information

| Field | Value |
|-------|-------|
| Title | Optimization of High Q Integrated Inductors for Multi-Level Metal CMOS |
| Authors | R. B. Merrill, T. W. Lee, Hong You, R. Rasmussen, L. A. Moberly |
| Affiliations | National Semiconductor, Santa Clara, CA |
| Venue | IEEE International Electron Devices Meeting (IEDM) |
| Venue type | conference |
| Year | 1995 |
| Volume / issue / pages | pp. 983–986 (Session 38.7, 38.7.1–38.7.4) |
| Paper DOI | Not printed in PDF (IEEE catalog 0-7803-2700-4) |
| arXiv | Not applicable |
| URL | Not reported |
| Keywords | Integrated inductors, multi-level metal CMOS, quality factor, SOI, epi substrate, LC VCO |
| Open access | No (IEEE Xplore restricted) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- Demonstrates a 3-layer series-stacked spiral inductor (`M1`/`M2`/`M3` connected in series) in an unmodified 0.65 µm 3-metal CMOS process, achieving 9× the inductance per unit area of a traditional parallel/single-layer spiral and a quality factor `Q = 5.04` (with `L_LF = 13.3 nH`, `L_RES = 10.7 nH`).
- Evaluates substrate radiative loss across `epi`, `non-epi`, and `SOI` substrates, showing that low-resistivity `epi` substrates reflect RF energy that would otherwise dissipate in `non-epi` or `SOI` substrates (`Q = 3.30` on `epi` vs `2.32` on `non-epi` and `SOI`).
- Compares circular vs. square layouts (`Q = 3.30` vs `2.99`), finding circular layout offers only a modest advantage despite higher layout complexity.
- Integrates the inductor with p+-to-NLDD junction varactors into a 600 MHz 3-stage LC-stabilized ring VCO, achieving ~20 dB lower phase noise than a conventional CMOS ring VCO and <3% frequency variation over a 4:1 bias-current sweep.

## Problem statement

As wireless and communication ICs move into the GHz regime, on-chip integrated inductors become attractive, but their adoption in standard submicron CMOS is limited by: (1) lack of accurate design tools and layout-to-parasitic models, (2) high DC series resistance of thin CMOS interconnect, (3) substantial high-frequency radiative/eddy-current energy loss into conductive silicon substrates (where skin depth is hundreds of microns, comparable to the die thickness), and (4) excessive area when targeting >10 nH inductances with single-layer or parallel-metal spirals.

## Motivation

Discrete or bond-wire inductors [1] and multi-chip module (MCM) inductors introduce packaging parasitics and board/assembly overhead. If high-inductance-density, moderate-Q inductors can be realized in an unmodified multi-level metal CMOS process without specialized thick-metal or post-processing steps, practical RF blocks such as low-phase-noise LC voltage-controlled oscillators (VCOs) at 600 MHz and above can be monolithically integrated at standard CMOS cost.

## Prior art

- **Bond-wire inductors:** Craninckx and Steyaert [1] used bond wires as standalone high-Q inductor elements in a 1.8 GHz CMOS VCO, avoiding substrate loss at the cost of package-dependent inductance.
- **Linewidth optimization in planar CMOS inductors:** Basedau and Huang [2] analyzed the trade-off between lower DC resistance (wider trace) and higher AC/area-dependent substrate loss (narrower trace) to maximize `Q` in a 1 GHz CMOS oscillator.
- **Multilevel monolithic inductors:** Soyuer et al. [3] explored multilevel monolithic inductors in silicon technology (connecting metal layers in parallel to lower DC resistance).
- **Early monolithic LC VCOs:** Nguyen and Meyer [4] demonstrated a 1.8 GHz monolithic LC VCO using planar spiral inductors in silicon.

This work differs from parallel-connected multilevel spirals [3] by connecting `M1`, `M2`, and `M3` **in series** without crossovers so that every layer's magnetic flux adds constructively, trading higher DC resistance for a 9× increase in inductance per unit area and correspondingly smaller footprint/radiative substrate loss.

## Category of work

Primary: `circuit-design`  
Secondary: `measurement-characterization`  
Note: Multi-level metal series-stacked CMOS integrated inductor layout, substrate/geometry characterization, and 600 MHz LC-stabilized ring VCO demonstration.

## Method / approach

1. **Series-stacked 3-metal inductor topology:** Instead of connecting `M1`, `M2`, and `M3` in parallel to reduce sheet resistance, the authors connect `M1`, `M2`, and `M3` in series (`M1` in, `M2`/`M3` out, Fig. 1 and Fig. 3) with no crossovers. Following the solenoid inductance relation `L = \pi \mu_0 r^2 n^2 l`, maximizing turns per unit volume increases inductance by `N^2` (9× for 3 layers) for a given area, reducing substrate area and radiative loss.
2. **S-parameter extraction and equivalent circuit (Table 6):**
   - Low-frequency `R_LF` and `L_LF` are extracted from 45 MHz S-parameter measurements using `Z = R_LF + j \omega L_LF`.
   - At self-resonance (`\omega_0`), `Q = \omega_0 / \Delta\omega_0` is measured directly from the `|Z|` resonance peak (Fig. 2).
   - Resonant parameters are extracted as `L_RES = Z_max(\omega_0) / (\omega_0 \sqrt{1 + Q^2})`, `R_RES = \omega_0 L_RES / Q = R_AC + R_LF`, and `C_RES = 1 / (\omega_0^2 L_RES)`, where `R_AC` captures high-frequency radiative substrate loss, `C_p` captures interlayer metal capacitance, and `C_sub` captures substrate capacitance.
3. **Controlled experiments:** The authors compare (a) substrate types (`epi`, `non-epi`, `SOI`), (b) 3-turn layer configurations (`M1 only`, `M1/M2 series`, `M1/M2/M3 series`, `M1/M2/M3 parallel`), and (c) circular vs. square layouts.
4. **Circuit demonstration (600 MHz LC ring VCO):** A 3-stage differential ring oscillator uses the stage in Fig. 4, where an `LC` tank (`L` in parallel with back-to-back `p+`-to-`NLDD` junction varactor diodes `d1`, `d2` biased by `V_tune`, Fig. 6) stabilizes the oscillation frequency against current-bias and supply/substrate noise.

## Experimental setup

- **Process:** Unmodified 0.65 µm 3-level metal CMOS process (Table 2):
  - `M1`: 750 nm Ti/TiN/AlCu/TiN (`0.055 Ω/sq`), `1250 nm` dielectric above substrate; Via-1 `0.3 Ω`.
  - `M2`: 750 nm Ti/TiN/AlCu/TiN (`0.055 Ω/sq`), `940 nm` above `M1`; Via-2 `0.2 Ω`.
  - `M3`: 950 nm Ti/TiN/AlCu/TiN (`0.040 Ω/sq`), `940 nm` above `M2`.
- **Substrates tested:**
  - `epi`: `5.0 µm` epitaxial layer / `30 Ω·cm` surface doping (over low-resistivity bulk).
  - `non-epi`: standard non-epitaxial bulk silicon.
  - `SOI`: `1.7 µm` active silicon / `1 µm` buried oxide / `p-` substrate.
- **Test structures:** `150 µm` circular 3-layer/3-turn (`3LM/3 turn`) series spiral (Fig. 1) with GS/port pads (`P-substrate gnd`, `gnd`, `port 1`), plus square variant (Table 5) and simulated 3-turn multi-layer comparisons (Table 4).
- **Characterization:** 1-port S-parameter measurements from ~10 MHz to >10 GHz (45 MHz for `R_LF`/`L_LF`, self-resonance for `Q`, `L_RES`, `R_RES`, `C_RES`); spectrum analyzer and tuning/temperature sweeps (`T = -40 °C, 25 °C, 85 °C`, `V_tune = 1 V to 4.5 V`) for the 3-stage LC VCO.

## Results summary

- **Peak 3LM/3-turn inductor performance (Fig. 2):** `L_LF = 13.3 nH`, `R_LF = 21 Ω`, `L_RES = 10.7 nH`, `R_RES = 32 Ω`, `C_RES = 0.43 pF`, `Q = 5.04` (at self-resonance ~2.3 GHz / near `|Z|_max ≈ 800 Ω`).
- **Substrate comparison (Table 3):** `epi` achieves `Q = 3.30` (`R_RES = 59.7 Ω`, `R_LF = 21.1 Ω`, `\omega_0 = 2.34 GHz`), outperforming `non-epi` (`Q = 2.32`, `R_RES = 102.7 Ω`) and `SOI` (`Q = 2.32`, `R_RES = 93.2 Ω`) because the low-resistivity `epi` substrate reflects RF energy rather than dissipating it.
- **Series vs. parallel multi-layer comparison (Table 4):** For 3-turn spirals, `M1/M2/M3 series` yields `16.7 nH` and `26.2 Ω` vs. `1.84 nH` and `3.49 Ω` for `M1/M2/M3 parallel`—roughly 9× inductance in the same area with similar `L/R_DC` ratio.
- **Circular vs. square layout (Table 5):** Circular (`Q = 3.30`, `L_LF = 13.1 nH`, `R_LF = 21.1 Ω`, `R_RES = 59.7 Ω`) vs. square (`Q = 2.99`, `L_LF = 15.8 nH`, `R_LF = 25.6 Ω`, `R_RES = 65.4 Ω`); the modest Q difference suggests square/rectangular layouts are practical despite slightly higher resistance.
- **600 MHz LC ring VCO (Figs. 4–7):**
  - Center frequency `603 MHz` with ~`20 dB` lower phase noise/jitter than a traditional CMOS ring VCO without an LC tank.
  - High spectral selectivity (~`10 ppm` order) and `<3%` center-frequency variation across a `4:1` bias-current sweep (vs. up to `10:1` for an unstabilized ring VCO).
  - Tuning range ~`470–700 MHz` at `25 °C` (`V_tune = 1–4.5 V`), with strong temperature drift (`-40 °C` to `85 °C`) attributed to substrate-resistance temperature dependence; inserting a low-TCR layer between the inductor and substrate increased the usable temperature-overlapped tuning range by `20%`.

## Contributions

- Proposed and fabricated a crossover-free 3-layer series-connected CMOS spiral inductor (`M1`/`M2`/`M3` in series) in an unmodified 0.65 µm CMOS process, achieving 9× inductance per unit area and `Q = 5.04`.
- Developed a compact S-parameter extraction methodology separating low-frequency resistive loss (`R_LF`) from high-frequency radiative/substrate loss (`R_AC = R_RES - R_LF`).
- Experimentally quantified inductor `Q` and radiative loss across `epi`, `non-epi`, and `SOI` substrates as well as circular vs. square geometries.
- Demonstrated a 600 MHz 3-stage LC-stabilized CMOS ring VCO using the integrated inductor and `p+`-NLDD varactors, achieving 20 dB phase-noise improvement and 4:1 bias-current immunity.

## Innovations

- **Series-stacked multi-layer flux addition:** Connecting `M1`, `M2`, and `M3` in series rather than parallel maximizes turns per unit volume (`L \propto n^2`) without crossovers, shrinking footprint and substrate radiative loss at fixed inductance.
- **Analysis: Substrate-reflection insight for `epi` CMOS:** Contrary to the intuition that insulating/SOI substrates always minimize loss, the authors show `epi` substrates yield higher `Q` (`3.30` vs `2.32`) than `SOI` and `non-epi` because the conductive bulk reflects RF fields instead of absorbing them.
- **Analysis: Low-TCR shield/interposer observation:** Identified substrate resistivity temperature coefficient as a primary driver of VCO frequency drift over temperature and demonstrated a 20% usable-range improvement by inserting a low-TCR intermediate layer.

## Limitations and future work

- **High interlayer capacitance (`C_p`):** Series stacking vertically adjacent metal layers increases interlayer capacitance (`C_RES = 0.34–0.43 pF`), limiting self-resonant frequency (`\omega_0 \approx 2.0–2.6 GHz` for ~13–16 nH) and restricting higher-frequency operation.
- **Substrate-induced temperature drift:** In the LC VCO, temperature dependence of substrate resistivity modulates effective inductance (higher `T` increases substrate resistance, reducing image-current cancellation and increasing `L`), narrowing the overlapping tuning range across `-40 °C` to `85 °C`.
- **Modest Q (`~3.3–5.0`):** While sufficient to improve ring-VCO phase noise by 20 dB, `Q` remains limited by thin AlCu sheet resistance (`40–55 m\Omega/sq`), via resistance (`0.2–0.3 \Omega`), and remaining substrate loss.
- **Future work (implicit/inferred):** Optimizing linewidth for target frequency, further exploring low-TCR intermediate layers or patterned ground shields to stabilize temperature behavior, and extending compact modeling tools for multi-layer CMOS inductors.

## Research opportunity

<!-- Agent synthesis: gaps from prior art, gaps from this paper, concrete follow-on ideas for our lab -->

- **Analysis: Co-optimizing series vs. parallel-series hybrid stacking:** Pure `M1/M2/M3` series stacking maximizes inductance density (9×) but suffers from high `R_LF` (`21–26 Ω`) and vertical `C_p`. A hybrid 2-layer series (`M3/M2`) or offset-turn stacked topology could balance `L/A`, `f_SRF`, and `Q` in modern multi-metal processes (6–10+ metals).
- **Analysis: Temperature-compensated patterned ground shields (PGS):** The paper's finding that a low-TCR layer between inductor and substrate improves usable VCO tuning range by 20% directly motivates evaluating polysilicon/silicide or metal-1 PGS geometries in 3D EM (openEMS) across temperature-dependent substrate conductivity.
- **Analysis: Automated EM-backed extraction of `R_LF`, `R_AC(f)`, `C_p`, and `C_sub`:** The paper's 2-point extraction (`45 MHz` + `\omega_0`) is simple but lumps frequency-dependent skin/proximity effects into `R_AC` at resonance; fitting a broadband 2-pi model against 3D FDTD S-parameters would enable accurate design-time optimization of linewidth and layer assignment.

## Pros and cons

<!-- Agent assessment — not author claims. Distinct from Contributions and Limitations. -->

### Pros

- Clean experimental isolation of substrate (`epi` vs. `non-epi` vs. `SOI`), layer-stacking (`1L/2L/3L` series vs. parallel), and geometry (`circular` vs. `square`) effects in the same 0.65 µm CMOS technology.
- Practical, unmodified-CMOS demonstration validated both at component level (S-parameters, SEM cross section) and system level (600 MHz LC ring VCO with measured spectrum and temperature tuning curves).
- Clear, physically grounded separation of `R_LF` (conductor sheet resistance) and `R_AC` (radiative/substrate loss).

### Cons

- Extremely brief 4-page IEDM digest format omits key quantitative details: exact trace width/spacing for Tables 3–5, VCO power consumption, absolute phase noise in dBc/Hz at a specified offset, and details of the low-TCR intermediate layer experiment.
- Extraction equations in Table 6 assume a single dominant resonance and frequency-independent `R_LF`/`L_LF` from 45 MHz, which can underestimate skin-effect resistance rise before `\omega_0`.
- Table 3/5 `Q` (`3.30`) differs from Fig. 2 `Q` (`5.04`) without explicitly stating the geometric difference (e.g., linewidth or diameter) between the two test structures.

## Benchmarks and tables

### Table 1: Basic inductor equations

Source page 1.  
Data: Image-only box in PDF; transcribed from [table_01.png](./tables/table_01.png).

| Eq. | Formula | Meaning |
|-----|---------|---------|
| (1) | `Q = \omega_0 (L / R)` | Quality factor of inductor |
| (2) | `L = \pi \mu_0 r^2 n^2 l` | Inductance of solenoid (`r` = radius, `l` = length, `n` = loops / length) |
| (3) | `\delta = (1 / (2\pi)) \sqrt{\rho / (f \mu_r)}` | Skin depth |

### Table 2: Process parameters

Source page 1.  
Data: Image-only box in PDF; transcribed from [table_02.png](./tables/table_02.png).

| Parameter | Value |
|-----------|-------|
| SOI silicon/oxide thickness | 1.7 µm / 1 µm / p- sub |
| Epi thickness / surface doping | 5.0 µm / 30 Ω·cm |
| Metal-1 to substrate dielectric thickness | 1250 nm |
| Metal-1 thickness / sheet R / stack | 750 nm, 0.055 Ω/sq, Ti/TiN/AlCu/TiN |
| Metal-2 to metal-1 dielectric thickness | 940 nm |
| Metal-2 thickness / sheet R / stack | 750 nm, 0.055 Ω/sq, Ti/TiN/AlCu/TiN |
| Metal-3 to metal-2 dielectric thickness | 940 nm |
| Metal-3 thickness / sheet R / stack | 950 nm, 0.040 Ω/sq, Ti/TiN/AlCu/TiN |
| Via-1 resistance | 0.3 ohms |
| Via-2 resistance | 0.2 ohms |

### Table 3: Comparison of inductor characteristics for different substrates

Source page 2.  
Data: Image-only table in PDF; transcribed from [table_03.png](./tables/table_03.png).

| Substrate type | `R_LF` (Ω) | `L_LF` (nH) | `\omega_0` (GHz) | `Q` | `L_RES` (nH) | `R_RES` (Ω) | `C_RES` (pF) |
|----------------|-----------|------------|------------------|-----|-------------|------------|-------------|
| epi | 21.1 | 13.1 | 2.34 | 3.30 | 13.4 | 59.7 | 0.34 |
| non-epi | 20.6 | 15.5 | 2.64 | 2.32 | 14.4 | 102.7 | 0.25 |
| SOI | 20.6 | 13.1 | 2.44 | 2.32 | 14.1 | 93.2 | 0.30 |

### Table 4: Comparison of multiple layer inductors

Source page 2.  
Data: Image-only table in PDF; transcribed from [table_04.png](./tables/table_04.png).

| Configuration | Inductance (nH) | Resistance (Ω) |
|---------------|-----------------|----------------|
| M1 only | 2.06 | 9.8 |
| M1, M2 series | 7.71 | 19.6 |
| M1, M2, M3 series | 16.7 | 26.2 |
| M1, M2, M3 parallel | 1.84 | 3.49 |

### Table 5: Circular vs square inductor layout.

Source page 2.  
Data: [CSV](./tables/table_05.csv) (partially OCR-mangled in CSV; verified and transcribed from [table_05.png](./tables/table_05.png)).

| Layout | `R_LF` (Ω) | `L_LF` (nH) | `\omega_0` (GHz) | `Q` | `L_RES` (nH) | `R_RES` (Ω) | `C_RES` (pF) |
|--------|-----------|------------|------------------|-----|-------------|------------|-------------|
| circular | 21.1 | 13.1 | 2.34 | 3.30 | 13.4 | 59.7 | 0.345 |
| square | 25.6 | 15.8 | 2.04 | 2.99 | 15.3 | 65.4 | 0.40 |

### Table 6: Calculation of L, R and C

Source page 3.  
Data: Image-only box in PDF; transcribed from [table_06.png](./tables/table_06.png).

| Quantity | Expression / Extraction Method | Notes |
|----------|--------------------------------|-------|
| Low-frequency impedance | `Z = R_LF + j \omega L_LF` | `R_LF`, `L_LF` extracted from S-parameters at 45 MHz |
| Quality factor at resonance | `Q = \omega_0 / \Delta\omega_0` | Measured from `\|Z\|` resonance bandwidth |
| Resonant inductance | `L_RES = Z_max(\omega_0) / (\omega_0 \sqrt{1 + Q^2})` | Effective inductance at `\omega_0` |
| Resonant resistance | `R_RES = (\omega_0 L_RES) / Q = R_AC + R_LF` | Separates radiative `R_AC` from DC/LF `R_LF` |
| Resonant capacitance | `C_RES = 1 / (\omega_0^2 L_RES)` | Lumped parallel + substrate capacitance at `\omega_0` |

## Figures

### Figure 1: Circular M3/M2/M1 series inductor layout

![Figure 1](./figures/figure_01.png)

*Page 1. Interpretation: Plan-view layout of a 150 µm circular 3-turn series spiral (`M1` in, `M2`/`M3` out) with P-substrate ground, signal ground, and port 1 probe pads; an internal callout marks the cross-section cut shown in Fig. 3.*

### Figure 2: |Z| vs frequency for 3LM/3 turn inductor

![Figure 2](./figures/figure_02.png)

*Page 3. Interpretation: Measured impedance magnitude `|Z|` (0 to ~1000 Ω) vs. frequency (`1e7` to `1e11` Hz) for the 3-layer/3-turn series inductor, showing self-resonance peak and extracted parameters (`L_RES = 10.7 nH`, `R_RES = 32 Ω`, `C_RES = 0.43 pF`, `L_LF = 13.3 nH`, `R_LF = 21 Ω`, `Q = 5.04`).*

### Figure 3: 3 layer three turn inductor on SOI substrate showing the sequential path of current

![Figure 3](./figures/figure_03.png)

*Page 4. Interpretation: SEM cross section of the 3-layer, 3-turn series inductor on SOI (`substrate` / `oxide` / `active silicon` / `oxide` / `metal-1` / `metal-2` / `metal-3` / `passivation`), with turns numbered `1` through `9` showing the sequential current path across layers without crossovers.*

### Figure 4: LC ring oscillator stage

![Figure 4](./figures/figure_04.png)

*Page 4. Interpretation: Differential CMOS ring-oscillator delay cell with PMOS input pair (`in`, `in_bar`) biased by `I_bias`, cross-coupled NMOS pair, and an `LC` tank (`L` in parallel with back-to-back varactor diodes `d1`, `d2` tuned by `V_tune`).*

### Figure 5: Spectral output of LCVCO

![Figure 5](./figures/figure_05.png)

*Page 4. Interpretation: Measured spectrum analyzer output of the 3-stage LC VCO centered at `603 MHz` (`10 dBm/div` vertical, `5 kHz/div` horizontal), illustrating sharp spectral selectivity (~10 ppm order) and ~20 dB lower phase noise than a conventional CMOS ring VCO.*

### Figure 6: Varactor cross section

![Figure 6](./figures/figure_06.png)

*Page 4. Interpretation: Cross-sectional diagram of the `p+`-to-`nldd` junction varactor inside an `n-well` on a `p-substrate`, with `anode` (`p+`) and `cathode` (`n+`) terminals.*

### Figure 7: VCO tuning characteristic

![Figure 7](./figures/figure_07.png)

*Page 4. Interpretation: Measured VCO oscillation frequency (MHz) vs. `V_tune` (1 to 4.5 V) at `T = -40 °C`, `25 °C`, and `85 °C`, showing ~470–700 MHz tuning at `25 °C` and temperature-induced frequency shift attributed to substrate resistivity changes.*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported |
| Data | Not reported |
| Supplement | Not reported |

## References

1. J. Cranincks, M. Steyaert, "A CMOS 1.8 GHz Low Phase Noise Voltage Controlled Oscillator with Prescaler," ISSCC Digest of Technical Papers, pp. 266-267, Feb. 1995 DOI: [10.1109/isscc.1995.535550](https://doi.org/10.1109/isscc.1995.535550) `[resolved]`
2. P. Basedau and Q. Huang, "A 1 GHz, 1.5V monolithic Oscillator in 1 um CMOS," Proceedings of the 1994 European Solid State Circuits Conference, pp. 172-175, Sept. 1994 DOI: not found `[error]`
3. M. Soyuer, J. N. Burghartz, K. A. Jenkins, S. Ponnapalli, J. F. Ewen, W. E. Pence, "Multilevel Monolithic Inductors in Silicon Technology," Electronics Letters, Vol. 31, no. 5, March 1995 DOI: [10.1049/el:19950241](https://doi.org/10.1049/el:19950241) `[resolved]`
4. N. Nguyen, R. Meyer, "A 1.8 GHz Monolithic LC Voltage-Controlled Oscillator," IEEE Journal of Solid State Circuits, Vol. 27, no. 3, March 1992 DOI: [10.1109/4.121569](https://doi.org/10.1109/4.121569) `[resolved]`
## Extraction notes

- Pass 0: scaffold; extract figures/tables; `audit_manifest.json` generated
- Pass 0.5: `verify_caption_crops.py` initially flagged Table 2 (`clip_y1=698.0` triggered bottom-strip lowercase prose false positive on `metal-3 thickness...`) and Fig. 1 (`figure 3 cross section` internal artwork annotation). Re-rendered `table_02.png` with `clip_pt=[318.0, 552.0, 550.0, 703.0]` and `--white-pad 12`; Table 2 now passes `verify_caption_crops.py`. Fig. 1's `figure 3` warning is an inherent false positive from the in-artwork cross-section callout inside Fig. 1's own bounding box (cropping below `y=297` would truncate the top of the spiral).
- Pass 1: initial draft (UTF-8); all 6 tables transcribed from PNGs (`table_01..04, 06` are `image_only`; `table_05.csv` had OCR truncation).

### Pass 2 audit log:

- Page 1: Verified title, 5 authors (`R. B. Merrill, T. W. Lee, Hong You, R. Rasmussen, L. A. Moberly`), affiliation (`National Semiconductor, Santa Clara, Ca.`), IEDM 95-983 footer, Abstract, Integrated Inductor Design text, Table 1 (Eqs. 1-3), Fig. 1 (`Circular M3/M2/M1 series inductor layout`), and Table 2 (`Process parameters`).
- Page 2: Verified Results section, Table 3 (`Comparison of inductor characteristics for different substrates`), Table 4 (`Comparison of multiple layer inductors`), Table 5 (`Circular vs square inductor layout.`), and Circuit Example section (VCO phase jitter, 3-stage ring oscillator, 20 dB phase-noise reduction, <3% variation over 4:1 current bias, ~10 ppm selectivity).
- Page 3: Verified varactor/temperature discussion (20% usable range improvement with low-TCR intermediate layer), Table 6 (`Calculation of L, R and C` with equivalent circuit), Conclusion (`9x` inductance/area, `Q=5`, `600 MHz` VCO, `20 dB` lower phase jitter), References [1]-[4], and Fig. 2 (`|Z| vs frequency for 3LM/3 turn inductor`).
- Page 4: Verified Fig. 3 (full-width SEM cross section), Fig. 4 (`LC ring oscillator stage`), Fig. 5 (`Spectral output of LCVCO`), Fig. 6 (`Varactor cross section`), and Fig. 7 (`VCO tuning characteristic`), all matching `figures_manifest.json` (note `audit_manifest.json` missed Fig. 3 and Fig. 7 in its automated scan, but all 7 figures are present in `figures_manifest.json` and `analysis.md`).

### Pass 3 accuracy audit:

- Verified: All author names/order, 0.65 µm CMOS process parameters in Table 2, every numeric cell in Tables 3, 4, 5 against `table_03.png`, `table_04.png`, `table_05.png`, all equations in Tables 1 and 6, Fig. 2 inset values (`L_RES=10.7 nH`, `R_RES=32 Ω`, `C_RES=0.43 pF`, `L_LF=13.3 nH`, `R_LF=21 Ω`, `Q=5.04`), Fig. 5 (`603 MHz`, `10 dBm/div`, `5 kHz/div`), and Fig. 7 temperature curves (`-40 °C`, `25 °C`, `85 °C`).
- Corrected: Transcribed `table_05.png` manually instead of relying on `table_05.csv` (which dropped columns and misread `1.40`/`.40`); noted `1.40` in OCR vs `.40` in `table_05.png` (confirmed `.40` in PNG). Also noted `figure_02.png` caption reads `3LM/3 turn` (OCR in `audit_manifest.json` read `3LW3 turn`).

### Pass 3: Figure selection

- Fig. 1: `z_manual` — full circular M3/M2/M1 layout + caption without body bleed (`a_column_vector` cuts off top of spiral).
- Fig. 2: `z_manual` — tight crop of `|Z|` vs. frequency plot + caption excluding Conclusion and References above.
- Fig. 3: `z_manual` — full-width SEM cross section + caption (recovered figure missed by `audit_pdf.py`).
- Fig. 4: `z_manual` — complete LC ring oscillator stage schematic (`I_bias` through NMOS cross-coupled pair) + caption without Fig. 5 bleed.
- Fig. 5: `z_manual` — tight right-column crop of LCVCO spectral output + caption excluding Fig. 3 and Fig. 4.
- Fig. 6: `z_manual` — clean crop of varactor cross section + caption.
- Fig. 7: `z_manual` — VCO tuning characteristic plot + caption (recovered figure missed by `audit_pdf.py`).

### Pass 3: Table extraction

- `verify_table_extraction.py` checked; Tables 1, 2, 3, 4, 6 are `image_only` (`needs_manual_review: true`) and were transcribed directly from `table_01.png`–`table_04.png` and `table_06.png`. Table 5 (`table_05.csv`) had `needs_manual_review: false` from `word_grid` but dropped columns/cells, so it was verified and transcribed cell-by-cell from `table_05.png`.
