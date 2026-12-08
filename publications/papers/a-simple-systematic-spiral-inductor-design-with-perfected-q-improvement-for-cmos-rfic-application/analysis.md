# A Simple Systematic Spiral Inductor Design With Perfected Q Improvement for CMOS RFIC Application

## Bibliographic information

| Field | Value |
|-------|-------|
| Title | A Simple Systematic Spiral Inductor Design With Perfected $Q$ Improvement for CMOS RFIC Application |
| Authors | Chih-Yuan Lee, Tung-Sheng Chen, Joseph Der-Son Deng, and Chin-Hsing Kao |
| Affiliations | Department of Applied Physics (C.-Y. Lee, C.-H. Kao) and Department of Electrical Engineering / School of Defense Science (T.-S. Chen, J. D.-S. Deng), Chung-Cheng Institute of Technology, National Defense University, 335 Taiwan, R.O.C.; J. D.-S. Deng also with Chung-Shang Institute of Science and Technology (CSIST), Lungtan, Taoyuan, Taiwan, R.O.C. |
| Venue | IEEE Transactions on Microwave Theory and Techniques |
| Venue type | journal |
| Year | 2005 |
| Volume / issue / pages | Vol. 53, No. 2, pp. 523–528 |
| Paper DOI | [10.1109/TMTT.2004.841216](https://doi.org/10.1109/TMTT.2004.841216) |
| arXiv | Not applicable |
| URL | https://ieeexplore.ieee.org/document/1391093 |
| Keywords | Poly shield, proton implant, $Q$ value, RF integrated circuit (RFIC), spiral inductor |
| Open access | No (IEEE subscription) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- **Problem:** Silicon-based on-chip spiral inductors suffer severe quality-factor ($Q$) degradation at RF due to electric-field ohmic dissipation and magnetically induced eddy currents in the lossy silicon substrate, while existing simulation-only or complex micromachining/SOI solutions lack a simple systematic design flow or CMOS compatibility.
- **Method:** The authors decompose the inductor $Q$-vs.-frequency curve into three key factors—low-frequency slope ($S_L$), high-frequency slope ($S_H$), and resonant frequency ($f_r$)—to map circuit specifications to equivalent-circuit element values ($R_s, C_s, C_{\text{ox}}, R_{\text{si}}, C_{\text{si}}$), and combine an optimized thin, lightly doped grounded poly-silicon shield ($0.05\,\mu\text{m}$, $10^{15}\text{–}10^{16}\text{ cm}^{-3}$) with post-fabrication proton implantation ($15\text{ MeV}$, $10^{16}\text{ cm}^{-2}$).
- **Main result:** Measured on 4-nH Al spiral inductors, the optimized poly shield alone increases $Q_{\max}$ by 37% (4.65 to 6.39), proton implantation alone increases $Q_{\max}$ by 54% (4.65 to 7.15), and their combination achieves a multiplicative 122% $Q_{\max}$ improvement (4.65 to 10.33) without altering inductance ($L_s \approx 3.88\text{–}3.91\text{ nH}$).
- **Why it matters:** Demonstrates a practical, CMOS-compatible two-line defense against substrate loss where noncrystalline poly-Si retains its shielding conductivity after proton bombardment, with IE3D simulations projecting up to 188% and 356% $Q_{\max}$ gains if combined with $1\text{-}\mu\text{m}$ and $3\text{-}\mu\text{m}$ Cu metallization.

## Problem statement

On-chip spiral inductors integrated on standard silicon substrates are essential for silicon-based RFICs and system-on-chip (SOC) handheld communication transceivers, yet achieving both a designated inductance ($L$) and a high quality factor ($Q$) remains difficult. At high frequencies, two substrate-related loss mechanisms degrade $Q$: (1) transient electric fields radiating from the spiral metal strips penetrate the lossy silicon substrate and cause ohmic dissipation, and (2) time-varying magnetic fields from the quasi-TEM EM wave induce eddy currents in the substrate, subtracting from stored magnetic energy.

Prior mitigation techniques such as surface micromachining or silicon-on-insulator (SOI) substrates introduce complicated, non-standard process steps, while earlier grounded poly-silicon shields yielded unsatisfactory results because their film thickness and doping concentration were not optimized (either inducing eddy currents on overly conductive poly or becoming transparent to fields when overly insulating). Furthermore, designers lacked a straightforward, systematic procedure linking target $Q(f)$ specifications directly to physical equivalent-circuit parameters.

## Motivation

The rapid push toward single-chip CMOS SOC integration for handheld wireless communications demands high-$Q$ passive inductors fabricated in standard or minimally augmented CMOS processes. Relying solely on SPICE or EM simulators without physical insight makes inductor optimization slow and ad hoc. A systematic design methodology coupled with a CMOS-compatible substrate-loss suppression technique (grounded poly-Si shield + localized passive-element proton implantation) enables high-$Q$ inductors on standard silicon without expensive SOI or micromachining.

## Prior art

- **Physical modeling & analytical foundations:** Greenhouse [5] analyzed planar rectangular inductors and substrate effects; Yue and Wong [4] established the physical $\pi$-equivalent circuit model of spiral inductors on silicon ($L_s, R_s, C_s, C_{\text{ox}}, R_{\text{si}}, C_{\text{si}}$) used as the foundation in this paper.
- **EM/SPICE-assisted design:** Long and Copeland [3] and Ragonese et al. [2] used 2D EM simulators and characterization to model and design monolithic inductors, while Craninckx and Steyaert [1] demonstrated hollow spiral inductors in a 1.8-GHz CMOS VCO.
- **Substrate-loss reduction via micromachining / porous Si:** Yoon et al. [6] used surface-micromachined solenoid inductors on Si/glass, and Nam and Kwon [7] used thick oxidized porous silicon (OPS) substrates; both require complex non-standard processing.
- **Diffused / patterned ground shields:** Yoshitomi et al. [8] used channel-stop diffused shields and Yue and Wong [9] introduced patterned ground shields (PGS) in poly-Si; the authors note prior poly-shield efforts neglected doping/thickness optimization.
- **Proton implantation:** Liao et al. [10] demonstrated creating local semi-insulating regions on silicon wafers via proton implantation to realize high-$Q$ inductors. This work extends [9] and [10] by optimizing poly-Si thickness/doping and combining both techniques for multiplicative $Q_{\max}$ enhancement.

## Category of work

Primary: `circuit-design`  
Secondary: `circuit-theory`  
Note: On-chip spiral inductor design methodology ($Q$-curve key-factor decomposition) and CMOS-compatible substrate-loss reduction via optimized poly-Si shielding and proton implantation.

## Method / approach

### 1. Equivalent-Circuit Model and $Q$-Curve Key-Factor Analysis

Starting from the single-port grounded parallel equivalent-circuit model (Fig. 1, adapted from [4]), the element parameters are defined by geometry and process parameters:

$$R_s \approx \frac{l}{w \cdot \sigma \cdot \delta (1 - e^{-t/\delta})}$$

$$C_s = (n - 1) \cdot w^2 \cdot \frac{\varepsilon_{\text{ox}}}{t_{\text{ILD}(M1/M2)}}$$

$$C_{\text{ox}} = w \cdot l \cdot \frac{\varepsilon_{\text{ox}}}{t_{\text{ox}}}$$

$$R_{\text{si}} = \frac{2}{w \cdot l \cdot G_{\text{sub}}}, \qquad C_{\text{si}} = \frac{w \cdot l \cdot C_{\text{sub}}}{2}$$

where $w$, $l$, $t$, and $n$ are the metal width, total length, thickness, and number of turns; $\sigma$ and $\delta$ are the dc conductivity and skin depth of Al; $t_{\text{ILD}(M1/M2)}$ is the interlevel dielectric thickness between M1 and M2; $t_{\text{ox}}$ is the oxide thickness to the substrate; and $C_{\text{sub}}, G_{\text{sub}}$ are substrate capacitance and conductance per unit area. The quality factor is:

$$Q = \frac{\omega L_s}{R_s} \cdot \frac{R_p}{R_p + \left[(\omega L_s / R_s)^2 + 1\right] R_s} \cdot \left[1 - (C_p + C_s) \cdot \left(\omega^2 L_s + \frac{R_s^2}{L_s}\right)\right]$$

with

$$R_p = \frac{1}{\omega^2 C_{\text{ox}}^2 R_{\text{si}}} + \frac{R_{\text{si}}(C_{\text{ox}} + C_{\text{si}})^2}{C_{\text{ox}}^2}, \qquad C_p = C_{\text{ox}} \cdot \frac{1 + \omega^2 (C_{\text{ox}} + C_{\text{si}}) C_{\text{si}} R_{\text{si}}^2}{1 + \omega^2 (C_{\text{ox}} + C_{\text{si}})^2 R_{\text{si}}^2}$$

The $Q(f)$ curve is decomposed into three key factors (Fig. 2):
1. **Low-frequency slope** $S_L = Q_w / f_w$ (controlled predominantly by $R_s$, via empirical relation $R_s = 6.06 \times L_s / S_L$).
2. **Resonant frequency** $f_r$ (sets total capacitance $C_s + C_{\text{si}} \approx C_{\text{tot}} = 1 / [(2\pi f_r)^2 L_s]$).
3. **High-frequency slope** $S_H = -Q_{\max} / (f_r - f_{Q\max})$ (dominated by $R_{\text{si}}$, followed by $C_{\text{ox}}$ and $R_s$).

The systematic design flowchart (Fig. 5) takes target $(L_s, f_w, Q_w, f_r, Q_{\max}, f_{Q\max})$, determines $R_s$ from $S_L$, extracts $C_s + C_{\text{si}}$ from $f_r$, and tunes $C_{\text{ox}}$ and $R_{\text{si}}$ to achieve $S_H$.

### 2. Dual Substrate-Loss Suppression (Optimized Poly Shield + Proton Implant)

- **Grounded poly-Si shield (first line of defense):** Inserted beneath the TEOS oxide to intercept transient electric fields and quasi-TEM EM waves. Using IE3D EM simulations, the poly-Si thickness is minimized to the process controllability limit ($t_{\text{poly}} = 0.05\,\mu\text{m}$) and phosphorus doping is optimized to $N_D \in [10^{15}, 10^{16}]\text{ cm}^{-3}$ (low enough to avoid eddy currents on the shield, high enough not to be transparent to fields).
- **Proton implantation (second line of defense):** Post-metallization proton bombardment ($15\text{ MeV}$, $10^{16}\text{ cm}^{-2}$) creates deep-level carrier traps in the crystalline Si substrate, annihilating free carriers and raising $R_{\text{si}}$ without degrading the noncrystalline poly-Si shield conductivity.

## Experimental setup

- **Fabrication process:** Standard Si wafer with $0.8\text{-}\mu\text{m}$ wet oxidation, followed by thin-film poly-Si deposition ($0.05\,\mu\text{m}$). Phosphorus implantation with dosage from $5 \times 10^{11}$ to $5 \times 10^{12}\text{ cm}^{-2}$ was performed across separate test wafers to form $n^-$ poly-Si. A $1\text{-}\mu\text{m}$ PECVD TEOS $\text{Si(OC}_2\text{H}_5)_4$ insulation layer was deposited, contact holes were opened with $\text{CoSi}_2$ formation to ground the poly-Si, and $1\text{-}\mu\text{m}$ Al M1 underpass was sputtered. A second $1\text{-}\mu\text{m}$ TEOS ILD and vias were formed, followed by $1\text{-}\mu\text{m}$ Al M2 spiral body.
- **Test inductor geometry:** 3.5-turn (and 4-nH class; $L_s = 3.88\text{–}3.91\text{ nH}$) square spiral inductors with metal width $w = 10\,\mu\text{m}$ and spacing $s = 4\,\mu\text{m}$ (Fig. 6).
- **Proton implantation:** Tested at $400\text{ keV}$ ($1\times 10^{16}\text{ cm}^{-2}$) and $15\text{ MeV}$ ($1\times 10^{16}$ and $2\times 10^{16}\text{ cm}^{-2}$), with optimal condition $15\text{ MeV}$, $1\times 10^{16}\text{ cm}^{-2}$.
- **RF characterization:** Measured before and after proton implant using an HP 8510C network analyzer with standard SOLT calibration and pad de-embedding.
- **EM simulation:** Zeland IE3D used for poly-Si thickness/doping sweeps and Cu metallization projections ($1\text{-}\mu\text{m}$ and $3\text{-}\mu\text{m}$ Cu).

## Results summary

- **Individual vs. combined $Q_{\max}$ improvement (Table I, Fig. 10(a)):** Relative to the baseline unshielded Al inductor ($Q_{\max} = 4.65$, $R_{\text{si}} = 676\,\Omega$, $C_{\text{ox}} = 161\text{ fF}$, $S_H = -0.6\text{ GHz}^{-1}$):
  - *Poly-shielded only:* $C_{\text{ox}}$ drops by ~31.7% (paper states 30%, $161 \to 110\text{ fF}$) and $R_{\text{si}}$ nearly doubles ($676 \to 1263\,\Omega$), raising $Q_{\max}$ by **37%** to 6.39 ($S_H = -0.78\text{ GHz}^{-1}$).
  - *Proton-implanted only:* $R_{\text{si}}$ increases ~2.67× ($676 \to 1808\,\Omega$), raising $Q_{\max}$ by **54%** to 7.15 ($S_H = -1.08\text{ GHz}^{-1}$).
  - *Combined poly shield + proton implant:* $C_{\text{ox}}$ drops to $52.2\text{ fF}$ and $R_{\text{si}}$ rises 5.27× to $3561\,\Omega$, producing a multiplicative **122%** $Q_{\max}$ improvement to **10.33** ($S_H = -2.1\text{ GHz}^{-1}$).
- **Inductance stability:** Across all four test keys, $L_s$ remains virtually unchanged at $3.88\text{–}3.91\text{ nH}$ (Fig. 10(b), Table I).
- **Poly-Si process window:** Thinning poly-Si improves $Q_{\max}$ ($Q_{\max} = 5.64 - 0.64 \log_{10} t_{\text{poly}}$), bounded by $0.05\,\mu\text{m}$ process control (Fig. 7). Optimal doping is $10^{15}\text{–}10^{16}\text{ cm}^{-3}$ (Fig. 8).
- **Proton energy/dose sensitivity:** $15\text{ MeV}$ at $1\times 10^{16}\text{ cm}^{-2}$ outperforms $400\text{ keV}$ (which only penetrates shallowly) and $2\times 10^{16}\text{ cm}^{-2}$ (Fig. 9).
- **Copper metallization projection (IE3D):** Replacing $1\text{-}\mu\text{m}$ Al with $1\text{-}\mu\text{m}$ or $3\text{-}\mu\text{m}$ Cu projects $Q_{\max}$ increments of **188%** and **356%**, respectively (Fig. 11).

## Contributions

- Proposed a systematic spiral inductor design procedure based on decomposing the $Q$-vs.-frequency curve into three key factors ($S_L$, $S_H$, $f_r$) and mapping them directly to equivalent-circuit element values.
- Identified and established the poly-silicon thickness ($0.05\,\mu\text{m}$) and doping concentration ($10^{15}\text{–}10^{16}\text{ cm}^{-3}$) process window for effective grounded shielding without shield eddy-current degradation.
- Demonstrated that combining an optimized grounded poly-Si shield with $15\text{-MeV}$ proton implantation yields a multiplicative 122% $Q_{\max}$ improvement (from 4.65 to 10.33) for 4-nH CMOS spiral inductors without affecting inductance.
- Verified experimentally that proton implantation does not degrade the conductivity/shielding effectiveness of noncrystalline poly-Si.

## Innovations

- **Key-factor $Q$-curve inversion flow:** Rather than iterative blind EM sweeps, converts target $(L_s, f_w, Q_w, f_r, Q_{\max}, f_{Q\max})$ into $R_s$ (via $S_L = 6.06 L_s / R_s$? specifically $R_s = 6.06 \times L_s / S_L$), $C_s + C_{\text{si}}$ (via $f_r$), and $(C_{\text{ox}}, R_{\text{si}})$ (via $S_H$).
- **Two-line substrate defense exploiting crystal-vs-poly-Si asymmetry:** *Analysis:* Combining a solid (unpatterned) lightly doped poly-Si shield with high-energy proton implantation exploits the fact that proton-induced deep traps annihilate carriers in crystalline Si while leaving noncrystalline poly-Si conductive enough to terminate electric fields.

## Limitations and future work

- **Process thickness floor:** Poly-Si thickness is limited to $\ge 0.05\,\mu\text{m}$ by current process controllability, capping the achievable $Q_{\max}$ gain from thinner shields (Fig. 7).
- **Proton implantation energy and targeting:** Requires high-energy ($15\text{ MeV}$) proton bombardment, which the authors note can be focused on passive elements only, though it adds a post-CMOS irradiation step.
- **Al vs. Cu metallization:** Experimental silicon results use $1\text{-}\mu\text{m}$ Al metallization; the 188% and 356% $Q_{\max}$ improvements for $1\text{-}\mu\text{m}$ and $3\text{-}\mu\text{m}$ Cu are IE3D simulation projections (Fig. 11) requiring future silicon validation.

## Research opportunity

1. **Gap from prior art:** Prior poly-Si shields [8], [9] either used heavily doped gate poly (causing eddy currents) or lacked systematic doping/thickness co-optimization, while proton implantation alone [10] still left electric-field coupling through $C_{\text{ox}}$ unshielded.
2. **Gap from this paper:** The design flow relies on an empirical $R_s = 6.06 \times L_s / S_L$ fit calibrated to a specific 3.5-turn/$4\text{-nH}$ geometry, uses a solid rather than patterned poly shield, and only simulates Cu metallization without measuring thermal/aging stability of proton-induced traps.
3. **Concrete opportunities:**
   - *Analysis:* Combine the optimized $10^{15}\text{–}10^{16}\text{ cm}^{-3}$ poly-Si doping window with patterned ground shield (PGS) slotting (cf. [9]) to test whether slotting further suppresses residual shield eddy currents at higher doping or thicker poly.
   - *Analysis:* Validate the IE3D-projected 188%–356% $Q_{\max}$ gains (Fig. 11) in a modern Cu-BEOL CMOS process with thick top metal, and test whether the empirical $6.06$ factor in Fig. 5 generalizes across $1\text{–}10\text{ nH}$ inductors.
   - *Analysis:* Characterize long-term thermal annealing stability of the $15\text{-MeV}$ proton-induced deep traps under standard CMOS packaging/burn-in temperatures ($150\text{–}250\,^\circ\text{C}$).

## Pros and cons

### Pros

- **Clear physical and circuit insight:** The $S_L / S_H / f_r$ decomposition cleanly separates conductor loss ($R_s$) from substrate loss ($R_{\text{si}}, C_{\text{ox}}$) and parasitic capacitance ($C_s + C_{\text{si}}$), giving designers an intuitive tuning roadmap (Figs. 2–5).
- **Strong experimental validation:** Fabricates and measures four controlled test keys (Table I, Fig. 10) with SOLT de-embedding, demonstrating a 122% $Q_{\max}$ boost (4.65 to 10.33) with zero inductance penalty.
- **Process-window quantification:** Explicitly maps out poly-Si thickness (Fig. 7), doping concentration (Fig. 8), and proton energy/dose (Fig. 9) rather than reporting a single point design.

### Cons

- **Empirical design constant:** *Analysis:* The flowchart equation $R_s = 6.06 \times L_s / S_L$ (Fig. 5) is an empirical fit without derivation or sensitivity bounds across different inductor geometries or metal stacks.
- **High-energy proton beam requirement:** *Analysis:* Achieving the best $Q_{\max}$ requires $15\text{-MeV}$ proton implantation (whereas $400\text{ keV}$ gives much smaller gains, Fig. 9), which is non-standard in commercial CMOS foundries and poses masking/reliability questions for nearby active transistors.
- **Minor text/table discrepancies:** *Analysis:* In Section IV, the text states $C_{\text{ox}}$ decreases by 30% with poly shield, while Table I shows $161 \to 110\text{ fF}$ (31.7%), and the $2\times 10^{16}\text{ cm}^{-2}$ proton dose curve in Fig. 9 underperforms $1\times 10^{16}\text{ cm}^{-2}$ without a detailed physical explanation.

## Benchmarks and tables

### Table I: EXTRACTED PARAMETER VALUES OF THE COMPONENTS IN THE EQUIVALENT-CIRCUIT MODEL

Source page 4.  
Image: [table_i.png](./tables/table_i.png) (image-only table in PDF; transcribed manually).  
Description: Extracted equivalent-circuit parameters ($L_s, R_s, C_p, C_{\text{ox}}, C_{\text{si}}, R_{\text{si}}$), $Q$-curve slopes ($S_L, S_H$), and peak quality factor ($Q_{\max}$) across the four fabricated test structures.

| Test keys | No shield | Poly shielded | Proton implanted | Poly shielded & proton implant |
|---|---|---|---|---|
| $L_s$ (nH) | 3.88 | 3.91 | 3.88 | 3.90 |
| $R_s$ ($\Omega$) | 9.37 | 9.33 | 9.17 | 9.31 |
| $C_p$ (fF) | 9.24 | 9.24 | 9.24 | 9.24 |
| $C_{\text{ox}}$ (fF) | 161 | 110 | 113 | 52.2 |
| $C_{\text{si}}$ (fF) | 21.1 | 18.4 | 19.9 | 18.6 |
| **$R_{\text{si}}$ ($\Omega$)** | **676** | **1263** | **1808** | **3561** |
| $S_L$ | 2.4 | 2.44 | 2.48 | 2.52 |
| **$S_H$** | **-0.6** | **-0.78** | **-1.08** | **-2.1** |
| **$Q_{\max}$** | **4.65** | **6.39** | **7.15** | **10.33** |

## Figures

### Figure 1: Circuit model and corresponding element parameters determined by the device structure and process conditions.

![Figure 1](./figures/figure_01.png)

*Page 2. Interpretation: Physical cross-section of the spiral inductor over silicon mapped to its single-port grounded parallel $\pi$-equivalent circuit ($L_s, R_s, C_s, C_{\text{ox}}, R_{\text{si}}, C_{\text{si}}$).*

### Figure 2: Q curve of a spiral inductor with the $Q_{\max}$ value and corresponding $f_{Q\max}$ set by key factors $S_L$, $S_H$, and $f_r$.

![Figure 2](./figures/figure_02.png)

*Page 2. Interpretation: Decomposition of the $Q$-vs.-frequency curve into low-frequency tangent $S_L$, high-frequency tangent $S_H$, and self-resonant frequency $f_r$, which together determine $Q_{\max}$ and $f_{Q\max}$.*

### Figure 3: General trend of maximum Q factor with corresponding variations of element parameters.

![Figure 3](./figures/figure_03.png)

*Page 2. Interpretation: Parametric sensitivity of $Q_{\max}$ to $L_s, R_s, C_s, C_{\text{ox}}, R_{\text{si}},$ and $C_{\text{si}}$ for a $3.3\text{-nH}$ inductor ($T=4, W=10\,\mu\text{m}, S=4\,\mu\text{m}, D_i=120\,\mu\text{m}$), showing $L_s, R_s, C_{\text{ox}},$ and $R_{\text{si}}$ have the strongest impact.*

### Figure 4: Influence of element-parameter variation on key factors of spiral inductors.

![Figure 4](./figures/figure_04.png)

*Page 3. Interpretation: Simulated trajectories of $S_L$ and $S_H$ versus $Q_{\max}$ for $L_s = 3.3\text{ nH}$, showing $R_s$ governs $S_L$ while $R_{\text{si}}$ dominates $S_H$.*

### Figure 5: Flowchart of designing optimal spiral inductors.

![Figure 5](./figures/figure_05.png)

*Page 3. Interpretation: Step-by-step systematic design flow converting target $(L_s, f_w, Q_w, f_r, Q_{\max}, f_{Q\max})$ into $R_s$ (via $S_L$), $C_s + C_{\text{si}}$ (via $f_r$), and $(C_{\text{ox}}, R_{\text{si}})$ (via $S_H$).*

### Figure 6: Micrograph and corresponding cross-sectional view of the test structure with a poly shielding layer.

![Figure 6](./figures/figure_06.png)

*Page 3. Interpretation: Die micrograph and schematic cross-section of the fabricated spiral inductor ($1\text{-}\mu\text{m}$ Al M2, $1\text{-}\mu\text{m}$ TEOS, $1\text{-}\mu\text{m}$ Al M1 underpass, $1\text{-}\mu\text{m}$ TEOS, $0.05\text{-}\mu\text{m}$ grounded poly-Si shield) under $15\text{-MeV}$, $10^{16}\text{ cm}^{-2}$ proton irradiation.*

### Figure 7: Process window of poly-silicon thickness for $Q_{\max}$ improvement.

![Figure 7](./figures/figure_07.png)

*Page 4. Interpretation: IE3D simulation of $Q_{\max}$ vs. poly-Si thickness ($N_D = 3.16 \times 10^{16}\text{ cm}^{-3}$) following $Q_{\max} = 5.64 - 0.64 \log_{10} t_{\text{poly}}$, with process controllability limiting $t_{\text{poly}} \ge 0.05\,\mu\text{m}$.*

### Figure 8: Process window of poly-silicon doping concentration for $Q_{\max}$ refinement.

![Figure 8](./figures/figure_08.png)

*Page 4. Interpretation: IE3D simulation of $Q_{\max}$ vs. poly-Si doping ($t_{\text{poly}} = 0.05\,\mu\text{m}$) fitted by $Q_{\max} = -0.48(\log_{10} N_D)^2 + 14.74 \log_{10} N_D - 105.96$, establishing an optimal process window of $10^{15}\text{–}10^{16}\text{ cm}^{-3}$.*

### Figure 9: Improvement of Q curve with various proton implant conditions.

![Figure 9](./figures/figure_09.png)

*Page 4. Interpretation: Measured $Q$ vs. frequency for a $4\text{-nH}$ inductor before and after proton implantation at $400\text{ keV}$ ($1\times 10^{16}\text{ cm}^{-2}$) and $15\text{ MeV}$ ($1\times 10^{16}$ and $2\times 10^{16}\text{ cm}^{-2}$), with $15\text{ MeV}, 1\times 10^{16}\text{ cm}^{-2}$ yielding the highest $Q$.*

### Figure 10: (a) Q-value improvement by various test structures and process conditions. (b) Inductance of various test structures and process conditions.

![Figure 10](./figures/figure_10.png)

*Page 5. Interpretation: Measured $Q$ (a) and inductance $L$ (b) for the four test structures ($L_s = 4\text{ nH}$), confirming $Q_{\max}$ improves by 37% (poly shield), 54% (proton implant), and 122% (combined) while inductance remains unchanged.*

### Figure 11: Frequency dependence of a Q factor for 3.5-turn inductors with different metallization technology.

![Figure 11](./figures/figure_11.png)

*Page 5. Interpretation: Simulated $Q$ vs. frequency for 3.5-turn $4\text{-nH}$ inductors comparing $1\text{-}\mu\text{m}$ Al against $1\text{-}\mu\text{m}$ Cu (188% $Q_{\max}$ gain) and $3\text{-}\mu\text{m}$ Cu (356% $Q_{\max}$ gain).*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported |
| Data | Not reported |
| Supplement | Not reported |

## References

1. J. Craninckx and M. S. J. Steyaert, "A 1.8-GHz low-phase-noise CMOS VCO using optimized hollow spiral inductors," *IEEE J. Solid-State Circuits*, vol. 32, no. 5, pp. 736–744, May 1997 DOI: not found `[error]`
2. E. Ragonese, G. Girlando, and G. Palmisano, "A very accurate design of monolithic inductors in a 2D EM simulator," in *IEEE Electronics, Circuits, Systems Technique Dig.*, vol. 3, 2002, pp. 1199–1202 DOI: [10.1109/icecs.2002.1046468](https://doi.org/10.1109/icecs.2002.1046468) `[resolved]`
3. J. R. Long and M. A. Copeland, "The modeling, characterization, and design of monolithic inductors for silicon RF IC's," *IEEE J. Solid-State Circuits*, vol. 32, no. 3, pp. 357–369, Mar. 1997 DOI: not found `[error]`
4. C. P. Yue and S. S. Wong, "Physical modeling of spiral inductors on silicon," *IEEE Trans. Electron Devices*, vol. 47, no. 3, pp. 560–568, Mar. 2000 DOI: [10.1109/16.824729](https://doi.org/10.1109/16.824729) `[resolved]`
5. H. M. Greenhouse, "Design of planar rectangular microelectronic inductors," *IEEE Trans. Parts, Hybrids, Packag.*, vol. PHP-10, no. 2, pp. 101–109, 1974 DOI: [10.1109/tphp.1974.1134841](https://doi.org/10.1109/tphp.1974.1134841) `[resolved]`
6. J. B. Yoon, B. K. Kim, C. H. Han, E. Yoon, and C. K. Kim, "Surface micromachined solenoid on-Si and on-glass inductors for RF applications," *IEEE Electron Device Lett.*, vol. 20, no. 9, pp. 487–489, Sep. 1999 DOI: [10.1109/55.784461](https://doi.org/10.1109/55.784461) `[resolved]`
7. C. M. Nam and Y. S. Kwon, "High-performance planar inductor on thick oxidized porous silicon (OPS) substrate," *IEEE Microwave Guided Wave Lett.*, vol. 7, no. 8, pp. 236–238, Aug. 1997 DOI: [10.1109/75.605489](https://doi.org/10.1109/75.605489) `[resolved]`
8. T. Yoshitomi, Y. Sugawara, E. Morifuji, T. Ohguro, H. Kimijima, T. Morimoto, H. S. Momose, Y. Katsumata, and H. Iwai, "On-chip spiral inductors with diffused shields using channel-stop implant," in *Int. Electron Devices Meeting Tech. Dig.*, 1998, pp. 540–543 DOI: [10.1109/iedm.1998.746416](https://doi.org/10.1109/iedm.1998.746416) `[resolved]`
9. C. P. Yue and S. S. Wong, "On-chip spiral inductors with patterned ground shields for Si-based RF ICs," *IEEE J. Solid-State Circuits*, vol. 33, no. 5, pp. 743–752, May 1998 DOI: not found `[error]`
10. C. P. Liao, T. H. Huang, C. Y. Lee, D. Tang, S. M. Lan, T. N. Yang, and L. F. Lin, "Method of creating local semi-insulating regions on silicon wafers for device isolation and realization of high-Q inductors," *IEEE Electron Device Lett.*, vol. 19, no. 12, pp. 461–462, Dec. 1998 DOI: not found `[error]`
## Extraction notes

- Pass 0: scaffold; extract figures/tables; `audit_manifest.json` generated
- Pass 0.5: `verify_caption_crops.py` exited 0
- Pass 1: initial draft (UTF-8)

### Pass 2 audit log:

- Page 1: Checked title, all 4 author names and affiliations (CCIT/NDU, Taiwan), IEEE TMTT vol. 53 no. 2 pp. 523–528 (Feb. 2005), DOI `10.1109/TMTT.2004.841216`, abstract, Introduction, and Eqs. (1)–(5) of Section II.
- Page 2: Checked Eqs. (6)–(8), definitions of $S_L, S_H, f_r$, Figs. 1–3 captions and plot labels, and design-procedure intro.
- Page 3: Checked Figs. 4–6 captions and flowchart/cross-section details, Section III Experimental (wet oxidation $0.8\,\mu\text{m}$, poly-Si $0.05\,\mu\text{m}$, P implant $5\times 10^{11}$–$5\times 10^{12}\text{ cm}^{-2}$, $1\text{-}\mu\text{m}$ TEOS, $\text{CoSi}_2$, $1\text{-}\mu\text{m}$ Al M1/M2, $w=10\,\mu\text{m}$, $s=4\,\mu\text{m}$, HP 8510C SOLT), and Section IV start.
- Page 4: Checked Figs. 7–9 captions and empirical fit equations, Table I (`table_i.png`) all 9 rows × 4 test keys, and Section IV discussion of $C_{\text{ox}}$ and $R_{\text{si}}$ changes.
- Page 5: Checked Figs. 10–11 captions, 37%/54%/122% $Q_{\max}$ gains, 188%/356% Cu simulation projections, Section V Conclusion, Acknowledgment, and Refs [1]–[3].
- Page 6: Checked Refs [4]–[10] and author biographies.

### Pass 3 accuracy audit:

- Verified: All 4 author names/order, venue, DOI, Eqs. (1)–(8), process parameters, and all 10 references against PDF pages 1–6.
- Verified: All 9 rows × 4 test-key columns in Table I against `tables/table_i.png` (units, signs on $S_H$, bolded $R_{\text{si}}, S_H, Q_{\max}$).
- Verified: All 11 figure captions and PNG embeds (`figure_01.png` through `figure_11.png`).

### Pass 3: Figure selection

- Fig. 1: `c_column_raster` — complete spiral model + schematic + 2-line caption
- Fig. 2: `z_manual` — includes full 2-line caption and $Q_{\max}/f_{Q\max}$ subscripts with white-pad 12
- Fig. 3: `c_column_raster` — complete plot + legend + 2-line caption
- Fig. 4: `e_near_caption_drawing` — excludes running header at top while keeping full plot + 2-line caption
- Fig. 5: `c_column_raster` — complete flowchart + caption
- Fig. 6: `e_near_caption_drawing` — excludes running header at top while keeping micrograph + cross-section + 2-line caption
- Fig. 7: `a_column_vector` — includes complete right edge of caption clipped in `c_column_raster`
- Fig. 8: `z_manual` — includes full 2-line caption and $Q_{\max}$ subscript with white-pad 12
- Fig. 9: `c_column_raster` — complete plot + legend + caption
- Fig. 10: `e_near_caption_drawing` — excludes running header at top while keeping both (a) and (b) panels + 2-line caption
- Fig. 11: `c_column_raster` — complete plot + legend + 2-line caption
