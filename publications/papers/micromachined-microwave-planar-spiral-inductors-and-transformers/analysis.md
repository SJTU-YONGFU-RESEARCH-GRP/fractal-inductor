# Micromachined Microwave Planar Spiral Inductors and Transformers

## Bibliographic information

| Field | Value |
|-------|-------|
| Authors | Renato P. Ribas, Jérome Lescot, Jean-Louis Leclercq, Jean Michel Karam, Fabien Ndagijimana |
| Affiliations | TIMA Laboratory, Grenoble, France (R. P. Ribas, J. M. Karam); LEMO, Grenoble, France / Simplex, Sunnyvale, CA, USA (J. Lescot); LEOM, Ecole Centrale de Lyon, Ecully, France (J.-L. Leclercq); LEMO / ENSERG / Université Joseph Fourier, Grenoble, France (F. Ndagijimana) |
| Venue | IEEE Transactions on Microwave Theory and Techniques |
| Venue type | journal |
| Year | 2000 |
| Volume / issue / pages | Vol. 48, No. 8, pp. 1326–1335 (August 2000) |
| Paper DOI | [10.1109/22.859477](https://doi.org/10.1109/22.859477) |
| arXiv | Not applicable |
| URL | https://doi.org/10.1109/22.859477 |
| Keywords | Inductors, micromachined devices, micromachining, MMIC, planar transformers, suspended microstrip |
| Open access | No (© 2000 IEEE; PII S 0018-9480(00)06532-7) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- **Problem:** Monolithic planar spiral inductors and transformers in microwave ICs (MMICs) suffer from severe substrate shunt and inter-wire fringing parasitic capacitances that degrade quality factor ($Q$) and cap self-resonant frequency ($f_{\text{res}}$), while conventional membrane-supported micromachined inductors require long etch times that risk damaging pads and passivation.
- **Method:** Uses maskless, post-process front-side bulk wet etching in a commercial 0.2-µm GaAs HEMT MMIC process (PML D02AH) via stacked dielectric/passivation "open areas" ($\ge 4\ \mu\text{m}$ wide) placed between every turn so each spiral strip is suspended individually over an air gap, removing both underlying GaAs and inter-turn dielectric.
- **Main results:** Across 0.5–15 GHz on-wafer measurements, a 12-nH 7-turn inductor increases its modeled $Q_{\max}$ from 5.1 (at 3.1 GHz) to 13.3 (at 7.7 GHz) at 42-µm etch depth (with raw measured $Q_{\max}$ reaching ~20–21 near 7 GHz at 45-µm depth) and shifts $f_{\text{res}}$ from 5.3 to 13.4 GHz; a 4.8-nH 5-turn inductor increases modeled $Q_{\max}$ from 11.5 to 18.9 and $f_{\text{res}}$ from 10.5 to 17.1 GHz; an interleaved 1:1 transformer reduces shunt capacitance $C_p = C_s$ from 40 to 15 fF and interwinding capacitance $C_m$ from 200 to 80 fF at 42-µm depth.
- **Thermal/mechanical trade-off:** ANSYS FEM simulations show suspended spirals withstand 100-$g$ ($980\ \text{m/s}^2$) acceleration with maximum stress (~50 kPa in outer dielectric support arms for 6 turns) orders of magnitude below $\text{SiO}_2$ fracture strength (50–55 MPa), whereas poor thermal conduction of suspended strips causes self-heating ($\Delta T_{\max}$ up to ~215 K for 6 turns at worst-case PML metal current), which increases series resistance via metal TCR ($\sim 5 \times 10^{-3}\ \text{K}^{-1}$).

## Problem statement

Monolithic microwave integrated circuits (MMICs) for wireless communications, GPS/DBS satellite receivers, millimeter-wave radiometers, and automotive systems rely on on-chip passive elements—transmission lines, planar spiral inductors, and planar transformers—whose high-frequency performance lags active transistor cutoff frequencies due to resistive losses and substrate/fringing parasitic capacitances. In planar spiral inductors, parasitic capacitances to the ground plane ($C_i, C_o$) and fringing/underpass capacitance between turns ($C_s$) limit both the self-resonant frequency ($f_{\text{res}}$) and the peak quality factor ($Q_{\max}$). In planar spiral transformers, strong interwinding fringing capacitance ($C_m$) alongside shunt capacitances ($C_p, C_s$) severely limits operating bandwidth.

While micromachining has been explored to place planar passives on suspended dielectric membranes, releasing an entire multi-turn spiral as a single large membrane requires prolonged bulk etching. Extended exposure to etchants risks damaging bond-pad metallization and passivation layers, and the remaining continuous dielectric membrane between adjacent metal turns still contributes inter-turn fringing capacitance.

## Motivation

Achieving higher $Q$ and extended $f_{\text{res}}$ in MMIC passives without adding custom lithography masks, modifying foundry front-end processes, or compromising active-device integration is critical for low-cost, volume-manufacturable microwave filters, matching networks, and low-noise amplifiers. A maskless post-process front-side bulk micromachining step compatible with an industrial GaAs HEMT foundry process (Philips Microwave Limeil 0.2-µm D02AH) offers immediate applicability to standard multi-project wafer (MPW/CMP) designs, while exploiting small open-area design rules (4 µm minimum) enables individual-strip suspension with an etch time determined only by single-trace width rather than total inductor footprint.

## Prior art

The paper situates its approach against two main bodies of prior work:

- **Process/layout enhancements in silicon and GaAs passives:** Multilevel interconnects, high-resistivity substrates, Cu-damascene metallization in place of Al, and monolithic passive design methodologies on Si/GaAs [1]–[6], as well as classical analytical modeling via Grover's inductance formulas [20], Greenhouse's rectangular spiral mutual-inductance summation [22], Pettenpaul's GaAs CAD skin-effect resistance equations [19], Frlan et al.'s interwound spiral transformer model [14], and Rabjohn's monolithic transformer analysis [15].
- **Micromachined microwave passives:** Membrane-supported and shielded lumped elements and coupled-line filters [7]–[8], notably Chang, Abidi, and Gaitan's large membrane-suspended CMOS inductors requiring long cavity etching [9], Milanovic et al.'s CMOS micromachined transmission lines [10], López-Villegas et al.'s CMOS/Si micromachined RF passives [11], and the authors' own prior characterization of maskless front-side bulk micromachining in the PML 0.2-µm GaAs HEMT process [13], [17]. Unlike membrane-supported spirals [9], the proposed topology etches around every individual spiral turn to shorten release time and remove inter-wire dielectric.

## Category of work

Primary: `circuit-design`  
Secondary: `circuit-theory`  
Note: Bulk-micromachined suspended GaAs HEMT MMIC spiral inductors and transformers, analytical/2-D MOM lumped-element modeling, and ANSYS FEM electro-thermal/mechanical reliability evaluation.

## Method / approach

### 1. Maskless Front-Side Bulk Micromachining
Using the commercial PML 0.2-µm GaAs HEMT D02AH process (100-µm-thick semi-insulating GaAs substrate, $\varepsilon_r = 12.9$, with backside ground plane; dielectric stack of $0.85\ \mu\text{m}$ $\text{SiO}_2$ with $\varepsilon_r = 5$ and $0.15\ \mu\text{m}$ $\text{Si}_3\text{N}_4$ with $\varepsilon_r = 7$), "open areas" are defined in standard CAD layout by stacking dielectric and passivation openings down to the GaAs surface (minimum open-area width $4\ \mu\text{m}$).

- **Pre-clean:** $\text{HCl}:\text{H}_2\text{O}\ (1:10)$ for 20 s, DI water rinse for 10 s, $\text{NH}_4\text{OH}:\text{H}_2\text{O}\ (1:1)$ for 20 s, and $\text{N}_2$ dry.
- **Post-process wet etch:** Non-selective isotropic/anisotropic GaAs etchants—such as $\text{C}_6\text{H}_8\text{O}_7:\text{H}_2\text{O}_2$ (citric acid), $\text{H}_3\text{PO}_4$-, $\text{H}_2\text{SO}_4$-, or $\text{NH}_4\text{OH}$-based solutions [17]—undercut the GaAs beneath each metal/dielectric strip.
- **Individual-strip suspension:** By placing open areas between every adjacent spiral turn, complete release depends only on single-strip linewidth rather than overall coil diameter or turn count, drastically reducing etch duration and eliminating dielectric between turns. Outer turns of large inductors and long microstrips are mechanically anchored using thin dielectric support arms ($5\ \mu\text{m} \times 10\ \mu\text{m}$ arms every $100\ \mu\text{m}$ for microstrips; diagonal corner dielectric arms on the outer three turns for the 12-nH spiral and 7-turn transformer).

### 2. Analytical & Lumped-Element Modeling

#### Freestanding Microstrip (Fig. 2(a))
Per-unit-length $R, L, C, G$ parameters are extracted from propagation constant and characteristic impedance via Telegrapher's equations [18] ($G \approx 0$ on semi-insulating GaAs). Series resistance $R$ accounts for skin effect via Pettenpaul's equation [19]:

$$R = \frac{l}{wt\sigma} \left[ \frac{0.431 x_w}{1 + 0.041 (w/t)^{1.19}} + \frac{1.1147 + 1.2868 x_w}{1.2296 + 1.287 x_w^3} + 0.0035 \left(\frac{w}{t} - 1\right)^{1.8} \right], \quad x_w \ge 2.5 \quad (1\text{a})$$

$$R = \frac{l}{wt\sigma} \left[ 1 + 0.0122 x_w^{(3 + 0.01 x_w^2)} \right], \quad x_w < 2.5 \quad (1\text{b})$$

where $x_w = (2\omega \sigma \mu w t)^{1/2}$ is the normalized frequency (printed in the PDF text as $(2\partial\sigma\mu wt)^{1/2}$), $\sigma$ is metal conductivity, $\mu$ is permeability, $w$ is strip width, and $t$ is strip thickness. Inductance $L$ uses Grover's formula [20] with ground-plane correction [21]:

$$L = \frac{\mu_0 l}{2\pi} \left[ \ln\left(\frac{2h}{w+t}\right) + \frac{w+t}{3l} - \frac{2h}{l} + 1.5 \right] \quad (2)$$

Effective permittivity $\varepsilon_{\text{reff}}$ versus air-gap height $h_{\text{air}}$ is computed via a 2-D Method of Moments (MOM) solver, showing exponential decay—removing just 5% of underlying GaAs ($\sim 5\ \mu\text{m}$) halves the shunt capacitance.

#### Planar Spiral Inductor (Fig. 2(b))
Modeled as a $\pi$-network with series $L_s$, $R_s$, parallel fringing/underpass capacitance $C_s$, and shunt substrate capacitances $C_i, C_o$. Total inductance $L_s$ uses Greenhouse's summation [22] including a mirror-image spiral at distance $2h$ ($200\ \mu\text{m}$) to model the backside ground plane:

$$L_s = \sum_{i=1}^{N} L_i + \sum_{i=1}^{N} \sum_{j=1}^{N} M_{ij} \quad (3)$$

$$M_{ij} = \frac{\mu_0 l}{2\pi} \left\{ \ln\left[\frac{l}{D} + \sqrt{1 + \left(\frac{l}{D}\right)^2}\right] - \sqrt{1 + \left(\frac{D}{l}\right)^2} + \frac{D}{l} \right\} \quad (4)$$

$$\ln(D) = \ln(d) - \left[ \frac{1}{12}\left(\frac{w}{d}\right)^2 + \frac{1}{60}\left(\frac{w}{d}\right)^4 + \frac{1}{168}\left(\frac{w}{d}\right)^6 + \cdots \right] \quad (5)$$

where $l$ is segment length and $d$ is center-to-center pitch. One-port quality factor $Q$ (other port grounded) is given by:

$$Q = \frac{\omega L_s}{R_s} \left[ 1 - \frac{R_s^2 (C_s + C_o)}{L_s} - \omega^2 L_s (C_s + C_o) \right] \quad (6)$$

Parameter extraction from two-port $Y$-parameters uses $L_s = \operatorname{Im}(1/y_{12})/\omega$, $R_s = \operatorname{Re}(1/y_{12})$, $C_i = \operatorname{Im}(y_{11}+y_{12})/\omega$, and $C_o = \operatorname{Im}(y_{22}+y_{12})/\omega$.

#### Planar Spiral Transformer (Fig. 2(c))
Two identical interwound 7-turn spirals modeled via Frlan et al.'s symmetric circuit [14] with primary/secondary resistances ($R_p = R_s = R_1 = R_2$), self-inductances ($L_p = L_s = L_1 = L_2$), mutual inductance $M$ (split as $M/2$ across halves), interwinding capacitance $C_m$, and shunt ground capacitances $C_p, C_s$. Self and mutual inductances include ground-plane mirror-image terms; non-adjacent inter-turn capacitances are neglected without accuracy loss.

### 3. Electro-Thermal & Mechanical FEM Evaluation
ANSYS 5.3 3-D finite-element method (FEM) solid modeling evaluates:
- **Thermal:** Worst-case maximum PML interconnect current applied to straight bridges (100–500 µm) and 2–6 turn spirals (both membrane-supported and individually suspended strips).
- **Mechanical:** $100\ g$ ($980\ \text{m/s}^2$) static acceleration applied to bridges and 2–6 turn spirals to locate peak stress in the dielectric support arms relative to $\text{SiO}_2$ fracture strength (50–55 MPa).

## Experimental setup

- **Foundry & fabrication:** Commercial 0.2-µm GaAs HEMT D02AH process (Philips Microwave Limeil, France) accessed via the CMP multi-project wafer service [23]; 100-µm GaAs substrate with backside ground plane.
- **Test structures:**
  - Suspended microstrip lines: $5\ \mu\text{m}$ width, $0.5\text{ mm}$ and $2\text{ mm}$ lengths, dielectric support arms ($5\ \mu\text{m} \times 10\ \mu\text{m}$) spaced every $100\ \mu\text{m}$, etched to depths of 8, 22, 36, 42, and 45 µm.
  - Planar spiral inductors (isolated strips): 5-turn ($4.8\text{–}4.9\ \text{nH}$) and 7-turn ($12\ \text{nH}$) spirals with $5\ \mu\text{m}$ strip width and $5\ \mu\text{m}$ spacing; outer three turns of the 12-nH inductor supported by corner dielectric arms; etched to 10 and 40 µm (4.8/4.9-nH) and 4, 8, 22, 42, and 45 µm (12-nH).
  - Planar spiral transformer: Two interleaved 7-turn spirals ($6\ \mu\text{m}$ width, $6\ \mu\text{m}$ spacing), measured standard and at 42-µm air-gap depth.
- **RF measurement & calibration:** Two-port $S$-parameters swept from 0.5 to 15 GHz on an HP8510B vector network analyzer with a Cascade Microtech probe station. SOLT calibration performed using standard open, short, thru, and $50\ \Omega$ on-wafer standards; probe-pad parasitics de-embedded via open-circuit test patterns using $Y$-parameter subtraction [24].
- **Simulation tools:** 2-D Method of Moments (MOM) solver for $\varepsilon_{\text{reff}}$ and multiconductor capacitance; ANSYS 5.3 for 3-D thermal and mechanical ($100\ g$) FEM simulations.

## Results summary

- **Suspended microstrip lines:** Measured $L$ ($\approx 970\text{–}990\ \text{nH/m}$) and $C$ remain nearly constant across 0.5–15 GHz. As etch depth increases from 0 (standard) to 45 µm, $C$ drops exponentially from $\sim 65\ \text{pF/m}$ to $\sim 10\ \text{pF/m}$ (matching 2-D MOM $\varepsilon_{\text{reff}}$ decay from $\sim 8$ to $\sim 1.55$), while $L$ is largely unaffected because magnetic flux lies outside the conductor.
- **Planar spiral inductors (Table I & Fig. 8):**
  - **4.8/4.9-nH (5-turn):** At 40-µm air gap, $C_O$ drops from 50 to 12 fF ($-76\%$) and $C_i$ from 42 to 10 fF ($-76\%$), while $C_s$ stays at 6 fF (dominated by the center-tap underpass overlap). Modeled $f_{\text{res}}$ shifts from 10.5 to 17.1 GHz ($+63\%$), $f_{Q\max}$ shifts from 6.1 to 9.9 GHz, and modeled $Q_{\max}$ increases from 11.5 to 18.9 ($+64\%$; raw measured trace in Fig. 8(a) peaks near 23 around 10 GHz).
  - **12-nH (7-turn):** At 42-µm air gap, $C_O$ drops from 65 to 6 fF ($-91\%$), $C_i$ from 50 to 3 fF ($-94\%$), and $C_s$ from 10 to 6 fF ($-40\%$). Modeled $f_{\text{res}}$ shifts from 5.3 to 13.4 GHz ($+153\%$, a $\sim 250\%$ relative value), $f_{Q\max}$ shifts from 3.1 to 7.7 GHz, and modeled $Q_{\max}$ rises from 5.1 to 13.3 ($+161\%$), while raw measured $Q$ in Fig. 8(b) reaches ~20–21 near 7 GHz at 45-µm depth (the headline figure cited in the Abstract).
  - Image-spiral mutual inductance due to the 100-µm-distant backside ground plane is non-negligible: $-0.3\ \text{nH}$ for the 4.9-nH inductor and $-3.7\ \text{nH}$ for the 12-nH inductor.
- **Planar spiral transformer (Fig. 10):** Extracted parameters are $L_p = L_s = 8.6\ \text{nH}$, $M = 6.8\ \text{nH}$ ($k \approx 0.79$), and $R_p = R_s = 30\ \Omega$ (image-plane lowers self-inductance by 0.85 nH and mutual inductance by 0.8 nH). At 42-µm air gap, $C_p = C_s$ drops from 40 to 15 fF ($-62.5\%$) and interwinding capacitance $C_m$ drops from 200 to 80 fF ($-60\%$), eliminating the $\sim 12.7\text{ GHz}$ self-resonance notch visible in the standard transformer and closely matching lumped-model $S$-parameters across 0.5–15 GHz.
- **Thermal and mechanical FEM:** Under worst-case PML metal current, suspended 2–6 turn spirals heat up significantly ($\Delta T_{\max} \approx 215\ \text{K}$ at 6 turns for isolated strips vs $\approx 190\ \text{K}$ for membrane-supported; $\approx 32.1\ \text{K}$ rise on the Fig. 11 example from 300 K to 332.1 K), which with metal TCR $\approx 5 \times 10^{-3}\ \text{K}^{-1}$ causes a 50% $R_s$ increase per 100 K rise. Mechanically, peak stress at $100\ g$ occurs in the outermost dielectric arms (~50 kPa at 6 turns in Fig. 12(b)), well below $\text{SiO}_2$'s 50–55 MPa fracture limit.

## Contributions

- Proposed and fabricated a novel micromachined planar spiral inductor topology with **individually suspended spiral strips**, implemented via maskless post-process front-side bulk wet etching in a standard industrial 0.2-µm GaAs HEMT MMIC process (PML D02AH).
- Demonstrated that individual-strip release requires etch times governed only by single-trace width rather than overall spiral size, avoiding pad/passivation damage while simultaneously removing inter-wire dielectric to suppress fringing capacitance.
- Validated lumped-element models (incorporating Pettenpaul skin-effect resistance, Grover/Greenhouse self and mutual inductances with backside ground-plane image terms, and 2-D MOM capacitance) against 0.5–15 GHz de-embedded $S$-parameter measurements for suspended microstrips, 4.8/4.9-nH and 12-nH spiral inductors, and an interleaved 1:1 planar spiral transformer.
- Evaluated thermal self-heating and $100\ g$ mechanical robustness of both membrane-supported and isolated-strip suspended inductors using 3-D ANSYS FEM simulations.

## Innovations

- **Individual-strip suspension via stacked open-area layout:** Whereas prior front-side micromachined inductors suspended the whole spiral on a continuous dielectric membrane [9], placing $\ge 4\ \mu\text{m}$ stacked dielectric/passivation open areas between every turn isolates each trace on air, cutting etch time and eliminating inter-turn dielectric permittivity ($\varepsilon_r = 5\text{–}7 \to 1$).
- **Application to interleaved planar spiral transformers:** Extending isolated-strip suspension to two interwound 7-turn spirals directly targets the dominant interwinding fringing capacitance $C_m$ ($200 \to 80\ \text{fF}$), pushing transformer self-resonance above the 15-GHz measurement band.
- Analysis: **Highlighting the thermal vs. RF performance coupling in air-suspended coils:** Quantifying that removing GaAs beneath every strip improves $Q$ electrically via $C_i, C_o, C_s$ reduction while simultaneously degrading thermal sinking ($\Delta T_{\max}$ up to $\sim 215\ \text{K}$ at max dc current), creating a current-dependent $R_s(T)$ penalty via TCR that designers must budget for power-handling coils.

## Limitations and future work

- **Thermal dissipation bottleneck:** Suspended strips lack substrate heat sinking ("hot regions"); under high dc/RF currents, self-heating raises metal temperature and series resistance ($\sim +50\%$ per 100 K rise at $\text{TCR} \approx 5 \times 10^{-3}\ \text{K}^{-1}$), degrading $Q$.
- **Unmodeled internal residual film stress:** The authors explicitly state that intrinsic residual stress between IC dielectric/metal layers cannot be captured by the $100\ g$ static acceleration FEM simulation and that a more detailed mechanical study is left outside the paper's scope.
- **Underpass capacitance floor:** $C_s$ on the 5-turn inductor remained at 6 fF before and after etching because it is dominated by the metal-to-underpass overlap capacitance, which bulk substrate etching does not remove.
- **Corner dielectric arm recommendation:** For larger multi-turn suspended spirals, adding diagonal dielectric support arms at four corners on the outer turns is recommended to prevent mechanical fracture.

## Research opportunity

<!-- Agent synthesis: gaps from prior art, gaps from this paper, concrete follow-on ideas for our lab -->

- **Gap from prior art:** Earlier membrane-supported micromachined inductors ([9] in CMOS, [7]–[8] in GaAs/Si) required long cavity etches that risked pad/passivation corrosion and retained inter-turn dielectric between spiral traces, while transformer designs ([14]–[15]) remained bottlenecked by interwinding capacitance $C_m$.
- **Gap from this paper:** The paper relies on wet isotropic GaAs etching with corner dielectric bridges on a 100-µm GaAs HEMT stackup, leaves intrinsic thin-film residual stress uncharacterized, does not measure $Q$ or $R_s$ under elevated dc bias (self-heating), and leaves $C_s$ underpass overlap unmitigated; furthermore, Fig. 8's 40/45-µm $Q$ traces exhibit substantial measurement noise above 7 GHz and show a noticeable gap between raw measured peak $Q$ (~20–23) and averaged lumped-model Table I $Q_{\max}$ (13.3–18.9).
- **Concrete opportunities:**
  - Analysis: **Joint electro-thermal co-design of support-arm placement:** Section V-A and Fig. 12(b) show that isolated-strip spirals run ~25 K hotter than membrane spirals at 6 turns, while Section IV-B/V-B add dielectric support arms only for mechanical strength. Optimizing thermally conductive (e.g., dummy metal or thicker dielectric) anchor bridges at peak-temperature inner turns could suppress $\Delta T_{\max}$ and TCR-induced $R_s$ rise without restoring substantial $C_i/C_o$ capacitance.
  - Analysis: **Air-bridge underpass + isolated-strip co-optimization:** Table I shows $C_s = 6\ \text{fF}$ is invariant to etching on the 4.8-nH inductor because the center-tap underpass still uses solid interlayer dielectric. Combining an air-bridge crossover with isolated-strip bulk etching would eliminate the remaining $C_s$ floor for millimeter-wave (>20 GHz) coils.
  - Analysis: **Validation of transformer power-handling and common-mode rejection:** Section IV-C models only the symmetric $S$-parameters of a 1:1 transformer up to 15 GHz ($M = 6.8\ \text{nH}$, $k \approx 0.79$). Extending characterization to balun differential/common-mode balance, large-signal thermal $R_s$ drift, and multi-ratio windings in modern SiGe/CMOS BEOL air-gap processes would directly translate this GaAs concept to contemporary RFICs.
  - Analysis: **Automated open-area / anchor layout synthesis:** Because minimum open-area spacing (4 µm) and etch depth (only 5–20 µm needed for >50% capacitance reduction per Fig. 3 and Fig. 5(b)) dictate both $C_{\text{sub}}$ and mechanical stiffness, incorporating a coupled 2-D MOM + ANSYS stress/thermal surrogate into an automated spiral/transformer layout generator could choose minimal etch depth and minimal anchor count per target $f_{\text{res}}$ and $I_{\max}$.

## Pros and cons

<!-- Agent assessment — not author claims. Distinct from Contributions and Limitations. -->

### Pros

- **Foundry-compatible maskless release:** Achieves dramatic passive performance gains ($f_{\text{res}}$ from 5.3 to 13.4 GHz, $C_O$ down 91%, $C_m$ down 60%) using a standard industrial GaAs HEMT MPW process (PML D02AH) without extra lithography masks or process modifications.
- **Process-aware topological insight:** Suspending strips individually rather than on a single large membrane decouples etch time from coil area and removes inter-wire dielectric, directly solving both etch-damage risk and inter-turn fringing capacitance.
- **Comprehensive scope across passives and physics:** Covers microstrip building blocks, two spiral inductor geometries (5-turn and 7-turn), and an interleaved 1:1 transformer, backed by de-embedded 0.5–15 GHz measurements, analytical/MOM modeling (including ground-plane image terms), and 3-D thermal/mechanical FEM.

### Cons

- **Analysis: Discrepancy between Abstract headline $Q$ and Table I modeled $Q_{\max}$:** The Abstract quotes $Q_{\max}$ increasing from 5 to "about 20 (at 7 GHz)" for the 12-nH inductor, matching the noisy raw trace at 45-µm depth in Fig. 8(b), whereas Table I reports $Q_{\max} = 13.3$ (at 7.7 GHz) for 42-µm depth computed from averaged lumped-element values—and the 40-µm/45-µm measured $Q$ curves in Fig. 8 exhibit high-frequency measurement ripple/noise above 6–8 GHz where $|S_{11}| \to 1$ makes one-port $Q$ extraction sensitive to VNA noise.
- **Analysis: Incomplete mechanical and thermal experimental verification:** Thermal rise and $100\ g$ stress are evaluated purely via simulation (no measured $R_s$ vs. dc current / self-heating data and no shock/vibration or warpage measurements despite acknowledging that intrinsic thin-film residual stress is unmodeled). Additionally, Fig. 12(a)'s right-hand stress axis is labeled `Stress_max(GPa)` (values up to 120), which appears to be a unit-labeling error when compared with Fig. 12(b) (`Stress_max(Pa)` up to 70,000 Pa) and $\text{SiO}_2$'s 50–55 MPa fracture limit.
- **Analysis: GaAs-specific etch chemistry and high series resistance:** While conceptually transferable, the demonstrated non-selective wet etch relies on GaAs chemistry and a 100-µm backside-ground substrate; furthermore, $R_s$ remains high ($10.5\ \Omega$ for 4.8 nH; $28\text{–}30\ \Omega$ for 12 nH; $30\ \Omega$ per winding for the transformer), capping absolute $Q$ below what thicker Cu BEOL processes achieve.

## Benchmarks and tables

### Table I: CHARACTERISTICS OF STANDARD AND MICROMACHINED PLANAR INDUCTOR WITH ISOLATED STRIPS

Source page 5.  
Data: [PNG](./tables/table_i.png) (image-only table in PDF; transcribed from `table_i.png`; `R_S` unit parentheses are blank in the source PDF representing $\Omega$).

| Air gap height (etching depth) | $R_S$ ($\Omega$) | $L_S$ (nH) | $C_O$ (fF) | $C_i$ (fF) | $C_S$ (fF) | $f_{\text{res}}$ (GHz) | $f_{Q\max}$ (GHz) | $Q_{\max}$ |
|---|---|---|---|---|---|---|---|---|
| standard (5-turn) | 10.5 | 4.8 | 50 | 42 | 6 | 10.5 | 6.1 | 11.5 |
| 10 µm | 10.5 | 4.8 | 30 | 25 | 5 | 13.3 | 7.7 | 14.6 |
| 40 µm | 10.5 | 4.8 | 12 | 10 | 6 | 17.1 | 9.9 | 18.9 |
| standard (7-turn) | 30 | 12 | 65 | 50 | 10 | 5.3 | 3.1 | 5.1 |
| 8 µm | 28 | 12 | 50 | 45 | 6 | 6.2 | 3.6 | 6.3 |
| 22 µm | 29 | 12 | 31 | 29 | 6 | 7.6 | 4.4 | 7.5 |
| 42 µm | 29 | 12 | 6 | 3 | 6 | 13.4 | 7.7 | 13.3 |

*Note: Extracted lumped-element values for the 1:1 planar spiral transformer ($6\ \mu\text{m}$ width/spacing, 7 turns, Sec. IV-C, p. 7) are $L_p = L_s = 8.6\ \text{nH}$, $M = 6.8\ \text{nH}$, $R_p = R_s = 30\ \Omega$, with $C_p = C_s = 40\ \text{fF}$ and $C_m = 200\ \text{fF}$ (standard) reduced to $C_p = C_s = 15\ \text{fF}$ and $C_m = 80\ \text{fF}$ at 42-µm air-gap depth.*

## Figures

### Figure 1: Front-side bulk micromachined structures. (a) Suspended microstrip line. (b) Membrane-supported inductor. (c) Planar spiral inductor with strips suspended individually.

![Figure 1](./figures/figure_01.png)

*Page 2. Interpretation: Compares layout open-area placement and post-etch cross sections for a suspended microstrip, a conventional membrane-supported spiral inductor, and the proposed individually suspended-strip spiral inductor.*

### Figure 2: Lumped-element equivalent models. (a) Microstrip line. (b) Planar inductor. (c) Transformer.

![Figure 2](./figures/figure_02.png)

*Page 3. Interpretation: Defines the distributed RLGC section for the microstrip, the $\pi$-equivalent circuit ($L_s, R_s, C_s, C_i, C_o$) for the planar spiral inductor, and the symmetric mutually coupled Frlan-type lumped model ($L_p, R_p, L_s, R_s, M, C_m, C_p, C_s$) for the 1:1 spiral transformer.*

### Figure 3: Effective permittivity versus air-gap height of a suspended microstrip line.

![Figure 3](./figures/figure_03.png)

*Page 3. Interpretation: 2-D MOM simulation showing exponential reduction of $\varepsilon_{\text{reff}}$ from ~8 to ~1.55 as air-gap height increases from 0 to 50 µm beneath the 100-µm GaAs microstrip stack ($\text{Si}_3\text{N}_4$ $0.15\ \mu\text{m}$, $\text{SiO}_2$ $0.85\ \mu\text{m}$).*

### Figure 4: Microphotograph of 0.5-mm-long suspended microstrip line.

![Figure 4](./figures/figure_04.png)

*Page 4. Interpretation: SEM micrograph (321×, 100-µm scale bar) of a fabricated 0.5-mm-long freestanding microstrip line held by periodic $5\ \mu\text{m} \times 10\ \mu\text{m}$ dielectric support arms every $100\ \mu\text{m}$.*

### Figure 5: Inductance and capacitance, per unit length, of 5 μm-wide and 2 mm-long microstrip versus (a) frequency and (b) air-gap height–etching depth.

![Figure 5](./figures/figure_05.png)

*Page 4. Interpretation: Measured per-unit-length $L$ ($\approx 970\text{–}990\ \text{nH/m}$) and $C$ across 0.5–15 GHz and 0–45 µm etch depth, demonstrating frequency-independent behavior and exponential capacitance drop from ~65 pF/m to ~10 pF/m.*

### Figure 6: Microphotograph of 12-nH planar spiral inductor with isolated strips.

![Figure 6](./figures/figure_06.png)

*Page 4. Interpretation: SEM micrograph (247×, 100-µm scale bar) of the 7-turn, 12-nH individually suspended spiral inductor showing diagonal corner dielectric support arms anchoring the three outermost turns.*

### Figure 7: S-parameter measurements versus inductor lumped model.

![Figure 7](./figures/figure_07.png)

*Page 5. Interpretation: Magnitude and phase of $S_{11}$ and $S_{21}$ from 0.05 to 15 GHz showing tight agreement between de-embedded measurements of a freestanding inductor and its lumped-element $\pi$-model.*

### Figure 8: Q factor versus air-gap height of (a) 4.9- and (b) 12-nH inductors.

![Figure 8](./figures/figure_08.png)

*Page 6. Interpretation: Measured quality factor $Q$ versus frequency across etch depths for (a) 4.9-nH (standard, 10 µm, 40 µm) and (b) 12-nH (standard, 4 µm, 22 µm, 45 µm) spirals, illustrating progressive doubling/tripling of peak $Q$ and $f_{\text{res}}$ with air-gap height.*

### Figure 9: Microphotograph of micromachined planar spiral transformer.

![Figure 9](./figures/figure_09.png)

*Page 6. Interpretation: SEM micrograph (206×, 100-µm scale bar) of the suspended 1:1 transformer formed by two interleaved 7-turn ($6\ \mu\text{m}$ width/spacing) spirals with corner dielectric anchors.*

### Figure 10: S-parameter measurements versus lumped-element model of: (a) standard and (b) 42-μm-depth suspended planar spiral transformer.

![Figure 10](./figures/figure_10.png)

*Page 6. Interpretation: Compares measured and modeled $S_{11}, S_{21}$ (magnitude and phase) over 0.5–15 GHz for the standard vs. 42-µm-etched transformer, showing elimination of the ~12.7-GHz resonance dip after micromachining.*

### Figure 11: FEM solid model: temperature distribution on micromachined planar inductors with isolated strips.

![Figure 11](./figures/figure_11.png)

*Page 7. Interpretation: ANSYS 5.3 steady-state thermal nodal solution ($T_{\min}=300\ \text{K}$ at pads, $T_{\max}=332.114\ \text{K}$ on inner turns) illustrating heat accumulation along thermally isolated suspended turns.*

### Figure 12: Maximum temperature difference and mechanical stress of micromachined structures. (a) Microstrip line. (b) Planar spiral inductors over membrane and with isolated lines.

![Figure 12](./figures/figure_12.png)

*Page 8. Interpretation: ANSYS FEM parametric sweeps of maximum temperature rise and $100\ g$ mechanical stress versus (a) microstrip bridge length (100–500 µm) and (b) spiral turn count (2–6 turns) comparing membrane (#1) and isolated-strip (#2) inductors.*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported (2-D MOM and ANSYS 5.3 FEM scripts/models not released) |
| Data | Not reported (raw $S$-parameter Touchstone files not released) |
| Supplement | Not reported (foundry design manual [16] is proprietary PML documentation) |

## References

1. L. M. Burns, "Integrated circuit technology options for RFIC's—present status and future directions," *IEEE J. Solid-State Circuits*, vol. 33, pp. 387–399, Mar. 1998 DOI: not found `[error]`
2. J. N. Burghartz, M. Soyuer, and K. A. Jenkins, "Microwave inductors and capacitors in standard multilevel interconnect silicon technology," *IEEE Trans. Microwave Theory Tech.*, vol. 44, pp. 100–104, Jan. 1996 DOI: not found `[error]`
3. A. C. Reyes, S. M. El-Ghazaly, S. J. Dorn, M. Dydyk, D. K. Schroder, and H. Patterson, "Coplanar waveguides and microwave inductors on silicon substrates," *IEEE Trans. Microwave Theory Tech.*, vol. 43, pp. 2016–2022, Sept. 1995 DOI: not found `[error]`
4. K. B. Ashby, I. A. Koullias, W. C. Finley, J. J. Bastek, and S. Moinian, "High Q inductors for wireless applications in a complementary silicon bipolar process," *IEEE J. Solid-State Circuits*, vol. 31, pp. 4–9, Jan. 1996 DOI: not found `[error]`
5. M. Park, S. Lee, H. K. Yu, J. G. Koo, and K. S. Nam, "High Q CMOS-compatible microwave inductors using double-metal interconnection silicon technology," *IEEE Microwave Guided Wave Lett.*, vol. 7, pp. 45–47, Feb. 1997 DOI: not found `[error]`
6. J. N. Burghartz, D. C. Edelstein, K. A. Jenkins, and Y. H. Kwark, "Spiral inductor and transmission lines in silicon technology using copper-damascene interconnects and low-loss substrates," *IEEE Trans. Microwave Theory Tech.*, vol. 45, pp. 1961–1968, Oct. 1997 DOI: [10.1109/22.641804](https://doi.org/10.1109/22.641804) `[resolved]`
7. C.-Y. Chi and G. M. Rebeiz, "Planar microwave and millimeter-wave lumped elements and coupled-line filters using micro-machining techniques," *IEEE Trans. Microwave Theory Tech.*, vol. 43, pp. 730–738, Apr. 1995 DOI: not found `[error]`
8. T. M. Weller, K. J. Herrick, and L. P. B. Katehi, "Quasi-static design technique for mm-wave micromachined filters with lumped elements and series stubs," *IEEE Trans. Microwave Theory Tech.*, vol. 45, pp. 931–938, June 1997 DOI: not found `[error]`
9. J. Y.-C. Chang, A. A. Abidi, and M. Gaitan, "Large suspended inductors on silicon and their use in a 2-μm CMOS RF amplifier," *IEEE Electron Device Lett.*, vol. 14, pp. 246–248, May 1993 DOI: not found `[error]`
10. V. Milanovic, M. Gaitan, E. D. Bowen, and M. E. Zaghloul, "Micromachined microwave transmission lines in CMOS technology," *IEEE Trans. Microwave Theory Tech.*, vol. 45, pp. 630–635, May 1997 DOI: not found `[error]`
11. J. M. López-Villegas, J. Samitier, J. Bausells, A. Merlos, C. Cané, and R. Knöchel, "Study of integrated RF passive components performed using CMOS and Si micromachining technologies," *J. Micromech. Microeng.*, vol. 7, pp. 162–164, 1997 DOI: not found `[error]`
12. S. M. Sze, *Semiconductor Sensors*. New York: Wiley, 1994 DOI: not found `[error]`
13. R. P. Ribas, N. Bennouri, J. M. Karam, and B. Courtois, "GaAs MEMS design using 0.2 μm HEMT MMIC technology," in *IEEE GaAs IC Tech. Symp. Dig.*, Oct. 1997, pp. 127–130 DOI: [10.1109/gaas.1997.628253](https://doi.org/10.1109/gaas.1997.628253) `[resolved]`
14. E. Frlan, S. Meszaros, M. Cuhaci, and J. S. Wight, "Computer aided design of square spiral transformers and inductors," in *IEEE MTT-S Int. Microwave Symp. Dig.*, Long Beach, CA, June 1989, pp. 661–664 DOI: not found `[error]`
15. G. G. Rabjohn, "Monolithic microwave transformers," M. Eng. thesis, Carleton Univ., Ottawa, Ont., Canada, 1991 DOI: not found `[error]`
16. "D02AH Design Manual," Philips Microwave, Limeil, France, Doc. PML-G-SC-0008-E / V2.0, Jan. 1997 DOI: not found `[error]`
17. R. P. Ribas, J. L. Leclercq, J. M. Karam, B. Courtois, and P. Viktorovitch, "Bulk micromachining characterization of 0.2 μm HEMT MMIC technology for GaAs MEMS design," *Mater. Sci. Eng.*, no. 1–3, pp. 267–273, Feb. 1998 DOI: not found `[error]`
18. W. R. Eisenstadt and Y. Eo, "S-parameter-based IC interconnect transmission line characterization," *IEEE Trans. Comp., Hybrids, Manufact. Technol.*, vol. 15, no. 4, Aug. 1992 DOI: not found `[error]`
19. E. Pettenpaul, H. Kaputsa, A. Weisgerber, H. Mampe, J. Luginsland, and I. Wolff, "CAD models of lumped elements on GaAs up to 18 GHz," *IEEE Trans. Microwave Theory Tech.*, vol. 36, pp. 294–304, Feb. 1988 DOI: not found `[error]`
20. F. W. Grover, *Inductance Calculations*. New York: Van Nostrand, 1946 DOI: not found `[error]`
21. D. Krafesik and D. Dawson, "A closed-form expression for representing the distributed nature of the spiral inductor," in *IEEE MTT-S Monolithic Circuits Symp. Dig.*, Baltimore, MD, 1986, pp. 87–91 DOI: not found `[error]`
22. H. M. Greenhouse, "Design of planar rectangular microelectronic inductors," *IEEE Trans. Parts, Mater., Packag.*, vol. PMP-10, pp. 101–109, June 1974 DOI: not found `[error]`
23. B. Courtois, "Access to microsystem technology: The MPC services solution," *Microelectron. J.*, vol. 28, no. 4, pp. 407–417, May 1997 DOI: not found `[error]`
24. P. J. Van Wijnen, H. R. Claessen, and E. A. Wolshereimer, "A new straight forward calibration and correction procedure for on-wafer high frequency S-parameter measurements (45 MHz–18 GHz)," in *BCTM Dig.*, 1987, pp. 70–73 DOI: not found `[unresolved]`
25. C. Song, "Commercial vision of siliconed inertial sensors," in *Proc. Int. Solid-State Sens. Actuators—Transducers'97 Conf.*, Chicago, IL, pp. 839–842 DOI: not found `[error]`
## Extraction notes

- Pass 0: scaffold; extract 12 figures and 1 table (`table_i.png`, image-only); `audit_manifest.json` generated; `verify_caption_crops.py` exited 0.
- Pass 1: initial draft (UTF-8) covering all 19 sections, equations (1)–(6), Table I, Figures 1–12, and all 25 references.

### Pass 2 audit log:

- Page 1: Title, authors, affiliations, abstract, index terms, and Section I (Introduction) verified against `page01_render.png`.
- Page 2: Fig. 1 (a)–(c) and Section II (Micromachining Description) verified against `page02_render.png`.
- Page 3: Section II (cont.), Section III-A (Freestanding Microstrip), Eqs. (1a)–(2), Fig. 2, and Fig. 3 verified against `page03_render.png`.
- Page 4: Figs. 4–6, Section III-B (Planar Spiral Inductor), and Eqs. (3)–(5) verified against `page04_render.png`.
- Page 5: Table I, Fig. 7, Eq. (6), Section III-C (Planar Spiral Transformer), and Section IV (Results and Discussion) intro verified against `page05_render.png`.
- Page 6: Figs. 8–10, Section IV (setup, HP8510B/SOLT), and Section IV-A (Freestanding Microstrip) verified against `page06_render.png`.
- Page 7: Fig. 11, Section IV-B (Planar Spiral Inductor), Section IV-C (Planar Spiral Transformer), and Section V intro verified against `page07_render.png`.
- Page 8: Fig. 12 (a)–(b), Section V (cont.), and Section V-A (Heat Distribution) verified against `page08_render.png`.
- Page 9: Section V-B (Mechanical Stress), Section VI (Conclusions), Acknowledgment, and References [1]–[22] verified against `page09_render.png`.
- Page 10: References [23]–[25] and author biographies verified against `page10_render.png`.

### Pass 3 accuracy audit:

- Verified: All 12 figures (Figs. 1–12), Table I (transcribed from `table_i.png`), Eqs. (1a)–(6), numerical metrics across 0.5–15 GHz, and all 25 references against the 10 rendered PDF pages.
- Corrected: Confirmed Fig. 8 uses `a_column_vector` to avoid a stray right-column character present in the wider raster crop; no factual discrepancies found in the prose or Table I transcription.

### Pass 3: Figure selection

- Fig. 1: `f_near_caption_full_drawing` — Clean full-width crop of (a)–(c) layout/cross-section diagrams and caption with minimal horizontal whitespace.
- Fig. 2: `c_column_raster` — Clean right-column crop of (a)–(c) lumped-element equivalent circuits and caption.
- Fig. 3: `c_column_raster` — Clean right-column crop of effective permittivity vs. air-gap height plot, inset cross-section, and caption.
- Fig. 4: `c_column_raster` — Clean left-column crop of 0.5-mm suspended microstrip SEM micrograph and caption.
- Fig. 5: `c_column_raster` — Clean left-column crop of (a)–(b) L and C per-unit-length plots and caption.
- Fig. 6: `c_column_raster` — Clean right-column crop of 12-nH spiral inductor SEM micrograph and caption.
- Fig. 7: `f_near_caption_full_drawing` — Clean full-width crop of S-parameter plot, legend, inset model, and caption without excess right margin.
- Fig. 8: `a_column_vector` — Clean left-column crop of (a)–(b) Q-factor plots and caption; avoids stray right-column character visible in `c_column_raster`.
- Fig. 9: `c_column_raster` — Clean right-column crop of planar spiral transformer SEM micrograph and caption.
- Fig. 10: `c_column_raster` — Clean right-column crop of (a)–(b) transformer S-parameter plots and caption.
- Fig. 11: `d_full_width_raster` — Clean full-width crop of ANSYS 5.3 thermal nodal solution, legend, and caption.
- Fig. 12: `f_near_caption_full_drawing` — Clean full-width crop of (a)–(b) temperature and stress FEM plots and caption.
