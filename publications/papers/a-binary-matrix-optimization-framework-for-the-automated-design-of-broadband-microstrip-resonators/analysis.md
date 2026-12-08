# A Binary Matrix Optimization Framework for the Automated Design of Broadband Microstrip Resonators

## Bibliographic information

| Field | Value |
|-------|-------|
| Authors | Fu Qi Chua (1,2,†), Chao Wang (1,†), Jinghua Zhang (1), Kian Kit Cheah (1,2), Harikrishnan Ramiah (2,‡), Yongfu Li (1,‡) |
| Affiliations | 1. School of Integrated Circuits, Shanghai Jiao Tong University, Shanghai, China; 2. Department of Electrical Engineering, University of Malaya, Malaysia |
| Venue | 2026 IEEE 8th International Conference on Artificial Intelligence Circuits and Systems (AICAS) |
| Venue type | conference |
| Year | 2026 |
| Volume / issue / pages | pp. 141–145 |
| Paper DOI | [10.1109/AICAS69579.2026.11761578](https://doi.org/10.1109/AICAS69579.2026.11761578) |
| arXiv | Not applicable |
| URL | https://doi.org/10.1109/AICAS69579.2026.11761578 |
| Keywords | binary matrix optimization, inductor design, resonator design, FDTD simulation, evolutionary algorithms, openEMS, planar geometry |
| Open access | No (IEEE Xplore, ISBN 979-8-3195-4305-9) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- **Problem:** Traditional planar RF inductor and microstrip resonator designs rely on parameterized canonical shapes (e.g., spirals), which restrict the topological search space and leave non-intuitive, higher-performance geometries unexplored, while existing EM optimization workflows often depend on closed-source commercial solvers.
- **Method:** An open-source Python co-design framework maps an $N \times N$ binary matrix directly to a physical 3D copper-on-FR4 microstrip geometry, automatically assigns two excitation ports via 4-connectivity flood-fill clustering, and evaluates designs in openEMS FDTD using a two-tier (fast/accurate) simulation strategy with hash-based caching and a bootstrap ridge regression surrogate.
- **Results:** Across five single-objective optimizers (2.0–2.5 GHz, $N_{\text{pop}}=20$, $N_{\text{gen}}=45$), all algorithms achieved a 100% success rate ($S_{11,\min} \le -15\text{ dB}$), with Particle Swarm Optimization (PSO) reaching the deepest match at $-51.5\text{ dB}$ (mean $-38.6\text{ dB}$), followed by Differential Evolution (DE) at $-47.9\text{ dB}$ (mean $-36.8\text{ dB}$), while hash caching cut total simulation time by approximately 30%.
- **Significance:** Establishes a reproducible, open-source infrastructure for combinatorial RF co-design and computational EM benchmarking, supporting both single-objective and multi-objective (NSGA-II, NSGA-III, SPEA2, MOEA/D) Pareto exploration.

## Problem statement

Planar RF components such as microstrip resonators and integrated inductor networks suffer from severe bottlenecks in quality factor ($Q$) and physical footprint when constrained to conventional parameterized geometries (e.g., rectangular or octagonal spirals) [9]–[11]. Expanding the design space to an $N \times N$ discrete binary matrix unlocks $2^{N^2}$ possible topologies (e.g., $2^{1089}$ for $N = 33$), enabling non-intuitive structures that can simultaneously support broadband impedance matching and embedded physical-layer security features such as QR-code-like appearances or unclonable RF fingerprints [4]–[8].

However, existing binary-matrix approaches often treat the pixel grid as an abstract pattern decoupled from full-wave electromagnetic (EM) metrics, or rely on commercial, closed-source EM solvers that hinder reproducible benchmarking, custom caching, and extensible objective functions. Furthermore, arbitrary binary matrices frequently produce disconnected copper islands or invalid port geometries that break automated simulation pipelines unless handled with topology-aware port identification and graceful penalty mechanisms.

## Motivation

The proliferation of high-frequency wireless and IoT systems demands compact, high-performance planar inductors and multiband resonators [1]–[3], as well as hardware-embedded provenance and physical authentication mechanisms [4]–[8]. Because manual layout and commercial-tool-locked optimization cannot scale across a $2^{N^2}$ combinatorial space, an open-source, end-to-end co-design platform coupling discrete global optimizers with full-wave finite-difference time-domain (FDTD) simulation is needed to accelerate automated RF discovery and establish fair, reproducible benchmarks.

## Prior art

- **Parameterized planar inductors and shields:** Closed-form inductance modeling [9] and patterned ground or floating shields [10], [11] improve spiral inductor $Q$-factor and VCO figure of merit, but remain confined to canonical spiral topologies.
- **Chipless RFID / QR-code RF encoding:** Genetic-algorithm-optimized printed chipless-RFID tags with QR-code appearance [4], [5] and RF-DNA / physical-layer authentication [6]–[8] motivate linking planar geometry to unique EM signatures, though typically for tag identification rather than two-port resonator/inductor co-design.
- **Evolutionary and surrogate-assisted EM/antenna optimization:** Machine-learning- and surrogate-assisted evolutionary methods (including Bayesian neural networks and self-adaptive surrogates) have been applied to antenna design [12]–[14], ant colony optimization (ACO) [15], PSO for microstrip antennas [16], deep learning for antenna arrays [17], and EA/PSO/GA for ferrite, on-chip, DC, and spiral inductors [18]–[21]. Most rely on continuous parameterizations or commercial EM solvers.
- **Multi-objective evolutionary algorithms & open-source FDTD:** NSGA-II [22] and NSGA-III [23] provide standard Pareto-front solvers, while openEMS [24] provides a free, open-source equivalent-circuit FDTD engine that this work integrates into a unified Python optimization loop.

## Category of work

Primary: `optimization-algorithm`  
Secondary: `circuit-design`  
Note: Binary-matrix combinatorial optimization framework coupled with openEMS FDTD for planar microstrip resonator and inductor synthesis (new `{topic}-algorithm` tag: `optimization-algorithm`).

## Method / approach

The framework operates as a closed-loop three-phase pipeline (Fig. 1 and Fig. 2):

1. **Deterministic Matrix-to-Geometry Mapping:** A binary genome $M \in \{0, 1\}^{N \times N}$ is mapped deterministically via $F : \{0, 1\}^{N \times N} \to \mathbb{R}^3$ onto a physical microstrip layout on an FR4-like dielectric substrate ($\varepsilon_r \approx 4.3$, $\tan\delta \approx 0.02$, thickness $h = 0.8\text{--}1.6\text{ mm}$, $20 \times 20\text{ mm}$ grounded substrate, $15 \times 15\text{ mm}$ design footprint, $35\text{ }\mu\text{m}$ copper thickness). Discrete indices $(i, j)$ map to Cartesian coordinates $(x_j, y_i)$ with cell pitch $p = 1.0\text{ mm}$:
   $$x_j = x_0 + j \cdot p, \qquad y_i = y_0 - i \cdot p$$
2. **Topological Port Identification:** A 4-connectivity flood-fill algorithm scans the binary matrix to isolate contiguous copper clusters and automatically designates the two largest connected components as the primary (Port 1) and secondary (Port 2) $50\text{ }\Omega$ excitation ports. Invalid or disconnected topologies receive a soft penalty fitness of $-1 \times 10^9$ ("graceful degradation") to preserve population continuity.
3. **Two-Tier openEMS FDTD Evaluation & Caching:**
   - **Hash-based evaluation caching:** Deduplicates repeated binary matrices across generations (e.g., elite preservation), reducing total simulation time by $\sim 30\%$.
   - **Tier 1 (Fast Screening):** Reduced mesh density ($\sim 10\text{ cells}/\lambda$), $5{,}000$ timesteps, and MUR absorbing boundaries.
   - **Tier 2 (High-Accuracy Verification):** Triggered if $\min S_{11} \le -15\text{ dB}$; uses $\sim 20\text{ cells}/\lambda$, $50{,}000$ timesteps, and PML absorbing boundaries.
   - A bootstrap ridge regression surrogate model predicts performance from topological features to guide active learning.
4. **Spectral Metrics and Objectives:** Two-port S-parameters ($S_{11}, S_{22}, S_{21}, S_{12}$) are sampled over 201 frequency points and exported as Touchstone (`.s2p`) files. S-parameters are clipped at $\text{floor\_db} = -30\text{ dB}$ to stabilize the fitness landscape:
   $$\tilde{S}_{11} = \max(\text{floor\_db}, S_{11}(\text{dB}))$$
   - *Single-objective:* Scalarized formulations including `"broadband-match"` and `"optimal-peak"`.
   - *Multi-objective:* Three-dimensional objective vector optimizing impedance matching at both ports and 3-dB-bandwidth quality factor $Q$ at fundamental resonance $f_0$:
     $$\mathbf{f}(x) = \left(-\tilde{S}_{11}^{(P1)},\; -\tilde{S}_{11}^{(P2)},\; -Q\right)$$

## Experimental setup

- **EM Simulator:** openEMS FDTD [24] with Gaussian pulse excitation, $50\text{ }\Omega$ port reference impedance, 201-point broadband frequency sweep.
- **Geometry & Substrate:** $N \times N$ matrices from $21 \times 21$ to $33 \times 33$ ($2^{1089}$ topologies at $N=33$), cell pitch $p = 1.0\text{ mm}$, $15 \times 15\text{ mm}$ copper pattern ($35\text{ }\mu\text{m}$ thick) on $20 \times 20\text{ mm}$ FR4 substrate ($\varepsilon_r = 4.3$, $\tan\delta \approx 0.02$, $h = 0.8\text{--}1.6\text{ mm}$).
- **Frequency Bands:** Sub-GHz ISM and $2.0\text{--}2.5\text{ GHz}$ (benchmark results reported over $2.0\text{--}2.5\text{ GHz}$; $2.0\text{--}3.0\text{ GHz}$ noted in Section III-A evaluation).
- **Optimizers Benchmarked:** Single-objective: PSO, DE, GA, SA, BO (plus CMA-ES and ACO supported in the suite; CMA-ES appears in Fig. 3's top-5 plot). Multi-objective supported: NSGA-II, NSGA-III, SPEA2, MOEA/D.
- **Budget & Protocol:** Population size $N_{\text{pop}} = 20$, generations $N_{\text{gen}} = 45$, executed across multiple random seeds. Success is defined as achieving $\min S_{11} \le -15\text{ dB}$.

## Results summary

- **Single-objective broadband matching ($2.0\text{--}2.5\text{ GHz}$, Table II):** All five benchmarked algorithms (PSO, DE, GA, SA, BO) achieved a 100% success rate in finding at least one valid topology with $S_{11,\min} \le -15\text{ dB}$. Population-based metaheuristics outperformed trajectory/surrogate methods: PSO achieved the deepest resonance at $-51.5\text{ dB}$ (mean $-38.6\text{ dB}$, median $-41.8\text{ dB}$, std. dev. $13.2\text{ dB}$), DE reached $-47.9\text{ dB}$ (mean $-36.8\text{ dB}$, lowest metaheuristic std. dev. $6.4\text{ dB}$), SA reached $-47.9\text{ dB}$ (mean $-27.6\text{ dB}$), GA reached $-44.0\text{ dB}$ (mean $-27.3\text{ dB}$), and BO reached $-25.0\text{ dB}$ (mean $-21.3\text{ dB}$).
- **Evolved Topologies (Fig. 3):** The top 5 single-objective designs exhibit irregular, non-intuitive pixelated copper patterns with sharp resonances in the $2.0\text{--}2.5\text{ GHz}$ band: PSO ($-51.50\text{ dB}$ at $2.37\text{ GHz}$), DE ($-47.90\text{ dB}$ at $2.04\text{ GHz}$), SA ($-47.86\text{ dB}$ at $2.47\text{ GHz}$), GA ($-44.04\text{ dB}$ at $2.26\text{ GHz}$), and CMA-ES ($-31.52\text{ dB}$ at $2.11\text{ GHz}$).
- **Multi-objective / 3D Distribution (Fig. 4):** Comparing the top 10 designs per optimizer across $S_{11}$, $Q$, and frequency confirms that PSO and DE cluster tightly in high-performance deep-resonance regions, whereas BO remains confined to shallower $S_{11}$ ($\ge -25\text{ dB}$) and SA exhibits wider scatter.
- **Computational Efficiency:** Hash-based evaluation caching reduced total FDTD simulation time by approximately 30%.

## Contributions

1. An AI-assisted open-source Python infrastructure bridging $N \times N$ binary topology generation with openEMS FDTD electromagnetic simulations.
2. Automated, topology-aware port identification for irregular planar geometries using 4-connectivity flood-fill clustering.
3. Systematic benchmarking of discrete single- and multi-objective optimization methods (GA, PSO, DE, SA, BO, etc.) under fixed budgets and multiple seeds.
4. Efficiency heuristics including a two-tier (fast/accurate) FDTD simulation strategy, hash-based fitness caching, and graceful degradation penalties.

## Innovations

- **Analysis:** Combining 4-connectivity flood-fill port auto-assignment with a two-tier MUR/PML FDTD screening-and-verification pipeline directly inside an open-source Python/openEMS loop removes manual layout intervention and commercial solver lock-in for arbitrary pixelated 2-port RF structures.
- **Analysis:** Coupling hash-based matrix deduplication ($\sim 30\%$ runtime reduction) with a bootstrap ridge regression surrogate and Touchstone `.s2p` export creates a reusable benchmarking harness for combinatorial EM co-design.

## Limitations and future work

- **Topological fragmentation:** Structures that map identically on a coarse discrete pixel grid may splinter into disconnected copper "islands" under microscopic resolution or PCB fabrication tolerances.
- **Future work (author-stated):** Implement topological constraint operators directly inside genetic mutation/variation loops to enforce minimum trace widths and guarantee single connected graphs.
- **Analysis (missing experimental validation):** All reported results are from openEMS FDTD simulations; no fabricated PCB prototypes or VNA measurements are presented, and quantitative Pareto-front hypervolume/spacing metrics for NSGA-II/NSGA-III/SPEA2/MOEA/D are not tabulated.

## Research opportunity

1. **Gap from prior art:** Prior EA/PSO inductor optimizers [18]–[21] targeted parameterized spirals or commercial solvers, while QR/chipless-RFID works [4], [5] focused on single-port/tag radar cross-section rather than two-port resonator/inductor $S$-parameters and $Q$-factor.
2. **Gap from this paper:** The framework lacks fabrication-aware design rules (minimum trace/space, corner-touching pixel elimination), hardware VNA validation, and quantitative multi-objective Pareto-front tables (e.g., hypervolume across NSGA-II/III, SPEA2, MOEA/D) or sub-GHz ISM band results despite mentioning them in the abstract.
3. **Concrete opportunities:**
   - **Analysis (Connectivity & DRC-aware operators):** Replace unconstrained bit-flip mutations with morphological closing/bridging or spanning-tree repair operators to eliminate diagonal pixel pinches and isolated islands before FDTD evaluation.
   - **Analysis (Silicon / PCB hardware correlation):** Fabricate the top PSO/DE $2.0\text{--}2.5\text{ GHz}$ designs on $0.8\text{--}1.6\text{ mm}$ FR4 (or Rogers substrate) and compare VNA-measured `.s2p` curves against openEMS Tier-2 predictions.
   - **Analysis (On-chip IC stackup extension):** Port the deterministic matrix-to-openEMS mapper to multi-layer IC BEOL stackups (e.g., IHP SG13G2) with via-stitching matrices to explore pixelated on-chip inductors and transformers.
   - **Analysis (Surrogate-accelerated multi-objective benchmark):** Publish quantitative Pareto-front metrics (hypervolume, IGD) comparing NSGA-II, NSGA-III, SPEA2, and MOEA/D with and without the bootstrap ridge regression surrogate.

## Pros and cons

### Pros

- **Open-source, reproducible stack:** Built entirely on Python and openEMS FDTD with Touchstone (`.s2p`) export, avoiding commercial EM tool lock-in and enabling transparent benchmarking.
- **Practical engineering heuristics:** Two-tier FDTD screening (5k MUR $\to$ 50k PML), hash caching ($\sim 30\%$ speedup), and soft penalty degradation ($-10^9$) make discrete combinatorial EM search tractable.
- **Consistent multi-seed benchmarking:** Table II reports best, mean, standard deviation, median, and success rate across five distinct optimizer families under a fixed $20 \times 45$ budget.

### Cons

- **Simulation-only validation:** No fabricated prototypes or VNA measurements are provided to verify whether corner-touching pixels or FR4 dielectric tolerances ($\tan\delta \approx 0.02$) degrade the $-51.5\text{ dB}$ resonance in hardware.
- **Analysis (Inconsistency between text and figures/tables):** Section IV-A benchmarks PSO, DE, GA, SA, and BO (Table II), whereas Fig. 3 displays CMA-ES ($-31.52\text{ dB}$) instead of BO ($-25.0\text{ dB}$) without explaining the swap; additionally, the abstract highlights sub-GHz ISM results, but Section IV only reports $2.0\text{--}2.5\text{ GHz}$ data.
- **Analysis (No multi-objective quantitative table):** Although NSGA-II, NSGA-III, SPEA2, and MOEA/D are described in Sections II–IV, Section IV-B only plots top-10 single-objective runs in 3D (Fig. 4) without reporting multi-objective Pareto metrics or wall-clock runtimes.
- **Analysis (No public repository URL):** Despite claiming an open-source Python pipeline, no GitHub/code URL is provided in the paper.

## Benchmarks and tables

### Table I: CORE ELECTROMAGNETIC AND OPTIMIZATION CONFIGURATION PARAMETERS

Source page 2.  
Data: [CSV](./tables/table_i.csv) | [PNG](./tables/table_i.png)  
Configuration parameters for the FR4 substrate, binary matrix geometry, openEMS two-tier FDTD solver, and evolutionary optimizer budget.

| Symbol / Parameter | Description | Example Value |
|---|---|---|
| $\varepsilon_r$ | Substrate relative permittivity | 4.3 (FR4-like) |
| $h$ | Substrate thickness | 0.8–1.6 mm |
| $p$ | Matrix cell pitch | 1.0 mm |
| $N \times N$ | Design matrix dimensions | 21 × 21 to 33 × 33 |
| $f_{\min}, f_{\max}$ | Frequency range (optimization) | 2.0–2.5 GHz |
| $Z_0$ | Port reference impedance | 50 Ω |
| Excitation | FDTD stimulus type | Gaussian Pulse |
| $nr_{\text{ts}}$ (F / A) | Timesteps (Fast / Accurate) | 5,000 / 50,000 |
| Mesh (F / A) | Density (Fast / Accurate) | 10 / 20 cells/$\lambda$ |
| Boundary (F / A) | Absorbing type (Fast / Accurate) | MUR / PML |
| Two-tier threshold | Rerun with accurate sim if $\min S_{11} \le$ (dB) | −15 |
| floor\_db | S-parameter clipping floor | −30 dB |
| $N_{\text{pop}}, N_{\text{gen}}$ | Population / generation count | 20, 45 |

### Table II: SINGLE-OBJECTIVE ALGORITHM PERFORMANCE COMPARISON

Source page 4.  
Data: [CSV](./tables/table_ii.csv) | [PNG](./tables/table_ii.png)  
Multi-seed single-objective broadband matching ($2.0\text{--}2.5\text{ GHz}$) performance comparison across five optimization algorithms.

| Algorithm | Best $S_{11,\min}$ (dB) | Mean Best $S_{11,\min}$ (dB) | Std. Dev. (dB) | Median $S_{11,\min}$ (dB) | Success Rate (%) |
|---|---|---|---|---|---|
| PSO | −51.5 | −38.6 | 13.2 | −41.8 | 100 |
| DE | −47.9 | −36.8 | 6.4 | −34.3 | 100 |
| GA | −44.0 | −27.3 | 10.3 | −22.8 | 100 |
| SA | −47.9 | −27.6 | 13.2 | −29.1 | 100 |
| BO | −25.0 | −21.3 | 3.6 | −22.8 | 100 |

## Figures

### Figure 1: System architecture showing the closed-loop workflow from binary genome generation to deterministic mapping and two-tier FDTD evaluation.

![Figure 1](./figures/figure_01.png)

*Page 2. Interpretation: Three-phase closed-loop co-design pipeline linking candidate generation (single/multi-objective optimizers and surrogate active learning), deterministic $N \times N$ matrix-to-openEMS evaluation with hash caching, and S-parameter/$Q$-factor fitness feedback.*

### Figure 2: Visualization of the closed-loop optimization architecture, illustrating the integration of discrete binary genome generation, deterministic microstrip mapping, two-tier FDTD electromagnetic evaluation, and continuous fitness feedback.

![Figure 2](./figures/figure_02.png)

*Page 3. Interpretation: Detailed operational view of the optimization loop highlighting 4-connectivity topological port identification, the Tier-1 fast screening ($S_{11} \le -15\text{ dB}$ gate) vs. penalty fallback, and Tier-2 high-accuracy verification.*

### Figure 3: Visual representation of the top 5 single-objective optimization results (broadband 2.0–2.5 GHz), showcasing the evolved inductor topologies alongside their corresponding S11 spectral response.

![Figure 3](./figures/figure_03.png)

*Page 4. Interpretation: Top 5 evolved pixelated copper topologies (blue = feed-connected, black = copper, red/green = Ports 1/2) and their broadband $S_{11}$ curves for PSO ($-51.50\text{ dB}$ at $2.37\text{ GHz}$), DE ($-47.90\text{ dB}$ at $2.04\text{ GHz}$), SA ($-47.86\text{ dB}$ at $2.47\text{ GHz}$), GA ($-44.04\text{ dB}$ at $2.26\text{ GHz}$), and CMA-ES ($-31.52\text{ dB}$ at $2.11\text{ GHz}$).*

### Figure 4: 3D distribution of top 10 designs for each optimizer (PSO, DE, GA, SA, BO) across S11, Q, and frequency, illustrating comparative peak performance and search stability.

![Figure 4](./figures/figure_04.png)

*Page 4. Interpretation: 3D scatter plot of the top 10 designs per optimizer across $\min S_{11}$ (dB), quality factor $Q$, and resonant frequency (GHz), showing PSO and DE achieving the deepest matches while BO clusters near $-15$ to $-25\text{ dB}$.*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported (described as open-source Python pipeline using openEMS, no URL given) |
| Data | Not reported (exports `.s2p` Touchstone files locally) |
| Supplement | Not reported |

## References

1. T. Chen, W. Huang et al., "Automated Synthesis of On-Chip Lumped-Element RF Low-Pass Filters: From Classical to Quasi-Reflectionless and Flat-Group-Delay Designs," IEEE Transactions on Microwave Theory and Techniques, pp. 1–14, 2026 DOI: [10.1109/tmtt.2026.3660967](https://doi.org/10.1109/tmtt.2026.3660967) `[resolved]`
2. Y. He, X. Chen, and G. Fu, "Design of Ultra-Wideband Reconfigurable Microwave Phase Shifter," in 2022 International Conference on Microwave and Millimeter Wave Technology (ICMMT), 2022, pp. 1–3 DOI: [10.1109/icmmt55580.2022.10022063](https://doi.org/10.1109/icmmt55580.2022.10022063) `[resolved]`
3. N. Vitee, H. Ramiah et al., "A 3.15-mW +16.0-dBm IIP3 22-dB CG Inductively Source Degenerated Balun-LNA Mixer With Integrated Transformer-Based Gate Inductor and IM2 Injection Technique," IEEE Transactions on Very Large Scale Integration (VLSI) Systems, vol. 28, no. 3, pp. 700–713, 2020 DOI: [10.1109/tvlsi.2019.2950961](https://doi.org/10.1109/tvlsi.2019.2950961) `[resolved]`
4. X. Wang, Y. Tao et al., "Design of High-Data-Density Chipless RFID Tag Embedded in QR Code," IEEE Transactions on Antennas and Propagation, vol. 70, no. 3, pp. 2189–2198, 2022 DOI: [10.1109/tap.2021.3111335](https://doi.org/10.1109/tap.2021.3111335) `[resolved]`
5. D. Betancourt, M. Barahona et al., "Design of Printed Chipless-RFID Tags With QR-Code Appearance Based on Genetic Algorithm," IEEE Transactions on Antennas and Propagation, vol. 65, no. 5, pp. 2190–2195, 2017 DOI: [10.1109/tap.2017.2684193](https://doi.org/10.1109/tap.2017.2684193) `[resolved]`
6. D. R. Reising, M. A. Temple, and J. A. Jackson, "Authorized and Rogue Device Discrimination Using Dimensionally Reduced RF-DNA Fingerprints," IEEE Transactions on Information Forensics and Security, vol. 10, no. 6, pp. 1180–1192, 2015 DOI: [10.1109/tifs.2015.2400426](https://doi.org/10.1109/tifs.2015.2400426) `[resolved]`
7. S. Tomasin, H. Zhang et al., "Challenge-Response Physical Layer Authentication over Partially Controllable Channels," IEEE Communications Magazine, vol. 60, no. 12, pp. 138–144, 2022 DOI: [10.1109/mcom.001.2200339](https://doi.org/10.1109/mcom.001.2200339) `[resolved]`
8. W. E. Cobb, E. D. Laspe et al., "Intrinsic Physical-Layer Authentication of Integrated Circuits," IEEE Transactions on Information Forensics and Security, vol. 7, no. 1, pp. 14–24, 2012 DOI: not found `[error]`
9. S. Jenei, B. Nauwelaers, and S. Decoutere, "Physics-based closed-form inductance expression for compact modeling of integrated spiral inductors," IEEE Journal of Solid-State Circuits, vol. 37, no. 1, pp. 77–80, 2002 DOI: [10.1109/4.974547](https://doi.org/10.1109/4.974547) `[resolved]`
10. C. Yue and S. Wong, "On-chip spiral inductors with patterned ground shields for Si-based RF ICs," IEEE Journal of Solid-State Circuits, vol. 33, no. 5, pp. 743–752, 1998 DOI: [10.1109/4.668989](https://doi.org/10.1109/4.668989) `[resolved]`
11. C.-C. Lim, H. Ramiah et al., "A high-Q spiral inductor with dual-layer patterned floating shield in a class-B VCO achieving a 190.5-dBc/Hz FoM," in 2016 IEEE International Symposium on Circuits and Systems (ISCAS), 2016, pp. 2759–2762 DOI: not found `[error]`
12. B. Liu, H. Aliakbarian et al., "An Efficient Method for Antenna Design Optimization Based on Evolutionary Computation and Machine Learning Techniques," IEEE Transactions on Antennas and Propagation, vol. 62, no. 1, pp. 7–18, 2014 DOI: [10.1109/tap.2013.2283605](https://doi.org/10.1109/tap.2013.2283605) `[resolved]`
13. Y. Liu, B. Liu et al., "An Efficient Method for Antenna Design Based on a Self-Adaptive Bayesian Neural Network-Assisted Global Optimization Technique," IEEE Transactions on Antennas and Propagation, vol. 70, no. 12, pp. 11375–11388, 2022 DOI: [10.1109/tap.2022.3211732](https://doi.org/10.1109/tap.2022.3211732) `[resolved]`
14. B. Liu, M. O. Akinsolu et al., "An Efficient Method for Complex Antenna Design Based on a Self Adaptive Surrogate Model-Assisted Optimization Technique," IEEE Transactions on Antennas and Propagation, vol. 69, no. 4, pp. 2302–2315, 2021 DOI: [10.1109/tap.2021.3051034](https://doi.org/10.1109/tap.2021.3051034) `[resolved]`
15. P. Rocca, L. Manica, and A. Massa, "An Improved Excitation Matching Method Based on an Ant Colony Optimization for Suboptimal-Free Clustering in Sum-Difference Compromise Synthesis," IEEE Transactions on Antennas and Propagation, vol. 57, no. 8, pp. 2297–2306, 2009 DOI: [10.1109/tap.2009.2024489](https://doi.org/10.1109/tap.2009.2024489) `[resolved]`
16. A. A. Minasian and T. S. Bird, "Particle Swarm Optimization of Microstrip Antennas for Wireless Communication Systems," IEEE Transactions on Antennas and Propagation, vol. 61, no. 12, pp. 6214–6217, 2013 DOI: not found `[error]`
17. D. Lin Yi Lu, L. Maman et al., "Optimization of Antenna Array Configurations Using Deep Learning," IEEE Open Journal of Antennas and Propagation, vol. 6, no. 5, pp. 1367–1374, 2025 DOI: not found `[error]`
18. K. Stoyka, G. Di Capua et al., "Identification of ferrite core inductors parameters by evolutionary algorithms," in 2015 IEEE 13th International Conference on Industrial Informatics (INDIN), 2015, pp. 1648–1653 DOI: not found `[error]`
19. S. K. Mandal, A. Goyel, and A. Gupta, "Swarm optimization based on-chip inductor optimization," in 2009 4th International Conference on Computers and Devices for Communication (CODEC), 2009, pp. 1–4 DOI: not found `[unresolved]`
20. X. Shen, J. Kong et al., "Multi-Objective Optimal Design of a DC Inductor Using Particle Swarm Optimization Techniques," in 2024 IEEE Design Methodologies Conference (DMC), 2024, pp. 1–6 DOI: [10.1109/dmc62632.2024.10812124](https://doi.org/10.1109/dmc62632.2024.10812124) `[resolved]`
21. T. Wang, Y. Wang, and K. Chen, "A global genetic algorithm based optimization technique for spiral inductor on silicon design," in Fifth World Congress on Intelligent Control and Automation (IEEE Cat. No.04EX788), vol. 3, 2004 DOI: [10.1109/wcica.2004.1341954](https://doi.org/10.1109/wcica.2004.1341954) `[resolved]`
22. K. Deb, A. Pratap et al., "A fast and elitist multiobjective genetic algorithm: NSGA-II," IEEE Transactions on Evolutionary Computation, vol. 6, no. 2, pp. 182–197, 2002 DOI: [10.1109/4235.996017](https://doi.org/10.1109/4235.996017) `[resolved]`
23. K. Deb and H. Jain, "An Evolutionary Many-Objective Optimization Algorithm Using Reference-Point-Based Nondominated Sorting Approach, Part I: Solving Problems With Box Constraints," IEEE Transactions on Evolutionary Computation, vol. 18, no. 4, pp. 577–601, 2014 DOI: not found `[error]`
24. T. Liebig, A. Rennings et al., "openEMS – a free and open source equivalent-circuit (EC) FDTD simulation platform supporting cylindrical coordinates suitable for the analysis of traveling wave MRI applications," International Journal of Numerical Modelling: Electronic Networks, Devices and Fields, vol. 26, no. 6, pp. 680–696, 2013 DOI: not found `[error]`
25. Eberhart and Y. Shi, "Particle swarm optimization: developments, applications and resources," in Proceedings of the 2001 Congress on Evolutionary Computation (IEEE Cat. No.01TH8546), vol. 1, 2001, pp. 81–86 vol. 1 DOI: not found `[error]`
## Extraction notes

- Pass 0: scaffold; extract figures/tables; `audit_manifest.json` generated; `verify_caption_crops.py` exited 0.
- Pass 1: initial draft (UTF-8) with all 19 sections, `optimization-algorithm` added as `{topic}-algorithm` category tag.

### Pass 2 audit log:

- Page 1: Verified title, all 6 authors with superscripts and corresponding-author emails, affiliations (SJTU and University of Malaya), venue (2026 IEEE 8th AICAS, pp. 141–145, DOI `10.1109/AICAS69579.2026.11761578`), full Abstract, Index Terms, and Section I (Introduction) including all 4 stated contributions.
- Page 2: Verified Fig. 1 caption and placement; verified Table I (all 13 parameter rows and values); verified Section II-A–D equations ($F: \{0,1\}^{N \times N} \to \mathbb{R}^3$, $x_j = x_0 + j \cdot p$, $y_i = y_0 - i \cdot p$, $\tilde{S}_{11} = \max(\text{floor\_db}, S_{11}(\text{dB}))$, $\mathbf{f}(x) = (-\tilde{S}_{11}^{(P1)}, -\tilde{S}_{11}^{(P2)}, -Q)$), substrate specs ($\varepsilon_r \approx 4.3$, $\tan\delta \approx 0.02$, $35\text{ }\mu\text{m}$ copper, $15 \times 15\text{ mm}$ footprint on $20 \times 20\text{ mm}$ substrate), 4-connectivity port clustering, and penalty $-1 \times 10^9$.
- Page 3: Verified Fig. 2 caption and placement; verified Section III-A/B search space ($2^{1089}$ for $N=33$), optimizers (GA, PSO, DE, CMA-ES, SA, BO, ACO; NSGA-II, NSGA-III, SPEA2, MOEA/D), bootstrap ridge regression surrogate, and Section IV-A/B results ($\sim 30\%$ caching speedup, PSO $-51.5\text{ dB}$).
- Page 4: Verified Table II (all 5 algorithms and 5 metric columns); verified Fig. 3 and Fig. 4 captions and placements; verified Section IV-C (topological fragmentation limitation and future constraint operators) and Section V (Conclusion).
- Page 5: Verified all 25 bibliography entries (`[1]`–`[25]`) against `## References` count.

### Pass 3 accuracy audit:

- Verified: All 6 author names, affiliations, venue, year (2026), pages (141–145), and paper DOI (`10.1109/AICAS69579.2026.11761578`) match Page 1 exactly.
- Verified: Table I (13 data rows) and Table II (5 data rows, all numeric cells including negative signs, decimals, and 100% success rates) match `table_i.png`, `table_ii.png`, and `verify_table_extraction.py` output (`Table I: ok 34/40`, `Table II: ok 36/36`).
- Verified: All 4 figure PNGs (`figure_01.png`–`figure_04.png`) opened visually and confirmed to show complete artwork and full `Fig. N.` captions with no neighbor bleed or flush edges.
- Corrected: Noted in Cons that Fig. 3 plots CMA-ES ($-31.52\text{ dB}$) as the 5th top single-objective design whereas Table II benchmarks BO ($-25.0\text{ dB}$) instead of CMA-ES.

### Pass 3: Figure selection

- Fig. 1: `c_column_raster` — complete system architecture diagram and caption in left column.
- Fig. 2: `c_column_raster` — complete closed-loop optimization diagram and caption in left column.
- Fig. 3: `f_near_caption_full_drawing` — full-width 5-panel topology and $S_{11}$ response plots with full caption.
- Fig. 4: `z_manual` — manual_clip with white-pad 12 excluding Fig. 3 caption bleed at top edge.
