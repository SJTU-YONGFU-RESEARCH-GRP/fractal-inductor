# The Current Distribution and AC Resistance of a Microstrip Structure

## Bibliographic information

| Field | Value |
|-------|-------|
| Authors | Reza Faraji-Dana, Y. Leonard Chow |
| Affiliations | Electrical Engineering Department, University of Waterloo, Waterloo, Ontario, Canada N2L 3G1 |
| Venue | IEEE Transactions on Microwave Theory and Techniques |
| Venue type | journal |
| Year | 1990 |
| Volume / issue / pages | Vol. 38, No. 9, pp. 1268–1277 |
| Paper DOI | [10.1109/22.58653](https://doi.org/10.1109/22.58653) |
| arXiv | Not applicable |
| URL | https://ieeexplore.ieee.org/document/58653 |
| Keywords | Microstrip lines, ac resistance, current distribution, skin effect, conductor loss, Green's function, separation of variables |
| Open access | No (IEEE Xplore subscription) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- **Problem:** Classical conductor-loss formulas (e.g., Wheeler's incremental inductance rule) break down when metallization thickness is comparable to or smaller than the skin depth, and prior numerical methods did not reveal the internal cross-sectional current distribution in a microstrip strip over a lossy ground plane.
- **Method:** Formulates a 2-D quasi-TM model with no $z$-variation, coupling a separation-of-variables series expansion inside the rectangular strip with a Sommerfeld/Wait lossy-ground-plane Green's function outside via boundary point-matching.
- **Main results:** As the width-to-height ratio $w/h \to \infty$, current concentrates on the lower face of the strip, doubling the strip ac resistance ($R_s \to 2R_{\text{ac}}$) relative to an isolated strip, while the lossy ground plane contributes up to $R_g \to R_s$, making the total microstrip ac resistance $R_t = R_s + R_g$ up to **four times** that of an isolated strip.
- **Why it matters:** Provides physical insight into proximity-induced current crowding in microstrip lines and supplies a simple curve-fitted closed-form formula for ground-plane ac resistance $R_g$ suitable for MMIC CAD tools across all frequency regimes (dc to skin-effect limit).

## Problem statement

In planar microwave integrated circuits (MMICs), miniaturized microstrip lines use thin, narrow conductors whose cross-sectional dimensions are often comparable to the electromagnetic skin depth $\delta$. Under this condition, high-frequency asymptotic approximations such as Wheeler's incremental inductance rule—which assumes conductor dimensions are at least $\sim 4\delta$—are no longer valid.

Furthermore, existing numerical techniques prior to this work either calculated only the total attenuation or resistance without revealing the 2-D current density distribution $J_z(x,y)$ across the strip cross section, or assumed an ideal perfectly conducting strip and ground plane. Without knowing how current redistributes inside both the finite-conductivity strip and the lossy ground plane as a function of frequency and $w/h$, circuit designers lack physical insight into proximity crowding and accurate CAD models for total conductor loss $R_t = R_s + R_g$.

## Motivation

Conductor loss is the dominant loss mechanism in microstrip-based MMICs (typically causing 1 to 3 dB of insertion loss, exceeding dielectric and radiation losses). As MMIC CAD packages (such as EMsim and spatial-field simulators) improved in accuracy, characterizing conductor loss across the entire frequency spectrum—from dc through the intermediate transition region to the high-frequency skin-effect regime—became essential. Explicitly separating the strip resistance $R_s$ and ground-plane resistance $R_g$ prevents up to 100% underestimation of total microstrip resistance in wide-strip, high-frequency regimes.

## Prior art

- **Wheeler (1942, 1977) [4], [6] and Pucel et al. (1968) [5]:** Applied Wheeler's incremental inductance rule ($Z = R + j\omega L_i$ with equal real and imaginary parts at high frequency) to microstrip lines. Valid only when conductor dimensions exceed $\sim 4\delta$; cannot capture low- or intermediate-frequency transitions. Denlinger (1980) [22] noted that Wheeler's thickness correction is more accurate than Pucel's for $w/h > 5$.
- **Haefner (1937) [7]:** Early experimental measurements of ac resistance on a single isolated rectangular strip.
- **Waldow and Wolff (1985) [8] and Cangellaris (1988) [9]:** Numerical methods that matched Haefner's isolated-strip data and introduced the normalized frequency $P = \sqrt{2\mu\sigma f A}$, but did not provide the 2-D cross-sectional current distribution in a microstrip with a lossy ground plane.
- **Gaal (1962) [10] and Wiesbeck (1972) [11]:** Analyzed surface current distribution only for ideal (perfectly conducting) strips.
- **Faraji-Dana and Chow (1990) [12]:** Authors' companion paper on an isolated rectangular strip conductor, which verified Meixner's edge condition for finite-conductivity edges; the present paper extends that formulation to a strip over an infinite lossy ground plane.
- **Djordjevic et al. (1985) [14] and Wait (1969, 1970) [24], [25]:** Provided justification for absorbing surface-charge effects into a uniform external axial field $E_z^{\text{ext}}$ (ignoring $\partial/\partial z$) and supplied the Sommerfeld-type Green's function for a line current over stratified lossy media.

## Category of work

Primary: `circuit-theory`  
Secondary: `channel-modeling`  
Note: 2-D electromagnetic field-theoretic formulation (separation of variables + lossy-ground Green's function) for microstrip current distribution, skin-effect/proximity-effect ac resistance, and closed-form ground-plane resistance modeling.

## Method / approach

The authors model a microstrip line of strip width $w$, strip thickness $t$, and height $h$ above an infinite lossy ground plane (conductivity $\sigma$, permeability $\mu$) as a 2-D problem with uniform external axial excitation $E_z^{\text{ext}}$, purely axial current $J_z(x,y) = \sigma E_z^i(x,y)$, no $z$-variation ($\partial/\partial z = 0$), and free space replacing the dielectric substrate (justified by Wheeler's magnetic-energy argument).

1. **Interior region (Separation of Variables):** Inside the strip ($-w/2 \le x \le w/2$, $0 \le y \le t$), the internal axial electric field satisfies the Helmholtz diffusion equation:
   $$\nabla^2 E_z^i(x, y) = j\omega\mu\sigma E_z^i(x, y)$$
   with unknown boundary values $E_1^b(x)$ at $y=0$, $E_2^b(y)$ at $x = \pm w/2$, and $E_3^b(x)$ at $y=t$. Using superposition of three subproblems and expanding boundary values in $N_s = N_1 + N_2 + N_3$ pulse basis functions with point matching at $N$ interior subdivision midpoints $(x_m, y_m)$, the interior field is expressed in matrix form:
   $$(E_z^i) = [L](E_z^b)$$
   where $[L]$ is an $N \times N_s$ matrix whose entries are rapidly converging trigonometric/hyperbolic series (typically $\sim 30$ terms for $10^{-9}$ tolerance).

2. **Exterior region (Green's Function + Method of Moments):** On the strip boundary, continuity gives:
   $$E_z^b(x,y) = E_z^{\text{ext}} + \int_{-w/2}^{w/2} \int_0^t \sigma E_z^i(x', y') g(x, y; x', y')\, dy'\, dx'$$
   where $g(x, y; x', y')$ is Wait's Sommerfeld integral Green's function for a line current over a lossy half-space. Discretizing over the $N$ interior cells $\Delta S_m$ yields:
   $$(E_z^b) = (E_z^{\text{ext}}) + [G](E_z^i), \quad G(x_i, y_i; x_m, y_m) = \sigma \Delta S_m g(x_i, y_i; x_m, y_m).$$

3. **Coupled linear system and strip ac resistance $R_s$:** Substituting the interior matrix into the exterior matrix gives an $N_s \times N_s$ linear system for the boundary field:
   $$\left([I] - [G][L]\right)(E_z^b) = (E_z^{\text{ext}}).$$
   Once $(E_z^i)$ is recovered, the strip ac resistance per unit length is computed from dissipated power and total current:
   $$R_s = \frac{\int_0^t \int_{-w/2}^{w/2} |E_z^i(x,y)|^2\, dx\, dy}{\sigma \left|\int_0^t \int_{-w/2}^{w/2} E_z^i(x,y)\, dx\, dy\right|^2}.$$

4. **Ground-plane current $J_g(x)$ and resistance $R_g$:** The surface current density on the ground plane is $J_g(x) = -H_x(x, -h)$, computed using the magnetic Green's function $g_H$ (approximated by the image method, which differs by only 4%–6% from the full Sommerfeld integral). Ground-plane resistance is:
   $$R_g = \frac{R_m \int_0^\infty |H_x|^2\, dx}{2 \left|\int_0^\infty H_x\, dx\right|^2}, \quad R_m = \frac{1}{\sigma \delta}.$$
   A curve-fitted closed-form approximation for $R_g/R_{\text{dc}}$ is derived:
   $$\frac{R_g/R_{\text{dc}}}{t/\delta} = 0.55\left(1 - e^{-w'/(1.2\pi)}\right), \quad w' = \frac{w}{h},$$
   or equivalently in terms of normalized frequency $P = \sqrt{2\mu\sigma f A} = \sqrt{\frac{2}{\pi}}\frac{t}{\delta}\sqrt{\frac{w}{t}}$:
   $$\frac{R_g}{R_{\text{dc}}} = 0.55 \sqrt{\frac{\pi}{2}}\sqrt{\frac{t}{w}}\left(1 - e^{-w'/(1.2\pi)}\right) P.$$
   Total microstrip ac resistance is $R_t = R_s + R_g$, and conductor attenuation is $\alpha_c = R_t / (2 Z_0)$.

## Experimental setup

- **Simulation type:** Numerical electromagnetic solver (2-D separation of variables + boundary/interior point matching) implemented by the authors; no fabricated hardware measurements are reported in this paper (isolated-strip results are validated against Waldow & Wolff [8] and Cangellaris [9], and total resistance against Pucel et al. [5] and Wheeler [6]).
- **Material & geometry:** Gold conductor and gold ground plane ($\sigma = 4.1 \times 10^7\text{ S/m}$).
- **Parameterized sweeps:**
  - Strip aspect ratio: $w/t \in \{1, 2, 5, 6\}$ (primary microstrip sweeps use $w/t = 5$).
  - Width-to-height ratio: $w/h \in \{0.1, 0.2, 5, 10, \infty\}$ (where $w/h \to \infty$ is approximated numerically by placing a wide strip as close as numerically possible to the ground plane).
  - Normalized frequency: $P = \sqrt{2\mu\sigma f A}$ swept from $0$ to $12$.
  - Ground-plane parametric combinations for $R_g$ fit: $(t=4\ \mu\text{m}, f=10\text{ GHz})$, $(t=4\ \mu\text{m}, f=5.9\text{ GHz})$, $(t=2\ \mu\text{m}, f=12\text{ GHz})$, and $(t=4\ \mu\text{m}, f=1.1\text{ GHz})$.
- **Discretization rule of thumb (Appendix I):** Segment length $< \delta$ for $<3\%$ error in ac resistance; minimum $N \ge 10$ interior segments at low frequency. Example: $2\ \mu\text{m} \times 10\ \mu\text{m}$ gold strip at $10\text{ GHz}$ ($\delta = 0.786\ \mu\text{m}$) uses $0.5\ \mu\text{m}$ segments ($N_s = 48$, $N = 80$).

## Results summary

- **Strip field & current crowding:** For $w/h = 0.1$ ($w/t = 5$), the lower-side center $|E_z|$ is only $3\%$–$7\%$ higher than the upper side (depending on $P$; $\sim 5\%$ at $P=3$). For $w/h = 5$ and $10$ at $P=3$, lower-side $|E_z|$ concentration increases to approximately $40\%$ and $50\%$ higher than the upper side, respectively.
- **Edge behavior:** Transverse magnetic fields satisfy Meixner's edge condition ($r^{-1/3}$ bound as $r \to 0$), while the axial current density $J_z$ flattens out (remains finite, non-singular) at lossy edges.
- **Strip ac resistance $R_s$:** For $w/h \to 0$, $\lim_{w/h \to 0} R_s = R_{\text{ac}}$ (matches Waldow & Wolff [8] and Cangellaris [9] across $w/t = 1, 2, 5, 6$). For $w/h \to \infty$ at high frequency, current flows almost exclusively on the lower face of the strip, yielding $\lim_{w/h \to \infty} R_s = 2 R_{\text{ac}}$.
- **Ground-plane current & resistance $R_g$:** For $w/h = 10$, $|J_g(x)|/(I_t/w)$ approaches a unit-height, unit-width pulse directly beneath the strip; for $w/h = 0.2$, it spreads widely and $R_g$ is negligible. Across tested geometries, $R_g/R_s$ spans $0$ to $0.84$ and asymptotically approaches $1$ ($\lim_{w/h\to\infty} R_g = R_s$).
- **Closed-form $R_g$ accuracy:** Eq. (15a)/(15b) matches full numerical calculations across $t \in \{2, 4\}\ \mu\text{m}$ and $f \in [1.1, 12]\text{ GHz}$ (and $J_g(x)$ normalization remains invariant over $1$–$20\text{ GHz}$ for $t=4\ \mu\text{m}$ and $10$–$50\text{ GHz}$ for $t=2\ \mu\text{m}$).
- **Total resistance $R_t$:** At high $P$ ($P > 8$–$10$), $R_t/R_{\text{dc}}$ approaches Wheeler's asymptotic line [6] closely, whereas Pucel's formula [5] overestimates $R_t$ for $w/h > 5$. In the extreme wide-strip, high-frequency limit, $R_t = R_s + R_g \to 4 R_{\text{ac}}$.

## Contributions

- Formulated a 2-D hybrid analytical-numerical method combining separation of variables (interior) and Wait's lossy-ground Green's function (exterior) to compute the full cross-sectional current distribution $J_z(x,y)$ and ac resistance of a microstrip strip of arbitrary thickness.
- Demonstrated via the principle of similitude that normalized strip field distribution and $R_s/R_{\text{dc}}$ are governed solely by three dimensionless parameters: $w/t$, $w/h$, and $P = \sqrt{2\mu\sigma f A}$.
- Quantified proximity-effect current crowding toward the lower strip face, proving that $R_s \to 2R_{\text{ac}}$ as $w/h \to \infty$.
- Derived the ground-plane surface current density $J_g(x)$ and ac resistance $R_g$, showing $R_g \to R_s$ and $R_t \to 4R_{\text{ac}}$ in the wide-strip high-frequency limit, and provided a curve-fitted closed-form formula (eq. (15a)/(15b)) for CAD use.

## Innovations

- **Decoupled interior-exterior matrix formulation ($[I] - [G][L]$):** Instead of meshing the infinite exterior space (like FEM) or using purely surface impedance approximations, the method confines discretization to the strip perimeter ($N_s$) and cross section ($N$) using exact orthogonal eigenfunctions inside and Sommerfeld/Wait Green's functions outside.
- **Analysis:** Using the image-method approximation for $g_H$ in eq. (A16) reduces computation of $J_g(x)$ dramatically while sacrificing only $4\%$–$6\%$ accuracy compared to the full Sommerfeld integral, enabling rapid parametric sweeps.
- **Analysis:** Identifying that $(R_g/R_{\text{dc}})/(t/\delta)$ collapses onto a single curve in $w/h$ independent of $t$ and $f$ led to the compact exponential fit $0.55(1 - e^{-w'/(1.2\pi)})$, bridging numerical field theory and fast MMIC CAD.

## Limitations and future work

- **No longitudinal ($z$) variation or dielectric substrate:** The 2-D model assumes $\partial/\partial z = 0$ (ignoring $e^{-j\beta z}$ propagation) and replaces the dielectric substrate with free space. The authors note that $z$-variation is under investigation for a separate publication [16].
- **Image-method approximation for $g_H$:** Neglecting the Sommerfeld fringing integral in eq. (A15) underestimates ground-plane ac resistance $R_g$ by $4\%$–$6\%$.
- **Infinite ground plane & single strip:** Does not model finite-width ground planes, coupled/multi-conductor microstrips, or trapezoidal/etched conductor sidewalls.
- **Numerical $w/h \to \infty$ limit:** True $w/h = \infty$ cannot be simulated directly; it is inferred by placing a wide strip as close as numerically possible to the ground plane and extrapolating.
- **Computational cost at high frequency:** Uniform meshing requires segment size $< \delta$, increasing $N_s$ and $N$ when $t \gg \delta$ (nonuniform segmentation is suggested in Appendix I as a mitigation).

## Research opportunity

- **Analysis — Extension to multi-conductor and spiral-inductor traces:** The $[I]-[G][L]$ boundary-interior coupling framework can be generalized to $M$ parallel rectangular conductors over a lossy silicon/CMOS substrate (replacing the single-layer Wait Green's function with a multi-layer substrate Green's function) to model proximity effects and eddy-current substrate losses in on-chip spiral inductors and transformers.
- **Analysis — Nonuniform/adaptive skin-depth meshing & fast Sommerfeld evaluation:** Implementing the nonuniform boundary/interior segmentation suggested in Appendix I, combined with rational-function or Discrete Complex Image Method (DCIM) approximations for eq. (A11), would extend the solver cleanly into the $t \gg \delta$ mm-wave regime without $4\%$–$6\%$ image-method error.
- **Analysis — Closed-form $R_s(w/t, w/h, P)$ CAD fit:** While the authors provided a closed-form fit for $R_g$ (eq. (15)), $R_s$ still requires solving the $N_s \times N_s$ matrix system; fitting a companion analytical expression for $R_s/R_{\text{dc}}$ across $(w/t, w/h, P)$ would complete a fully analytical microstrip loss model for circuit simulators.

## Pros and cons

### Pros

- Provides physical 2-D cross-sectional current distributions $J_z(x,y)$ and ground-plane profiles $J_g(x)$ rather than just scalar resistance numbers, clearly explaining why $R_t$ can reach $4R_{\text{ac}}$.
- Valid across the entire frequency range (dc, intermediate transition, and skin-effect regime), overcoming the $4\delta$ thickness limitation of Wheeler's incremental inductance rule.
- Validated against independent numerical benchmarks (Waldow & Wolff [8], Cangellaris [9]) for isolated strips and against Wheeler [6] / Pucel [5] at high $P$.
- Yields a practical, frequency- and thickness-independent closed-form formula for ground-plane resistance $R_g$ (eq. (15)).

### Cons

- Assumes $\partial/\partial z = 0$ and free-space surroundings (no dielectric substrate), which limits direct applicability to dispersive/inhomogeneous high-$\varepsilon_r$ substrates or finite-length discontinuities without further extension.
- Uses the image-method approximation for $g_H$, introducing a $4\%$–$6\%$ underestimation in $R_g$.
- No experimental measurements are presented for the microstrip (non-isolated) case; validation relies on comparison with other theoretical/numerical methods.
- Uniform discretization becomes computationally expensive when $t \gg \delta$.

## Benchmarks and tables

*No numbered tables appear in the paper (`table_caption_count = 0` in `audit_manifest.json`).* Key quantitative benchmarks reported in the text and figures include:

- **Discretization benchmark (Appendix I):** $2\ \mu\text{m} \times 10\ \mu\text{m}$ gold strip ($\sigma = 4.1 \times 10^7\text{ S/m}$) at $f = 10\text{ GHz}$ ($\delta = 0.786\ \mu\text{m}$), segment length $0.5\ \mu\text{m}$, $N_s = 48$ boundary segments, $N = 80$ interior subdivisions ($<3\%$ error).
- **Series convergence (Appendix I):** Tolerance $10^{-9}$ requires $7$ to $100$ terms in eq. (A6), averaging $\sim 30$ terms.
- **Asymptotic resistance limits:** $\lim_{w/h \to 0} R_s = R_{\text{ac}}$; $\lim_{w/h \to \infty} R_s = 2R_{\text{ac}}$; $\lim_{w/h \to \infty} R_g = R_s$; $\lim_{w/h \to \infty} R_t = 4R_{\text{ac}}$.
- **Lower-vs-upper strip $|E_z|$ concentration ($w/t = 5$, $P=3$):** $\sim 5\%$ ($w/h = 0.1$), $\sim 40\%$ ($w/h = 5$), $\sim 50\%$ ($w/h = 10$).

## Figures

### Figure 1: A typical microstrip line.

![Figure 1](./figures/figure_01.png)

*Page 1. Interpretation: Geometry of the microstrip structure showing the rectangular strip of width $w$ and thickness $t$ centered at $x=0$, located at height $h$ above the infinite ground plane.*

### Figure 2: The strip conductor with its unknown boundary conditions.

![Figure 2](./figures/figure_02.png)

*Page 2. Interpretation: Cross-sectional coordinates of the strip ($-w/2 \le x \le w/2$, $0 \le y \le t$) with unknown boundary axial electric fields $E_1^b(x)$, $E_2^b(y)$, and $E_3^b(x)$ and interior field $E_z^i(x,y)$.*

### Figure 3: Normalized $|E_z/E_z^{\text{ext}}|$ field distribution on the boundary of a strip over an infinite ground plane in gold at different normalized frequencies $P = \sqrt{2\mu\sigma f A}$: $w/t = 5$ and $w/h = 0.1$.

![Figure 3](./figures/figure_03.png)

*Page 3. Interpretation: Boundary field magnitude across lower, side, and upper edges for $P=3, 5, 9$. Because $w/h=0.1$, the distribution is nearly symmetric like an isolated strip, with only 3%–7% higher field at the lower center than the upper center, and sharper edge peaking as $P$ increases.*

### Figure 4: Normalized $|E_z/E_z^{\text{ext}}|$ field distribution on the boundary of a strip over an infinite ground plane in gold with different $w/h$ ratios: $w/t = 5$ and $P = 3$.

![Figure 4](./figures/figure_04.png)

*Page 4. Interpretation: Boundary field magnitude comparing $w/h = 0.1, 5, 10$. As $w/h$ increases, current crowds strongly toward the lower edge facing the ground plane ($\sim 40\%$ and $\sim 50\%$ higher center field at $w/h=5$ and $10$, respectively).*

#### Additional PDF Figure 5 (page 5, omitted from OCR manifest): 3-D plot of the normalized $|E_z/E_z^{\text{ext}}|$ field distribution over the strip cross section for $w/t = 5$ and $P = 9$ when (a) $w/h = 0.1$ and (b) $w/h = 5$.

![Figure 5](./figures/figure_05.png)

*Page 5. Interpretation: 3-D visualization of the interior field distribution confirming symmetric edge crowding for $w/h=0.1$ and strong lower-face concentration for $w/h=5$.*

### Figure 6: Normalized surface current density distribution on the ground plane for different $w/h$ ratios.

![Figure 6](./figures/figure_06.png)

*Page 5. Interpretation: $|J_g(x)| / (I_t/w)$ versus $2x/w$ for $w/h = 0.2, 5, 10$. For $w/h=10$, the ground current forms a near-rectangular pulse directly beneath the strip; for $w/h=0.2$, it spreads widely.*

### Figure 7: Effective cross section of current at high frequency where (a) $w/h \to 0$ and (b) $w/h \to \infty$.

![Figure 7](./figures/figure_07.png)

*Page 5. Interpretation: Schematic showing that at high frequency, current flows on both top and bottom faces for an isolated strip ($w/h \to 0$) but only on the bottom face for $w/h \to \infty$, doubling $R_s$.*

### Figure 8: Comparison of the computed $R_{\text{ac}}/R_{\text{dc}}$ values (solid lines) with [8] and [9] for $w/h \to 0$ (isolated strip).

![Figure 8](./figures/figure_08.png)

*Page 6. Interpretation: Normalized ac resistance vs. $P$ for $w/t = 1, 2, 5, 6$, demonstrating excellent agreement with Waldow & Wolff [8] and Cangellaris [9].*

### Figure 9: Variations of $R_s/R_{\text{dc}}$ with $P = \sqrt{2\mu\sigma f A}$ for different $w/h$ ratios; the ground plane is in gold and $w/t = 5$.

![Figure 9](./figures/figure_09.png)

*Page 6. Interpretation: Strip resistance $R_s/R_{\text{dc}}$ vs. $P$ for $w/h = 0.1, 5, 10, \infty$, showing asymptotic doubling from $w/h=0.1$ to $w/h \to \infty$.*

### Figure 10: The effective cross section of the current in the strip and the ground plane.

![Figure 10](./figures/figure_10.png)

*Page 6. Interpretation: High-frequency wide-strip illustration showing equal effective current cross sections in the lower strip skin layer and the ground plane directly beneath it, explaining $R_g \to R_s$.*

### Figure 11: Variations of the ground plane ac resistance normalized to the strip ac resistance, $R_g/R_s$, with $w/h$.

![Figure 11](./figures/figure_11.png)

*Page 6. Interpretation: $R_g/R_s$ vs. $w/h$ for four $(t, f)$ combinations, rising from $0$ to $0.84$ at $w/h=10$ and approaching $1$ asymptotically.*

### Figure 12: Comparison of the approximation formula of the normalized ground plane ac resistance (eq. (15a)) with the calculated values.

![Figure 12](./figures/figure_12.png)

*Page 7. Interpretation: Plots $(R_g/R_{\text{dc}})/(t/\delta)$ vs. $w/h$, showing that all four $(t, f)$ datasets collapse onto the closed-form curve $0.55(1 - e^{-w'/(1.2\pi)})$.*

#### Additional PDF Figure 13 (page 7, omitted from OCR manifest): Total ac resistance of a microstrip line for different $w/h$ ratios versus $P$ for $w/t = 5$.

![Figure 13](./figures/figure_13.png)

*Page 7. Interpretation: Compares $R_t/R_{\text{dc}}$ from the present method against Pucel's [5] and Wheeler's [6] high-frequency asymptotes for $w/h = 0.1, 5, 10$. Matches Wheeler at $P > 8$–$10$, while Pucel overestimates for $w/h > 5$.*

### Figure 14: Boundary segments and internal subdivisions used in the solution.

![Figure 14](./figures/figure_14.png)

*Page 9. Interpretation: Discretization of the strip boundary into $N_1, N_2, N_3$ segments and the interior into $N$ rectangular subdivisions with midpoints $(x_m, y_m)$.*

#### Additional PDF Figure 15 (page 9, omitted from OCR manifest): A line current over an infinite lossy ground plane and its image.

![Figure 15](./figures/figure_15.png)

*Page 9. Interpretation: 2-D geometry for Wait's Green's function showing a line current $I$ at $(x', y')$ above a lossy ground plane ($y=0$) and its image $-I$ at $(x', -y')$.*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported |
| Data | Not reported |
| Supplement | Not reported |

## References

1. J. R. James, R. S. Hall, and C. Wood, *Microstrip Antenna*. London: Peter Peregrinus, 1981, p. 26 DOI: not found `[unresolved]`
2. M. G. Stubbs, Y. L. Chow, and G. E. Howard, "Use of a spatial field technique for the analysis of active MMICs," in *Proc. 17th European Microwave Conf.* (Rome, Italy), 1987 DOI: [10.1109/euma.1987.333724](https://doi.org/10.1109/euma.1987.333724) `[resolved]`
3. R. H. Jansen, "A novel CAD tool and concept compatible with the requirements of multilayer GaAs MMIC technology," *IEEE MTT-S Int. Microwave Symp. Dig.*, 1985, pp. 711–714 DOI: not found `[error]`
4. H. A. Wheeler, "Formulas for the skin effect," *Proc. IRE*, vol. 30, pp. 412–424, Sept. 1942 DOI: [10.1109/jrproc.1942.232015](https://doi.org/10.1109/jrproc.1942.232015) `[resolved]`
5. R. A. Pucel, D. J. Masse, and C. P. Hartwig, "Losses in microstrip," *IEEE Trans. Microwave Theory Tech.*, vol. MTT-16, pp. 342–350, June 1968 DOI: not found `[error]`
6. H. A. Wheeler, "Transmission-line properties of a strip on a dielectric sheet on a plane," *IEEE Trans. Microwave Theory Tech.*, vol. MTT-25, pp. 631–647, Aug. 1977 DOI: [10.1109/tmtt.1977.1129179](https://doi.org/10.1109/tmtt.1977.1129179) `[resolved]`
7. S. J. Haefner, "Alternating current resistance of rectangular conductors," *Proc. IRE*, vol. 25, pp. 434–447, Apr. 1937 DOI: not found `[error]`
8. P. Waldow and I. Wolff, "The skin effect at high frequency," *IEEE Trans. Microwave Theory Tech.*, vol. MTT-33, pp. 1076–1082, Oct. 1985 DOI: [10.1109/tmtt.1985.1133172](https://doi.org/10.1109/tmtt.1985.1133172) `[resolved]`
9. A. C. Cangellaris, "The importance of skin effect in microstrip lines at high frequencies," in *IEEE MTT-S Int. Microwave Symp. Dig.*, 1988, vol. 1, pp. 197–198 DOI: not found `[error]`
10. E. Gaal, "Current distribution on a strip line," *Acta. Tech. (Budapest)*, vol. 38, pp. 387–397, 1962 DOI: not found `[unresolved]`
11. W. Wiesbeck, "Berechnung und messung der stromverteilung auf ungeschirmten streifenleitungen," *Nachrichtentech. Z.*, vol. 25, pp. 1–6, 1972 DOI: not found `[error]`
12. R. Faraji-Dana and Y. L. Chow, "The edge condition of the field and ac resistance of a rectangular strip conductor," *Proc. Inst. Elec. Eng.*, vol. 137, pt. H, no. 2, pp. 133–140, Apr. 1990 DOI: not found `[error]`
13. E. J. Denlinger, "A frequency dependent solution for microstrip transmission lines," *IEEE Trans. Microwave Theory Tech.*, vol. MTT-19, pp. 30–39, 1971 DOI: [10.1109/tmtt.1971.1127442](https://doi.org/10.1109/tmtt.1971.1127442) `[resolved]`
14. A. R. Djordjevic, T. K. Sarkar, and S. M. Rao, "Analysis of finite conductivity cylindrical conductor excited by axially-independent TM electromagnetic field," *IEEE Trans. Microwave Theory Tech.*, vol. MTT-33, pp. 960–966, Oct. 1985 DOI: [10.1109/tmtt.1985.1133156](https://doi.org/10.1109/tmtt.1985.1133156) `[resolved]`
15. R. Mittra and T. Itoh, "Analysis of microstrip transmission lines," in *Advances in Microwave*, L. Young and H. Sobol, Eds., vol. 8. New York: Academic Press, 1974, pp. 67–141 DOI: [10.1016/b978-0-12-027908-1.50008-6](https://doi.org/10.1016/b978-0-12-027908-1.50008-6) `[resolved]`
16. Y. L. Chow, J. Yang, and R. Faraji-Dana, "A multi-region field formulation and analysis of a thick microstripline with conductor loss," to be submitted for publication DOI: not found `[unresolved]`
17. S. Ramo, J. R. Whinnery, and T. VanDuzer, *Fields and Waves in Communication Electronics*. New York: Wiley, 1984, pp. 147–149 DOI: not found `[unresolved]`
18. R. E. Collin, *Foundations for Microwave Engineering*. New York: McGraw-Hill, 1966, pp. 80 and 102 DOI: not found `[error]`
19. H. B. Dwight, "Skin effect in tabular and flat conductor," *AIEE Trans.*, vol. 37, pp. 1379–1403, June 1918 DOI: not found `[error]`
20. R. Mittra and S. W. Lee, *Analytical Technique in the Theory of Guided Waves*. New York: Macmillan, 1971, pp. 4–11 DOI: not found `[error]`
21. R. E. Collin, *Field Theory of Guided Waves*. New York: McGraw-Hill, 1960, pp. 10, 17–20 DOI: not found `[unresolved]`
22. E. J. Denlinger, "Losses in microstrip lines," *IEEE Trans. Microwave Theory Tech.*, vol. MTT-28, pp. 513–522, June 1980 DOI: not found `[error]`
23. R. F. Harrington, *Field Computation by Moment Method*. New York: McGraw-Hill, 1968, ch. 1 DOI: not found `[error]`
24. J. R. Wait, *Electromagnetic Waves in Stratified Media*. Pergamon Press, 1970, p. 21 DOI: not found `[unresolved]`
25. J. R. Wait, "Characteristic of antenna over lossy earth," in *Antenna Theory*, R. E. Collin and F. J. Zuker, Eds., part 2. New York: McGraw-Hill, 1969, p. 482 DOI: not found `[error]`
26. A. Sommerfeld, *Partial Differential Equations in Physics*. New York: Academic Press, 1949, appendix vi DOI: not found `[unresolved]`
## Extraction notes

- Pass 0: scaffold; extract figures/tables; `audit_manifest.json` generated (10 pages, 12 indexed figure captions, 0 table captions; note OCR missed Figs. 5, 13, 15 in `audit_manifest.json`, though manual figure PNGs `figure_05.png`, `figure_13.png`, `figure_15.png` were captured).
- Pass 0.5: `verify_caption_crops.py` exited 0 (Caption-crop verification OK).
- Pass 1: initial draft (UTF-8), visually reading all 10 rendered pages (`audit_pages/page01_render.png`–`page10_render.png`) to recover equations and bibliography lines corrupted by 1990 scan OCR.

### Pass 2 audit log:

- Page 1: Verified title, authors (Reza Faraji-Dana, Y. Leonard Chow), affiliation (University of Waterloo), venue (IEEE Trans. MTT, vol. 38, no. 9, pp. 1268–1277, Sept. 1990), Abstract, Section I Introduction, and Fig. 1.
- Page 2: Verified Section II Basic Assumptions, Section III.A Formulation, Fig. 2, and eqs. (1)–(5).
- Page 3: Verified Fig. 3, eqs. (6)–(12) including $R_s$, $J_g(x)$, $H_x$, $R_g$, $R_m = 1/(\sigma\delta)$, and Section IV ($w/t=5$, $w/h=0.1$, gold $\sigma = 4.1\times 10^7\text{ S/m}$).
- Page 4: Verified Fig. 4, $3\%$–$7\%$ ($w/h=0.1$) and $40\%$–$50\%$ ($w/h=5, 10$) lower-edge concentration, Meixner's $r^{-1/3}$ edge condition, and Section V ($J_g(x)$ distribution).
- Page 5: Verified Fig. 5 (3-D plots, omitted from OCR manifest), Fig. 6, Fig. 7, $1$–$20\text{ GHz}$ ($4\ \mu\text{m}$) / $10$–$50\text{ GHz}$ ($2\ \mu\text{m}$) invariance, and Section VI eq. (13) ($R_s \to 2R_{\text{ac}}$).
- Page 6: Verified Figs. 8, 9, 10, 11, Section VII eq. (14) ($R_g \to R_s$), $R_g/R_s \in [0, 0.84]$, and eq. (15a).
- Page 7: Verified Fig. 12, Fig. 13 (omitted from OCR manifest), eq. (15b), Section VIII eqs. (16)–(17) ($\alpha_c = R_t/(2Z_0)$, $R_t = R_s + R_g$), Pucel vs. Wheeler comparison, and Section IX Conclusions.
- Page 8: Verified conclusion summary ($100\%$ error if $R_g$ omitted, $R_t \to 4R_{\text{ac}}$) and Appendix I separation-of-variables eqs. (A1)–(A6) ($7$–$100$ terms, avg $30$ terms for $10^{-9}$ tolerance).
- Page 9: Verified Fig. 14, Fig. 15 (omitted from OCR manifest), discretization rule of thumb ($< \delta$ for $<3\%$ error; $2\ \mu\text{m}\times 10\ \mu\text{m}$ gold at $10\text{ GHz}$ uses $N_s=48, N=80$), and Appendix II eqs. (A7)–(A12).
- Page 10: Verified eqs. (A13)–(A16) ($4\%$–$6\%$ difference between full Sommerfeld integral and image method), all 26 References (fixing OCR column-wrap splits on refs [6], [8], [11], [12], [13], [14], [20]), and author biographies.

### Pass 3 accuracy audit:

- Verified: Author names and order (Reza Faraji-Dana, Y. Leonard Chow), affiliation (University of Waterloo), venue (IEEE Trans. Microwave Theory Tech., vol. 38, no. 9, pp. 1268–1277, Sept. 1990), and paper DOI (`10.1109/22.58653`) against page 1 and IEEE Xplore header.
- Verified: All equations (1)–(17) and (A1)–(A16) directly against `audit_pages/page02_render.png`–`page10_render.png`, including $P = \sqrt{2\mu\sigma f A}$, $R_s$, $R_g$, eq. (15a)/(15b) ground-plane resistance approximation, and asymptotic limits ($R_s \to 2R_{\text{ac}}$, $R_g \to R_s$, $R_t \to 4R_{\text{ac}}$).
- Verified: Table extraction via `verify_table_extraction.py` (0 tables in `tables_manifest.json` and `audit_manifest.json`; exit 0).
- Verified: All 15 figure PNGs (`figure_01.png`–`figure_15.png`) visually against the rendered PDF pages; all 12 manifest figures confirmed via `select_figure.py`.
- Verified: All 26 references against page 10 rendered image and enriched with `resolve_dois.py --write-md` (7 resolved DOIs, remaining books/unmatched entries marked `DOI: not found [unresolved]`).
- Corrected: Fixed OCR corruption in equations, figure captions (e.g., `P` instead of `42afA`, `w/h \to \infty` instead of `w/h +m`), and reference year/page wrapping on page 10 (refs [6], [8], [11], [12], [13], [14], [20]). Noted printed typo in Fig. 12 caption where the paper refers to `(eq. (14))` instead of `(eq. (15a))`.

### Pass 3: Figure selection

Reviewed `figures/candidates/` and canonical `figures/figure_NN.png` against PDF pages; confirmed all 12 manifest figures via `select_figure.py`:

- Fig. 1: `z_manual` — clean schematic and caption, excludes author line above Fig. 1
- Fig. 2: `z_manual` — clean strip boundary-condition schematic, excludes page number 1269
- Fig. 3: `z_manual` — full-width 3-edge boundary field plot with clean white headroom
- Fig. 4: `z_manual` — full-width $w/h$ sweep plot, excludes running header
- Fig. 6: `a_column_vector` — clean right-column $J_g(x)$ plot and caption
- Fig. 7: `a_column_vector` — clean right-column effective cross-section schematic
- Fig. 8: `z_manual` — clean left-column comparison with [8] and [9], excludes running header
- Fig. 9: `a_column_vector` — clean left-column $R_s/R_{\text{dc}}$ vs. $P$ plot
- Fig. 10: `z_manual` — clean right-column ground-plane schematic, excludes page number 1273
- Fig. 11: `a_column_vector` — clean right-column $R_g/R_s$ vs. $w/h$ plot
- Fig. 12: `z_manual` — clean left-column $R_g$ approximation fit plot, separated from side-by-side Fig. 13
- Fig. 14: `z_manual` — clean left-column discretization schematic, separated from side-by-side Fig. 15
