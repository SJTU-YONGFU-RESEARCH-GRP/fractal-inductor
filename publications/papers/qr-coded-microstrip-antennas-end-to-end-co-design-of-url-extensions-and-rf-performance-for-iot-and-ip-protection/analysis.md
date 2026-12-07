# QR-Coded Microstrip Antennas: End-to-End Co-Design of URL Extensions and RF Performance for IoT and IP Protection

## Bibliographic information

| Field | Value |
|-------|-------|
| Authors | Yuting Hou (1,2,†), Chao Wang (2,†), Jinghua Zhang (2), Fu Qi Chua (2), Liyuan Du (1), Mayank Kumar Singh (2), Guoliang Feng (1,\*), Yongfu Li (2,\*) |
| Affiliations | 1. Xi'an Railway Vocational Technical Institute, Xi'an, China; 2. School of Integrated Circuits, Shanghai Jiao Tong University, Shanghai, China |
| Venue | 2026 IEEE 8th International Conference on Artificial Intelligence Circuits and Systems (AICAS) |
| Venue type | conference |
| Year | 2026 |
| Volume / issue / pages | pp. 481–485 (ISBN: 979-8-3195-4305-9) |
| Paper DOI | [10.1109/AICAS69579.2026.11762185](https://doi.org/10.1109/AICAS69579.2026.11762185) |
| arXiv | Not reported |
| URL | https://doi.org/10.1109/AICAS69579.2026.11762185 |
| Keywords | QR code, microstrip antenna, openEMS, IoT, genetic algorithm, NSGA-II, security, IP protection |
| Open access | No (IEEE Xplore subscription; authorized licensed use limited to Shanghai Jiao Tong University) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- **Problem:** Conventional QR labels and RF antennas are designed independently, enabling counterfeiters to copy a visual QR label without replicating the RF signature (or vice versa).
- **Method:** An end-to-end software pipeline treats the URL extension string (length 1–16) as a discrete optimization variable, encodes it into an ISO/IEC 18004 QR matrix, deterministically maps dark modules to copper pixels on an FR4-like microstrip stack-up ($\varepsilon_r = 4.3$, $p = 1.0\text{ mm}$) with topology-aware feed placement, and evaluates $S_{11}$ at 433 MHz, 915 MHz, and 2.4 GHz using a two-tier openEMS FDTD solver.
- **Results:** Across 7 single-objective optimizers (20 seeds, population 40, 100 generations), CMA-ES reaches the deepest full-sweep notch ($-75.0\text{ dB}$) while simulated annealing (SA) achieves the best median ($-18.6\text{ dB}$) and highest success rate ($44\%$ reaching $S_{11,\min} \le -20\text{ dB}$). Across 4 multi-objective optimizers, SPEA2 attains $-31.5\text{ dB}$ at 433 MHz and $-54.5\text{ dB}$ at 2.4 GHz, while NSGA-II achieves $-44.2\text{ dB}$ at 915 MHz.
- **Significance:** Establishes a reproducible co-design link where a standard, camera-decodable QR pattern physically doubles as a functional microstrip antenna, supporting future RF-assisted hardware verification and IP protection.

## Problem statement

In deployed Internet of Things (IoT) systems, device identity labels (such as printed QR codes encoding URLs or identifiers) and radio-frequency (RF) front-end antennas are designed in separate domains. Because the visual QR pattern has no electromagnetic coupling to the RF radiating structure, a counterfeiter can easily clone a QR sticker onto unauthorized hardware or reuse legitimate RF hardware with spoofed visual identifiers.

Conversely, existing attempts to combine QR aesthetics with RF tags either restrict the design to fixed, non-general encodings [11], sacrifice standard ISO/IEC 18004 camera decodability [12], or embed passive chipless backscatter resonators rather than active communication antennas [13]. The paper addresses the lack of an automated, reproducible co-design framework that simultaneously guarantees standard QR readability and functional multi-band microstrip antenna impedance matching.

## Motivation

IoT deployments require stronger physical-digital identity binding against cloning, spoofing, and key-extraction attacks [1]–[5]. Standard microstrip antennas targeting common ISM/IoT bands (433 MHz, 915 MHz, and 2.4 GHz) require no exotic substrates when implemented on FR4-class PCBs, and QR codes can be read by ubiquitous smartphone cameras without specialized RF readers. If the QR copper pattern itself forms the microstrip radiating patch, a verifier could read the QR code, deterministically reconstruct the expected antenna layout and $S_{11}$ profile, and cross-check it against measured RF behavior [3], [14]—turning everyday product URLs into intrinsic physical-layer identifiers.

## Prior art

The paper positions its co-design framework against three main bodies of prior work:

- **Physical-layer security and EM tagging:** IoT cloning/spoofing surveys [1]–[4] and wireless/IC device fingerprinting [5], [9], [10] rely on manufacturing variations or custom signal processing. Chipless RFID tags [7] and time-modulated coded metasurfaces [8] encode electromagnetic IDs, while challenge-response physical-layer authentication [14] leverages controllable channel/EM responses, but these typically require specialized substrates or dedicated readers.
- **QR-RF hybrid structures:** Numan-Al-Mobin et al. [11] integrated a 2.45 GHz RFID tag antenna with a QR pattern for specific encodings. Betancourt et al. [12] used genetic algorithms to synthesize QR-like chipless RFID tags that are not decodable by standard QR readers. Wang et al. [13] embedded chipless RFID resonators inside QR modules for passive backscatter rather than active microstrip communication.
- **Evolutionary antenna optimization:** Standard EM optimization employs continuous-variable PSO [17], CMA-ES [18], surrogate/ML-assisted DE and Bayesian neural networks [19]–[21], SA [22], ACO [23], and multi-objective NSGA-II [15] / NSGA-III [16]. Unlike continuous-geometry pixel/patch optimization, this work operates directly over discrete variable-length URL extension strings constrained by ISO/IEC 18004 [6].

## Category of work

Primary: `antenna-codesign-algorithm`  
Secondary: `circuit-design`  
Note: End-to-end evolutionary optimization pipeline over discrete URL strings coupled to deterministic openEMS FDTD microstrip patch synthesis (`antenna-codesign-algorithm` added as domain tag in Extraction notes).

## Method / approach

The pipeline comprises three tightly coupled phases (Fig. 1 and Fig. 2):

1. **Candidate generation over discrete URL space:** A candidate solution is a variable-length URL extension string $x$ (length $1\text{–}16$ characters over an alphabet of lowercase letters `[a-z]`, digits `[0-9]`, `-`, and `_`) appended to a fixed base URL (e.g., `https://yongfu-li.github.io/`). Each candidate is encoded into a strictly binary, square ISO/IEC 18004 [6] QR matrix under fixed version and error-correction settings.
2. **Deterministic QR-to-microstrip mapping and topology-aware feed placement:** Each dark module (`1`) maps to a square copper pixel of side $p = 1.0\text{ mm}$ on the top layer of a dielectric substrate (FR4-like, $\varepsilon_r = 4.3$, thickness $h = 0.8\text{–}1.6\text{ mm}$) backed by a finite ground plane, while white modules (`0`) remain bare substrate. Connected copper components are extracted; the largest connected component is chosen as the primary radiating patch, and a lumped feed port is placed on a copper pixel in the leftmost column near the vertical center within the global left half of the QR matrix. Connectivity checks verify the feed lies on copper and has sufficient local connectivity. Invalid geometries or openEMS solver errors return a large penalty fitness ($-1 \times 10^9$) rather than aborting the search.
3. **Two-tier FDTD simulation and objective evaluation:** A fast openEMS FDTD preset screens all candidates; designs achieving $\min S_{11} \le -15\text{ dB}$ across target bands are re-simulated with an accurate preset. Per-band minimum return loss $\tilde{S}_{11}^{(b)}$ is extracted within configured frequency windows around $433\text{ MHz}$, $915\text{ MHz}$, and $2.4\text{ GHz}$:
   - **Single-objective scalar evaluators:** `"weighted-all"` (weighted sum of clipped $S_{11}$ across bands) and `"any-band"` (rewards deep matching in at least one target band window).
   - **Multi-objective vector evaluator:**
     $$\mathbf{f}(x) = \left(-\tilde{S}_{11}^{(433)},\ -\tilde{S}_{11}^{(915)},\ -\tilde{S}_{11}^{(2.4\text{G})}\right)$$
     where each $\tilde{S}_{11}$ is clipped at a floor (e.g., $-30\text{ dB}$) to balance Pareto front exploration.
4. **Evolutionary search infrastructure:** Fitness evaluations are cached by URL extension string. Population-based methods use string-level tournament selection, length-adapting one-point crossover, and character-level mutation, while trajectory-based optimizers (SA, BO, ACO) refine starting extension strings.

## Experimental setup

- **Substrate & geometry:** FR4-like dielectric ($\varepsilon_r = 4.3$), thickness $h = 0.8\text{–}1.6\text{ mm}$, finite ground plane, QR module pitch $p = 1.0\text{ mm}$, lumped feed port placed automatically on the largest connected copper cluster.
- **Frequency bands & sweep:** Three IoT target bands at 433 MHz, 915 MHz, and 2.4 GHz (plotted sweep in Figs. 2–3 spans $0.3\text{–}3.5\text{ GHz}$).
- **Search space:** URL extensions of 1–16 characters from `[a-z0-9_-]` appended to `https://yongfu-li.github.io/`.
- **Optimizers evaluated:**
  - *Single-objective (7):* GA [12], PSO [17], DE [19], CMA-ES [18], SA [22], BO [20], ACO [23], evaluated with the `"any-band"` windowed objective.
  - *Multi-objective (4):* NSGA-II [15], NSGA-III [16], SPEA2, MOEA/D, optimizing the 3D vector $\mathbf{f}(x)$.
- **Budget & statistical protocol:** Population size $40$, $100$ generations (Section II-D also mentions general budgets of $20\text{–}100$ generations/iterations), and $20$ random seeds per algorithm with evaluation caching. Note: In Table I, because the `"any-band"` implementation uses per-band windowed $S_{11}$ rather than the global sweep minimum, Table I reports the full-sweep minimum $S_{11,\min}$ as an auxiliary statistic and defines success rate as the fraction of runs reaching $S_{11,\min} \le -20\text{ dB}$.

## Results summary

- **Single-objective comparison (Table I):** All seven algorithms locate deep narrow-band resonances, but consistency varies widely. CMA-ES produces the deepest single-run notch ($-75.0\text{ dB}$), followed by SA ($-60.0\text{ dB}$), PSO ($-57.9\text{ dB}$), ACO ($-57.6\text{ dB}$), and DE ($-57.4\text{ dB}$), whereas BO reaches only $-37.4\text{ dB}$. In aggregate reliability across 20 seeds, SA outperforms all peers with a mean best $S_{11,\min}$ of $-18.4\text{ dB}$, median $-18.6\text{ dB}$, lowest standard deviation tied with ACO ($7.3\text{ dB}$), and highest success rate ($44\%$, vs. $29\text{–}32\%$ for GA/PSO/DE/CMA-ES/BO and $20\%$ for ACO).
- **Multi-objective comparison (Table II, Figs. 3–4):** No single multi-objective solver dominates all three bands simultaneously. SPEA2 achieves the strongest notches at 433 MHz ($-31.5\text{ dB}$) and 2.4 GHz ($-54.5\text{ dB}$), whereas NSGA-II achieves the strongest 915 MHz notch ($-44.2\text{ dB}$) and strong secondary performance ($-31.3\text{ dB}$ at 433 MHz, $-37.3\text{ dB}$ at 2.4 GHz). Average non-dominated front sizes are comparable for NSGA-III ($7.2$), NSGA-II ($7.1$), and SPEA2 ($7.0$), and smaller for MOEA/D ($5.3$).
- **Three-band trade-offs (Figs. 3–4):** Specialist QR designs excel in one band at the expense of the others—for example, `6ebuzhzqbkmj` achieves $-28.5\text{ dB}$ at 433 MHz with near-zero matching at 915 MHz ($-0.0\text{ dB}$) and 2.4 GHz ($-0.1\text{ dB}$); `8sps4qwsuc6t025` achieves $-43.1\text{ dB}$ at 915 MHz ($-0.1\text{ dB}$ at 433 MHz, $-0.6\text{ dB}$ at 2.4 GHz); and `dcl7z6` achieves $-26.7\text{ dB}$ at 2.4 GHz plus moderate 915 MHz matching ($-14.7\text{ dB}$), while showing $-1.8\text{ dB}$ at 433 MHz. The NSGA-II 3D Pareto front (Fig. 4) clusters into distinct 433 MHz-, 915 MHz-, and 2.4 GHz-dominant branches.

## Contributions

- An end-to-end automated co-design pipeline linking discrete URL extension strings to ISO/IEC 18004 QR matrices and microstrip antenna geometries.
- Deterministic QR-to-microstrip copper mapping paired with connected-component analysis and topology-aware feed placement/validation.
- Multi-band $S_{11}$ evaluation using a two-tier openEMS FDTD workflow with both scalar (`any-band`, `weighted-all`) and 3D vector optimization objectives across 11 single- and multi-objective algorithms.
- A security and IP-protection framing in which the camera-decodable QR pattern and RF response are intrinsically coupled as a unified hardware identifier.

## Innovations

- **URL-extension parameterization of EM geometry:** Rather than optimizing pixel bitmaps directly (which breaks standard QR decodability [12]), optimizing the appended URL string guarantees every evaluated geometry corresponds to a valid, camera-readable QR code by construction.
- **Analysis:** Topology-aware dynamic feed relocation to the largest connected copper island allows arbitrary QR bit patterns—whose pixel connectivity changes unpredictably with Reed–Solomon error-correction and masking—to remain feedable without manual layout intervention.
- **Analysis:** Two-tier FDTD screening combined with string-keyed evaluation caching makes discrete metaheuristic benchmarking across 20 seeds per algorithm computationally tractable despite many invalid or disconnected pixel layouts.

## Limitations and future work

- **Simulation-only validation:** All results rely on openEMS FDTD simulations; physical PCB fabrication, VNA $S_{11}$ measurement, radiation efficiency, gain, and radiation patterns are deferred to future work.
- **FDTD solver artifacts:** As noted in Fig. 3, openEMS exhibits non-physical $S_{11} > 0\text{ dB}$ segments at certain frequencies (omitted from plots as solver artifacts), indicating mesh/PML/convergence sensitivity on fragmented pixel geometries.
- **Strong cross-band trade-offs:** Single QR geometries struggle to achieve simultaneous deep matching across all three bands (433 MHz, 915 MHz, 2.4 GHz) in a fixed-size $p = 1.0\text{ mm}$ footprint (Fig. 4).
- **Incomplete security evaluation:** The paper frames RF-assisted verification conceptually, but does not quantify counterfeiting resistance, manufacturing-tolerance sensitivity, QR-to-$S_{11}$ collision rates, or verifier false-accept/false-reject rates.
- **Future directions noted by authors:** Surrogate modeling, advanced optimizers, hardware fabrication studies, and formal security/fingerprinting analyses.

## Research opportunity

1. **Gap from prior art:** Earlier QR-RF work either broke standard QR decoding ([12]), targeted narrow fixed encodings ([11]), or operated only as passive chipless backscatter ([13]).
2. **Gap from this paper:** The framework validates only simulated return loss ($S_{11}$) on a single fixed module pitch ($p = 1.0\text{ mm}$) without radiation efficiency/gain metrics, physical PCB/VNA verification, surrogate acceleration, or quantitative security metrics (uniqueness, unclonability, and fabrication tolerance).
3. **Concrete opportunities:**
   - *Analysis:* **Fabricate and VNA-measure Pareto designs** (`6ebuzhzqbkmj`, `8sps4qwsuc6t025`, `dcl7z6`) on FR4 ($h = 0.8\text{–}1.6\text{ mm}$) to quantify real-world $S_{11}$ shift, radiation efficiency, gain, and QR scan reliability when copper/solder-mask contrast and coaxial SMA feed parasitics are present.
   - *Analysis:* **Diagnose and eliminate openEMS $S_{11} > 0\text{ dB}$ artifacts** (Fig. 3) via adaptive sub-grid meshing around disconnected/corner-touching QR pixels and port de-embedding, plus evaluate radiation efficiency $\eta_{\text{rad}}$ alongside $S_{11}$ so deep notches are not merely ohmic/dielectric loss in thin meandered traces.
   - *Analysis:* **Surrogate-assisted discrete optimization** combining graph/CNN predictors on QR bitmaps (or Reed–Solomon-aware string embeddings) with two-tier FDTD to push multi-objective search toward genuine dual/tri-band matching and higher single-objective success rates above SA's $44\%$.
   - *Analysis:* **Quantitative IP-protection benchmark:** Measure $S_{11}$ uniqueness across thousands of URLs (entropy/collision analysis) and sensitivity to substrate $\varepsilon_r$ and etch variations to define pass/fail verification thresholds for the proposed QR-to-RF challenge-response workflow.

## Pros and cons

### Pros

- **Strict standard compliance:** Searching over URL extensions guarantees 100% ISO/IEC 18004 QR decodability by construction, overcoming the main limitation of pixel-level GA tags [12].
- **Comprehensive algorithm benchmark:** Evaluates 7 single-objective and 4 multi-objective algorithms under matched budgets and 20 random seeds, revealing meaningful differences (e.g., CMA-ES peak depth vs. SA median/success-rate robustness; SPEA2 vs. NSGA-II band specialization).
- **Graceful handling of discrete topology failures:** Connected-component feed selection and $-10^9$ error penalties prevent search crashes across sparse/disconnected QR patterns.
- **Transparent reporting of anomalies:** Explicitly flags `"any-band"` vs. full-sweep $S_{11,\min}$ discrepancy in Table I and openEMS $S_{11} > 0\text{ dB}$ artifacts in Fig. 3.

### Cons

- **Missing radiation and bandwidth metrics:** *Analysis:* Evaluating only minimum $S_{11}$ in narrow band windows does not prove an efficient radiator; lossy or poorly matched small-cluster structures can produce narrow $S_{11}$ dips with low radiation efficiency or tiny impedance bandwidth (especially at 433 MHz where a ~25–30 mm QR patch is electrically very small, $\sim \lambda/25$).
- **No physical prototype or measurement:** *Analysis:* Without fabricated PCBs and VNA measurements, the impact of corner-touching pixels, SMA feed soldering, substrate $\varepsilon_r$ dispersion, and solver passivity artifacts ($S_{11} > 0\text{ dB}$) remains unverified.
- **Single-objective metric mismatch:** *Analysis:* Table I evaluates algorithms using full-sweep $S_{11,\min}$ even though the optimizers actually optimized the windowed `"any-band"` objective, which weakens direct fairness/interpretation of Table I rankings.
- **No quantitative security or scan-readability test:** *Analysis:* Camera decodability under real copper/substrate contrast (without white silkscreen/solder mask) and resistance to deliberate counterfeit approximations are asserted conceptually rather than measured.
- **Minor figure inconsistency:** *Analysis:* Fig. 2's Step 5 summary box lists `433 MHz: 34.8 dB` for extension `dcl7z6`, whereas Step 4 in Fig. 2 and Fig. 3(c) show `-1.8 dB` at 433 MHz (consistent with an unclipped solver artifact or labeling typo).

## Benchmarks and tables

### Table I: SINGLE-OBJECTIVE ALGORITHM PERFORMANCE COMPARISON

Source page 4.  
Data: [CSV](./tables/table_i.csv) | [Image](./tables/table_i.png)  
Comparison of seven single-objective algorithms over 20 random seeds (population 40, 100 generations) using auxiliary full-sweep minimum $S_{11,\min}$ and $S_{11,\min} \le -20\text{ dB}$ success rate.

| Algorithm | Best $S_{11,\mathrm{min}}$ (dB) | Mean Best $S_{11,\mathrm{min}}$ (dB) | Std. Dev. (dB) | Median $S_{11,\mathrm{min}}$ (dB) | Success Rate (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| GA | -48.4 | -16.8 | 7.5 | -15.6 | 30 |
| PSO | -57.9 | -16.5 | 7.7 | -15.2 | 29 |
| DE | -57.4 | -16.7 | 7.8 | -15.5 | 30 |
| CMA-ES | -75.0 | -16.9 | 7.9 | -15.8 | 31 |
| SA | -60.0 | -18.4 | 7.3 | -18.6 | 44 |
| BO | -37.4 | -17.5 | 7.4 | -16.6 | 32 |
| ACO | -57.6 | -17.2 | 7.3 | -16.1 | 20 |

### Table II: MULTI-OBJECTIVE ALGORITHM PERFORMANCE COMPARISON

Source page 4.  
Data: [CSV](./tables/table_ii.csv) | [Image](./tables/table_ii.png)  
Comparison of four multi-objective algorithms across 433 MHz, 915 MHz, and 2.4 GHz target bands and average Pareto front size.

| Algorithm | Best $S_{11}$ at 433 MHz (dB) | Best $S_{11}$ at 915 MHz (dB) | Best $S_{11}$ at 2.4 GHz (dB) | Front Size (avg.) |
| --- | ---: | ---: | ---: | ---: |
| NSGA-II | -31.3 | -44.2 | -37.3 | 7.1 |
| NSGA-III | -22.9 | -37.0 | -32.2 | 7.2 |
| SPEA2 | -31.5 | -35.4 | -54.5 | 7.0 |
| MOEA/D | -21.6 | -38.2 | -35.1 | 5.3 |

## Figures

### Figure 1: End-to-end pipeline from URL extension strings to QR-coded antenna evaluation and optimization.

![Figure 1](./figures/figure_01.png)

*Page 1. Interpretation: Three-phase architecture showing candidate generation from URL extensions to QR matrices, deterministic EM evaluation in openEMS FDTD, and downstream single- or multi-objective optimization outputs.*

### Figure 2: Candidate evaluation workflow from URL extension to objective computation.

![Figure 2](./figures/figure_02.png)

*Page 3. Interpretation: Step-by-step evaluation of extension `dcl7z6` from QR generation and largest-component feed selection through 3D FR4 microstrip modeling, openEMS $S_{11}$ sweep ($-14.7\text{ dB}$ at 915 MHz, $-26.7\text{ dB}$ at 2.4 GHz), and scalar/vector objective formation (noting the Step 5 box prints `34.8 dB` at 433 MHz vs. `-1.8 dB` in Step 4/Fig. 3c).*

### Figure 3: Representative three-band trade-off examples from the multi-objective optimization results. For visualization, non-physical openEMS segments with S11 > 0 dB are omitted from the plotted curve and indicated as solver artifacts.

![Figure 3](./figures/figure_03.png)

*Page 4. Interpretation: Three Pareto-optimal specialist QR antennas—(a) `6ebuzhzqbkmj` ($-28.5\text{ dB}$ at 433 MHz), (b) `8sps4qwsuc6t025` ($-43.1\text{ dB}$ at 915 MHz), and (c) `dcl7z6` ($-26.7\text{ dB}$ at 2.4 GHz, $-14.7\text{ dB}$ at 915 MHz)—illustrating distinct feed-connected copper sub-clusters and strong single-band specialization.*

### Figure 4: Three-dimensional Pareto front from NSGA-II optimization in the three-band objective space.

![Figure 4](./figures/figure_04.png)

*Page 4. Interpretation: 3D scatter of non-dominated NSGA-II solutions in $(-\tilde{S}_{11}(433\text{ MHz}), -\tilde{S}_{11}(915\text{ MHz}), -\tilde{S}_{11}(2.4\text{ GHz}))$ space showing clear clustering into 433 MHz-, 915 MHz-, and 2.4 GHz-dominant regimes.*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Described as an "open-source pipeline" (Sections I and V) using openEMS and Python optimizers; no explicit repository URL is printed in the paper (example base URL shown in Section III-A: `https://yongfu-li.github.io/`) |
| Data | Not reported (20 random seeds, population 40, 100 generations; evaluation cached per URL extension) |
| Supplement | Not reported |

## References

1. A. Cirne, P. R. Sousa et al., "Hardware Security for Internet of Things Identity Assurance," *IEEE Communications Surveys & Tutorials*, vol. 26, no. 2, pp. 1041–1079, Secondquarter 2024 DOI: not found `[error]`
2. V. Hassija, V. Chamola et al., "A Survey on IoT Security: Application Areas, Security Threats, and Solution Architectures," *IEEE Access*, vol. 7, pp. 82721–82743, 2019 DOI: not found `[error]`
3. M. N. Aman, M. H. Basheer, and B. Sikdar, "Two-Factor Authentication for IoT With Location Information," *IEEE Internet of Things Journal*, vol. 6, no. 2, pp. 3335–3351, April 2019 DOI: not found `[error]`
4. K. Bu, M. Weng et al., "You Can Clone But You Cannot Hide: A Survey of Clone Prevention and Detection for RFID," *IEEE Communications Surveys & Tutorials*, vol. 19, no. 3, pp. 1682–1700, thirdquarter 2017 DOI: not found `[error]`
5. Q. Xu, R. Zheng et al., "Device fingerprinting in wireless networks: Challenges and opportunities," *IEEE Communications Surveys & Tutorials*, vol. 18, no. 1, pp. 94–104, Firstquarter 2016 DOI: not found `[error]`
6. "ISO/IEC 18004:2024 – Information technology — Automatic identification and data capture techniques — QR code bar code symbology specification," International Organization for Standardization (ISO) and International Electrotechnical Commission (IEC), Aug. 2024. Available: https://www.iso.org/standard/83389.html DOI: [10.3403/30401701u](https://doi.org/10.3403/30401701u) `[resolved]`
7. A. Vena, E. Perret et al., "Design of chipless rfid tags printed on paper by flexography," *IEEE Transactions on Antennas and Propagation*, vol. 61, no. 12, pp. 5868–5877, Dec. 2013 DOI: not found `[error]`
8. Z. Ning, M. Li et al., "Multifunctional time-modulated metasurface-enabled electromagnetic tags for cooperative target recognition," *IEEE Transactions on Microwave Theory and Techniques*, vol. 73, no. 5, pp. 2978–2991, May 2025 DOI: not found `[error]`
9. D. R. Reising, M. A. Temple, and J. A. Jackson, "Authorized and rogue device discrimination using dimensionally reduced rf-dna fingerprints," *IEEE Transactions on Information Forensics and Security*, vol. 10, no. 6, pp. 1180–1192, June 2015 DOI: not found `[error]`
10. W. E. Cobb, E. D. Laspe et al., "Intrinsic physical-layer authentication of integrated circuits," *IEEE Transactions on Information Forensics and Security*, vol. 7, no. 1, pp. 14–24, Feb. 2012 DOI: not found `[error]`
11. A. Md Numan-Al-Mobin, W. M. Cross et al., "RFID integrated QR code tag antenna," in *IEEE MTT-S International Microwave Symposium*, May 2015, pp. 1–3 DOI: not found `[error]`
12. D. Betancourt, M. Barahona et al., "Design of Printed Chipless-RFID Tags With QR-Code Appearance Based on Genetic Algorithm," *IEEE Transactions on Antennas and Propagation*, vol. 65, no. 5, pp. 2190–2195, May 2017 DOI: [10.1109/tap.2017.2684193](https://doi.org/10.1109/tap.2017.2684193) `[resolved]`
13. X. Wang, Y. Tao et al., "Design of High-Data-Density Chipless RFID Tag Embedded in QR Code," *IEEE Transactions on Antennas and Propagation*, vol. 70, no. 3, pp. 2189–2198, March 2022 DOI: [10.1109/tap.2021.3111335](https://doi.org/10.1109/tap.2021.3111335) `[resolved]`
14. S. Tomasin, H. Zhang et al., "Challenge-response physical layer authentication over partially controllable channels," *IEEE Communications Magazine*, vol. 60, no. 12, pp. 138–144, Dec. 2022 DOI: not found `[error]`
15. K. Deb, A. Pratap et al., "A fast and elitist multiobjective genetic algorithm: Nsga-ii," *IEEE Transactions on Evolutionary Computation*, vol. 6, no. 2, pp. 182–197, April 2002 DOI: not found `[error]`
16. K. Deb and H. Jain, "An evolutionary many-objective optimization algorithm using reference-point-based nondominated sorting approach, part i: Solving problems with box constraints," *IEEE Transactions on Evolutionary Computation*, vol. 18, no. 4, pp. 577–601, Aug. 2014 DOI: [10.1109/tevc.2013.2281535](https://doi.org/10.1109/tevc.2013.2281535) `[resolved]`
17. A. A. Minasian and T. S. Bird, "Particle swarm optimization of microstrip antennas for wireless communication systems," *IEEE Transactions on Antennas and Propagation*, vol. 61, no. 12, pp. 6214–6217, Dec. 2013 DOI: [10.1109/tap.2013.2281517](https://doi.org/10.1109/tap.2013.2281517) `[resolved]`
18. P. J. Gorman, M. D. Gregory, and D. H. Werner, "Design of ultra-wideband, aperiodic antenna arrays with the cma evolutionary strategy," *IEEE Transactions on Antennas and Propagation*, vol. 62, no. 4, pp. 1663–1672, April 2014 DOI: not found `[error]`
19. B. Liu, H. Aliakbarian et al., "An efficient method for antenna design optimization based on evolutionary computation and machine learning techniques," *IEEE Transactions on Antennas and Propagation*, vol. 62, no. 1, pp. 7–18, Jan. 2014 DOI: not found `[error]`
20. Y. Liu, B. Liu et al., "An efficient method for antenna design based on a self-adaptive bayesian neural network-assisted global optimization technique," *IEEE Transactions on Antennas and Propagation*, vol. 70, no. 12, pp. 11375–11388, Dec. 2022 DOI: not found `[error]`
21. B. Liu, M. O. Akinsolu et al., "An efficient method for complex antenna design based on a self adaptive surrogate model-assisted optimization technique," *IEEE Transactions on Antennas and Propagation*, vol. 69, no. 4, pp. 2302–2315, April 2021 DOI: [10.1109/tap.2021.3051034](https://doi.org/10.1109/tap.2021.3051034) `[resolved]`
22. P. J. Bevelacqua and C. A. Balanis, "Optimizing antenna array geometry for interference suppression," *IEEE Transactions on Antennas and Propagation*, vol. 55, no. 3, pp. 637–641, March 2007 DOI: not found `[error]`
23. P. Rocca, L. Manica, and A. Massa, "An improved excitation matching method based on an ant colony optimization for suboptimal-free clustering in sum-difference compromise synthesis," *IEEE Transactions on Antennas and Propagation*, vol. 57, no. 8, pp. 2297–2306, Aug. 2009 DOI: not found `[error]`
## Extraction notes

- Pass 0: scaffold; extracted figures/tables; `audit_manifest.json` generated (5 pages, 4 figures, 2 tables).
- Pass 0.5: `verify_caption_crops.py` passed (exit 0); added `antenna-codesign-algorithm` as primary category tag per `reference.md` `{topic}-algorithm` convention.
- Pass 1: initial draft written in UTF-8 following `paper-analysis.md` template with all 19 sections, `./paper.pdf` link, 2 tables, 4 figures, and 23 bibliography entries.

### Pass 2 audit log:

- Page 1: Checked title, 8 authors with joint-first (`†`) and corresponding (`*`) markers, 2 affiliations, AICAS 2026 venue/DOI/pages (`481–485`), Abstract, Index Terms, Section I (Introduction), and Fig. 1 caption/diagram. All captured in Bibliographic information, TL;DR, Problem statement, Motivation, Prior art, and Figures.
- Page 2: Checked end of Section I (4 author-stated contributions), Section II (A–D: data flow, deterministic QR-to-FR4 mapping $\varepsilon_r=4.3$, $h=0.8\text{–}1.6\text{ mm}$, $p=1.0\text{ mm}$, largest-component feed placement, $-1\times 10^9$ penalty, two-tier FDTD with $-15\text{ dB}$ threshold, `weighted-all`/`any-band`/3D vector objective $\mathbf{f}(x)$), and Section III-A (URL base `https://yongfu-li.github.io/`, alphabet `[a-z0-9_-]`, length 1–16, ISO/IEC 18004 constraints). All captured in Method, Experimental setup, and Contributions.
- Page 3: Checked Fig. 2 diagram and caption, remainder of Section III-A (graceful failure penalty), Section III-B (7 single-objective + 4 multi-objective algorithms, string operators, evaluation caching, 20 random seeds), Section IV-A (any-band vs. full-sweep $S_{11,\min}$ note, CMA-ES $-75.0\text{ dB}$, SA $-18.6\text{ dB}$ median / $44\%$ success rate), Section IV-B (SPEA2 $-31.5\text{ dB}$ / $-54.5\text{ dB}$, NSGA-II $-44.2\text{ dB}$, avg front size ~7 vs. MOEA/D smaller), and start of Section IV-C. All captured in Method, Experimental setup, Results summary, and Figures.
- Page 4: Checked Table I (7 rows), Table II (4 rows), Fig. 3 (3 specialist QR+S11 subpanels `6ebuzhzqbkmj`, `8sps4qwsuc6t025`, `dcl7z6` + solver artifact caption note), Fig. 4 (3D NSGA-II Pareto front), remainder of Section IV-C, Section V (Conclusion), and Reference [1]. All captured in Benchmarks and tables, Figures, Results summary, Limitations, and References.
- Page 5: Checked References [2]–[23] (22 entries on page 5, total 23 references across pages 4–5). Count verified 23/23 in `## References`.

### Pass 3 accuracy audit:

- Verified: All 8 author names, superscripts (`1,2†`, `*`), and affiliations (Xi'an Railway Vocational Technical Institute; Shanghai Jiao Tong University) match Page 1 PDF exactly.
- Verified: Venue (`2026 IEEE 8th International Conference on Artificial Intelligence Circuits and Systems (AICAS)`), venue type (`conference`), year (`2026`), pages (`481–485`), ISBN (`979-8-3195-4305-9`), and DOI (`10.1109/AICAS69579.2026.11762185`) match Page 1 margin/footer metadata.
- Verified: Every numeric cell in Table I (7 rows × 6 columns, 48 cells) and Table II (4 rows × 5 columns, 25 cells) checked directly against `table_i.png`, `table_ii.png`, and `audit_pages/page04_render.png` (`verify_table_extraction.py` returned 1.0 match ratio on both).
- Verified: All 4 figure captions, page numbers, extension IDs (`6ebuzhzqbkmj`, `8sps4qwsuc6t025`, `dcl7z6`), and S11 numbers (`-28.5 dB`, `-43.1 dB`, `-26.7 dB`, `-14.7 dB`, etc.) checked against `figure_01.png`–`figure_04.png` and noted the `34.8 dB` vs `-1.8 dB` label discrepancy in Fig. 2 Step 5 vs Step 4/Fig. 3(c).
- Corrected: Pass 0 `capture_tables.py` had misclassified Table II as `placement: above_caption`, causing `table_ii.png` to capture Table I + Table II's caption while `table_i.csv` merged both tables and `table_ii.csv` contained Table I. Re-rendered `tables/table_ii.png` via `render_pdf_clip.py --page 4 --rect 31 180 564.3 271 --zoom 4 --white-pad 12`, rebuilt clean `table_i.csv`/`.md` and `table_ii.csv`/`.md`, updated `tables/tables_manifest.json`, and re-verified with `verify_caption_crops.py` (exit 0) and `verify_table_extraction.py` (100% match).
- Verified: Reference DOIs resolved via `resolve_dois.py --write-md` and matched against `references_enriched.json` (23 entries).

### Pass 3: Table extraction

- Table I: `table_i.png` verified clean; original `table_i.csv` had ingested Table II rows due to shared full-width body box—replaced with clean 8-row × 6-col `table_i.csv`/`table_i.md` verified 48/48 cells against `table_i.png`.
- Table II: Pass 0 `table_ii.png` was `above_caption` (captured Table I instead of Table II body); re-clipped via `render_pdf_clip.py` (`--white-pad 12`) and replaced `table_ii.csv`/`table_ii.md` with clean 5-row × 5-col data verified 25/25 cells against `table_ii.png`.

### Pass 3: Figure selection

- Fig. 1: `e_near_caption_drawing` — tight diagram+caption frame avoiding the title/author block present in `a_column_vector`.
- Fig. 2: `f_near_caption_full_drawing` — full-width 5-step evaluation workflow diagram and caption.
- Fig. 3: `c_column_raster` — complete 3-panel QR + $S_{11}$ trade-off plots with legend and 4-line caption.
- Fig. 4: `c_column_raster` — complete 3D NSGA-II Pareto front plot with legend and 2-line caption.
