<!-- Page 1 -->

2026 IEEE 8th International Conference on Artificial Intelligence Circuits and Systems (AICAS)

# A Binary Matrix Optimization Framework for the

# Automated Design of Broadband Microstrip

# Resonators

Fu Qi Chua1,2,†, Chao Wang1,†, Jinghua Zhang1, Kian Kit Cheah1,2, Harikrishnan Ramiah2,‡, and Yongfu Li1,‡

1. School of Integrated Circuits, Shanghai Jiao Tong University, Shanghai, China.

2. Department of Electrical Engineering, University of Malaya, Malaysia.

2026 IEEE 8th International Conference on Artificial Intelligence Circuits and Systems (AICAS) | 979-8-3195-4305-9/26/$31.00 ©2026 IEEE | DOI: 10.1109/AICAS69579.2026.11761578

Abstract—The design of high-frequency inductor networks and resonant microstrip structures traditionally relies on parameterized canonical shapes, restricting the design space and excluding non-intuitive topologies capable of improved electromagnetic (EM) performance. This paper proposes an end-to-end framework that treats the design space as an N × N discrete binary matrix, where each pixel determines the presence of copper and directly maps to a physical microstrip geometry. The framework includes a tightly coupled software pipeline that deterministically constructs openEMS finite-difference time-domain (FDTD) models from matrix candidates, identifies valid dual-port topologies, and evaluates broadband S-parameters (S11, S21) alongside resonant Q-factors using an efficient two-tier simulation strategy. By integrating AIdriven optimization strategies, including evolutionary algorithms, swarm intelligence, Bayesian optimization, and surrogate-assisted active learning, the framework autonomously explores the combinatorial binary design space and synthesizes multiband components across the sub-GHz ISM and 2.0–2.5 GHz bands. Focusing on the sub-GHz ISM and 2.0–2.5 GHz bands, the experiments demonstrate the automated discovery of optimized structures with strong impedance matching and high Qfactors that span the Pareto front of competing objectives. Ultimately, this architecture establishes a reproducible, opensource infrastructure for automated combinatorial RF co-design and computational electromagnetic optimization.

Index Terms—binary matrix optimization, inductor design, resonator design, FDTD simulation, evolutionary algorithms, openEMS, planar geometry

I. INTRODUCTION

The proliferation of high-frequency wireless systems has made integrated, high-performance inductor networks and RF components a critical requirement [1]–[3]. Furthermore, as IoT and physical layer security become increasingly important, integrating RF performance with encoding mechanisms such as QR codes and RF fingerprints offers a compelling approach for IP protection and physical authentication [4]–[8]. However, planar RF components face severe bottlenecks in Q-factor and size when restricted to traditional parameterized geometries [9]–[11]. While discrete binary matrices offer expansive design

This work is supported in part by the National Natural Science Foundation of China under Grants No. 62350610271 and 62434006; in part by the Explorers Program of Shanghai (Basic Research Funding) under Grant No. 24TS140020; in part by the CREST Program, T06-2023 (PV014-2025) and in part by the Partnership Grant under Grant MG022-2025. The corresponding authors are Harikrishnan Ramiah (hrkhari@um.edu.my), and Yongfu Li (yongfu.li@sjtu.edu.cn).

979-8-3195-4305-9/26/$31.00 ©2026 IEEE 141

spaces, they are often treated as simple grids decoupled from the physical electromagnetic (EM) response, creating a gap where the high-dimensional combinatorial potential is not intrinsically linked to RF metrics.

Exploring this massive search space requires robust optimization tools. Various evolutionary, swarm, and machine learning algorithms have been successfully applied to EM and antenna design [12]–[17], as well as specific inductor optimization tasks [18]–[21]. However, current algorithms for EM design are often tethered to commercial, closed-source solvers that limit experimentation. A transparent platform coupling powerful single- and multi-objective optimizers (such as NSGA-II [22] and NSGA-III [23]) with an open-source EM engine [24] is needed to facilitate efficient caching and extensible objective functions.

This paper proposes an AI-assisted end-to-end co-design framework that maps discrete binary matrices to twoport microstrip resonator geometries within an open-source ecosystem. In this framework, AI-driven optimizers directly manipulate an N×N binary matrix, where each pixel defines the presence or absence of copper. By combining evolutionary, swarm-based, Bayesian, and surrogate-assisted optimization with FDTD electromagnetic evaluation, the proposed method automatically discovers non-intuitive resonator and inductor topologies for broadband matching and high-Q objectives.

Ultimately, we present a complete AI-assisted opensource Python pipeline that deterministically maps binary matrices into openEMS FDTD models using topologyaware port identification and intelligent optimization feedback. Our main contributions include: (1) an AI-assisted infrastructure bridging binary topology generation with openEMS simulations; (2) automated port identification for irregular geometries; (3) systematic benchmarking of discrete optimization methods; and (4) efficiency heuristics such as multi-tier simulation and fitness caching.

II. SYSTEM ARCHITECTURE

A. End-to-End Framework and Co-Design Flow

The proposed co-design architecture, illustrated in Fig. 1, treats an N × N binary matrix as a structural genome that is systematically translated into a physical microstrip geometry. This geometry undergoes comprehensive characterization using the openEMS FDTD engine [24], where differential

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:10:31 UTC from IEEE Xplore.  Restrictions apply.

---

<!-- Page 2 -->

Fig. 1. System architecture showing the closed-loop workflow from binary genome generation to deterministic mapping and two-tier FDTD evaluation.

two-port excitation yields the full scattering matrix (S), including reflection (S11, S22) and transmission (S21, S12) characteristics across sub-GHz ISM and 2.0–2.5 GHz spectra. To maintain a balance between search breadth and simulation accuracy, the workflow employs a two-tier evaluation strategy: a high-throughput ”fast” preset for population screening and a high-accuracy ”verification” preset for final validation of promising candidates. These evaluations provide the fitness landscape for a diverse suite of single- and multiobjective evolutionary heuristics, which explicitly derive Pareto-optimal fronts to reveal trade-offs between competing RF requirements. The framework is further augmented by hash-based caching and surrogate-assisted active learning modules that prioritize the most informative regions of the 2N2 design space.

B. Deterministic Matrix-to-Geometry Mapping

Physical component synthesis is governed by a deterministic mapping function F : {0, 1}N×N →R3 that transforms the abstract binary genome into a three-dimensional electromagnetic model. Each module Mi,j within the matrix is interpreted as a spatial occupancy variable, where unit values dictate the presence of a square copper pixel on the top layer, whereas zeros denote the underlying FR4 dielectric (εr ≈ 4.3, tan δ ≈0.02, thickness h). Discrete indices (i, j) are translated into physical Cartesian coordinates (xj, yi) relative to a global origin (x0, y0) through the relation xj = x0 + j · p and yi = y0 −i · p, where p represents the cell pitch. The resulting planar topology is typically constructed with a standard copper thickness of 35 µm and occupies a 15×15 mm design footprint on a 20 × 20 mm grounded substrate. This rigorous construction ensures that each of the 2N 2 possible configurations yields a unique and reproducible RF signature, establishing a foundation for hardware-embedded provenance and ”unclonable” electromagnetic identity.

C. Adaptive Port Identification and Multi-Tier Simulation

To accommodate highly irregular topologies, the framework utilizes an automated port identification routine built on topological connectivity kernels. A 4-connectivity floodfill algorithm evaluates spatial occupancy to identify isolated copper clusters, automatically designating the two largest contiguous components as the primary and

TABLE I CORE ELECTROMAGNETIC AND OPTIMIZATION CONFIGURATION PARAMETERS

Symbol / Parameter Description Example Value

εr Substrate relative permittivity 4.3 (FR4-like) h Substrate thickness 0.8–1.6 mm p Matrix cell pitch 1.0 mm N × N Design matrix dimensions 21 × 21 to 33 × 33 fmin, fmax Frequency range (optimization) 2.0–2.5 GHz

Z0 Port reference impedance 50 Ω Excitation FDTD stimulus type Gaussian Pulse nrts (F / A) Timesteps (Fast / Accurate) 5,000 / 50,000 Mesh (F / A) Density (Fast / Accurate) 10 / 20 cells/λ Boundary (F / A) Absorbing type (Fast / Accurate) MUR / PML

Two-tier threshold Rerun with accurate sim if min S11 ≤(dB) −15

floor db S-parameter clipping floor −30 dB Npop, Ngen Population / generation count 20, 45

secondary excitation ports. This adaptive routing enables the exploration of non-standard geometries without manual layout intervention. Efficiency is maintained via a two-tier simulation strategy: candidates are initially screened using a “fast” FDTD preset with a reduced mesh density (∼10 cells/λ) and 5,000 timesteps. Promising designs surpassing a return loss threshold (e.g., S11 ≤−15 dB) are promoted to a highfidelity stage employing ∼20 cells/λ and 50,000 timesteps for final verification. To ensure robustness, invalid designs or numerical failures are mapped to a soft penalty fitness (e.g., −1 × 109) via graceful degradation.

D. Spectral Metrics and Optimization Objectives

Performance metrics are sampled from simulated twoport S-parameters over a broadband sweep (typically 201 frequency points). For single-objective optimization, we utilize scalarized formulations like “broadband-match” for uniform matching and “optimal-peak” for resonance depth. To stabilize the fitness landscape, a clipping floor is applied: ˜S11 = max(floor db, S11(dB)), where floor db is typically −30 dB. For multi-objective search, the system returns a vector f(x) = (−˜S(P 1) 11 , −˜S(P 2) 11 , −Q), where quality factors (Q) are extracted via the 3 dB bandwidth method at the fundamental resonance f0. This enables the explicit exploration of Paretooptimal trade-offs between impedance matching at both ports and resonant selectivity. All resulting performance data are exported as industrially-compatible Touchstone (.s2p) files for independent RF validation.

III. EVOLUTIONARY OPTIMIZATION AND BENCHMARKING PROTOCOL

A. Search Space and Constraints

The optimization operates over a discrete {0, 1}N×N

binary design space (21089 topologies for N = 33), where pixels map directly to copper traces on a 15 ×

142 Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:10:31 UTC from IEEE Xplore.  Restrictions apply.

![System architecture showing the closed-loop workflow from binary genome generation to deterministic mapping and two-tier FDTD evaluation.](./figures/figure_01.png)

---

<!-- Page 3 -->

Fig. 2. Visualization of the closed-loop optimization architecture, illustrating the integration of discrete binary genome generation, deterministic microstrip mapping, two-tier FDTD electromagnetic evaluation, and continuous fitness feedback.

15 mm FR4 substrate. Unlike continuous RF design [12]–[14], this pixelated formulation necessitates global combinatorial heuristics capable of handling non-linear topological mutations. As depicted in Fig. 1 and Fig. 2, each binary matrix B is deterministically extruded into a microstrip geometry. A 4-connectivity flood-fill algorithm isolates contiguous copper clusters, automatically assigning the two largest regions as excitation ports (Fig. 2(c)). This autonomously establishes consistent boundaries for FDTD S-parameter extraction without manual layout intervention. Performance is evaluated via openEMS [24] (2.0– 3.0 GHz). To ensure search stability, invalid topologies (e.g., disconnected port structures or non-converging simulations) receive a heavy scalar penalty (e.g., −1×109). This “graceful degradation” preserves population continuity across nonrealizable regions while guiding the solvers toward practical, high-performance designs.

B. Optimization Algorithms

The pipeline implements a comprehensive suite of optimization algorithms operating directly over the discrete binary space, including GA [21], PSO [16], [25], DE, CMA- ES, SA, BO, and ACO [15] for single-objective tasks. These algorithms use scalar objectives such as “broadband-match” and “optimal-peak”, as described in Section II-D. For multiobjective optimization, the framework supports NSGA-II [22], NSGA-III [23], SPEA2, and MOEA/D to optimize a threedimensional vector f(x) = (−˜S(P 1) 11 , −˜S(P 2) 11 , −Q), enabling explicit exploration of trade-offs between impedance matching at both ports and resonant selectivity. All algorithms share infrastructure for efficiency and reproducibility. Fitness evaluations are cached per matrix to avoid redundant simulations, while a bootstrap ridge regression surrogate model predicts performance using topological features. Population-based methods (GA, PSO, DE, etc.) maintain diversity through recombination, while trajectorybased methods (SA, BO, ACO) guide exploration via acquisition functions. Experiments use consistent budgets and multiple seeds to ensure statistical significance.

IV. EXPERIMENTAL RESULTS AND ILLUSTRATIVE DESIGNS

A. Single-Objective Optimization Results

We evaluated five single-objective algorithms (GA, PSO, DE, SA, BO) using a broadband matching objective over the 2.0–2.5 GHz spectrum. Each algorithm was configured with a population size of 20, evolved over 45 generations, and executed across multiple random seeds to capture stochastic variability and ensure statistical significance. Table II summarizes the performance statistics, including success rates (defined as the percentage of runs achieving a minimum S11 ≤−15 dB). The integration of hash-based evaluation caching provided substantial computational savings. By deduplicating redundant FDTD simulations during cross-generational operations like elite preservation, total simulation time was reduced by approximately 30%, ensuring unbiased comparisons under a fixed budget. As shown in Table II, population-based metaheuristics (PSO, DE, GA) consistently outperformed trajectory- and surrogate-based methods (SA, BO) in discovering deep resonances within the target bandwidth. Notably, PSO achieved the deepest broadband impedance match at −51.5 dB, while all evaluated algorithms achieved a 100% success rate in identifying at least one valid inductor network topology satisfying the −15 dB baseline. The evolved topologies for the top 5 single-objective designs (Fig. 3) reveal irregular, non-intuitive patterns discovered by the framework. These designs (PSO and DE) achieve exceptional resonance depth, such as Design 1 reaching a peak S11 of −51.5 dB. The correlation between these binary masks and their spectral signatures demonstrates the effectiveness of the combinatorial approach in identifying high-performance RF structures.

B. Multi-Objective Optimization Results

When executing multi-objective evolutionary algorithms such as NSGA-II [22], NSGA-III [23], SPEA2, and MOEA/D, the search population evolves toward a Pareto-optimal front that represents the best available trade-offs between conflicting performance criteria. For the inductor network synthesis task, we utilize a three-dimensional objective vector f(x) = (−˜S(P 1) 11 , −˜S(P 2) 11 , −Q), where ˜S(P 1) 11 and ˜S(P 2) 11 denote the clipped broadband matching (dB) at Port 1 and Port 2, respectively, and Q represents the quality factor extracted from the fundamental resonance f0. To rigorously compare the performance of different optimization heuristics, we benchmark the top 10 S11 matching results for each evaluated optimizer (PSO, DE, GA, SA, BO). As illustrated in the three-dimensional distribution in Fig. 4, the population-based algorithms (PSO, DE) demonstrate both extreme peak performance and high search consistency, successfully identifying deep resonant clusters within the combinatorial search space. The integration of deterministic port identification and automated result archiving ensures that the discovery of non-intuitive, high-performance

143 Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:10:31 UTC from IEEE Xplore.  Restrictions apply.

![Visualization of the closed-loop optimization architecture, illustrating the integration of discrete binary genome generation, deterministic microstrip mapping, two-tier FDTD electromagnetic evaluation, and continuous fitness feedback.](./figures/figure_02.png)

---

<!-- Page 4 -->

TABLE II SINGLE-OBJECTIVE ALGORITHM PERFORMANCE COMPARISON

Algorithm Best S11,min (dB) Mean Best S11,min (dB) Std. Dev. (dB) Median S11,min (dB) Success Rate (%)

PSO −51.5 −38.6 13.2 −41.8 100 DE −47.9 −36.8 6.4 −34.3 100 GA −44.0 −27.3 10.3 −22.8 100 SA −47.9 −27.6 13.2 −29.1 100 BO −25.0 −21.3 3.6 −22.8 100

Fig. 4. 3D distribution of top 10 designs for each optimizer (PSO, DE, GA, SA, BO) across S11, Q, and frequency, illustrating comparative peak performance and search stability.

inductor networks remains computationally efficient across the benchmarking suite.

C. Comparative Analysis and Discussion The experimental results validate the efficacy of discrete binary matrix optimization for RF component design. Swarm

and evolutionary algorithms (PSO, DE, GA) navigated the 2N 2

combinatorial landscape very effectively, discovering irregular copper geometries with exceptionally deep broadband S11 levels (< −50 dB) that exceed simplistic configurations. Furthermore, the 100% success rate of achieving S11 ≤ −15 dB across all tested algorithms highlights the robustness of the topology-aware port placement and graceful degradation mechanisms. Despite these successes, topological fragmentation remains a challenge: structures that map identically under a coarse grid might splinter into disconnected “islands” under microscopic resolution or fabrication tolerances. Future updates could implement topological constraint operators directly into the genetic mutation loops to maintain minimum trace widths and ensure single connected graphs.

V. CONCLUSION

This paper presents the architecture of an open-source framework for synthesizing and optimizing planar RF inductor networks and resonators via generalized binary matrix optimization. By coupling configurable openEMS two-port FDTD simulations with diverse evolutionary and swarm optimization algorithms (GA, PSO, DE, NSGA-II, etc.), the software provides a flexible environment for combinatorial RF design. Heuristics like deterministic port detection, two-tier evaluations, and fitness caching enable the identification of non-intuitive, high-performance geometries automatically. The resulting infrastructure establishes a reproducible benchmark for computational electromagnetics and RF component codesign.

Fig. 3. Visual representation of the top 5 single-objective optimization results (broadband 2.0–2.5 GHz), showcasing the evolved inductor topologies alongside their corresponding S11 spectral response.

144 Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:10:31 UTC from IEEE Xplore.  Restrictions apply.

![Visual representation of the top 5 single-objective optimization results (broadband 2.0–2.5 GHz), showcasing the evolved inductor topologies alongside their corresponding S11 spectral response.](./figures/figure_03.png)

![3D distribution of top 10 designs for each optimizer (PSO, DE, GA, SA, BO) across S11, Q, and frequency, illustrating comparative peak performance and search stability.](./figures/figure_04.png)

---

<!-- Page 5 -->

REFERENCES

[1] T. Chen, W. Huang et al., “Automated Synthesis of On-Chip Lumped- Element RF Low-Pass Filters: From Classical to Quasi-Reflectionless and Flat-Group-Delay Designs,” IEEE Transactions on Microwave Theory and Techniques, pp. 1–14, 2026. [2] Y. He, X. Chen, and G. Fu, “Design of Ultra-Wideband Reconfigurable Microwave Phase Shifter,” in 2022 International Conference on Microwave and Millimeter Wave Technology (ICMMT), 2022, pp. 1–3. [3] N. Vitee, H. Ramiah et al., “A 3.15-mW +16.0-dBm IIP3 22-dB CG Inductively Source Degenerated Balun-LNA Mixer With Integrated Transformer-Based Gate Inductor and IM2 Injection Technique,” IEEE Transactions on Very Large Scale Integration (VLSI) Systems, vol. 28, no. 3, pp. 700–713, 2020. [4] X. Wang, Y. Tao et al., “Design of High-Data-Density Chipless RFID Tag Embedded in QR Code,” IEEE Transactions on Antennas and Propagation, vol. 70, no. 3, pp. 2189–2198, 2022. [5] D. Betancourt, M. Barahona et al., “Design of Printed Chipless-RFID Tags With QR-Code Appearance Based on Genetic Algorithm,” IEEE Transactions on Antennas and Propagation, vol. 65, no. 5, pp. 2190– 2195, 2017. [6] D. R. Reising, M. A. Temple, and J. A. Jackson, “Authorized and Rogue Device Discrimination Using Dimensionally Reduced RF-DNA Fingerprints,” IEEE Transactions on Information Forensics and Security, vol. 10, no. 6, pp. 1180–1192, 2015. [7] S. Tomasin, H. Zhang et al., “Challenge-Response Physical Layer Authentication over Partially Controllable Channels,” IEEE Communications Magazine, vol. 60, no. 12, pp. 138–144, 2022. [8] W. E. Cobb, E. D. Laspe et al., “Intrinsic Physical-Layer Authentication of Integrated Circuits,” IEEE Transactions on Information Forensics and Security, vol. 7, no. 1, pp. 14–24, 2012. [9] S. Jenei, B. Nauwelaers, and S. Decoutere, “Physics-based closedform inductance expression for compact modeling of integrated spiral inductors,” IEEE Journal of Solid-State Circuits, vol. 37, no. 1, pp. 77– 80, 2002. [10] C. Yue and S. Wong, “On-chip spiral inductors with patterned ground shields for Si-based RF ICs,” IEEE Journal of Solid-State Circuits, vol. 33, no. 5, pp. 743–752, 1998. [11] C.-C. Lim, H. Ramiah et al., “A high-Q spiral inductor with dual-layer patterned floating shield in a class-B VCO achieving a 190.5-dBc/Hz FoM,” in 2016 IEEE International Symposium on Circuits and Systems (ISCAS), 2016, pp. 2759–2762. [12] B. Liu, H. Aliakbarian et al., “An Efficient Method for Antenna Design Optimization Based on Evolutionary Computation and Machine Learning Techniques,” IEEE Transactions on Antennas and Propagation, vol. 62, no. 1, pp. 7–18, 2014. [13] Y. Liu, B. Liu et al., “An Efficient Method for Antenna Design Based on a Self-Adaptive Bayesian Neural Network-Assisted Global Optimization Technique,” IEEE Transactions on Antennas and Propagation, vol. 70, no. 12, pp. 11 375–11 388, 2022. [14] B. Liu, M. O. Akinsolu et al., “An Efficient Method for Complex Antenna Design Based on a Self Adaptive Surrogate Model- Assisted Optimization Technique,” IEEE Transactions on Antennas and Propagation, vol. 69, no. 4, pp. 2302–2315, 2021. [15] P. Rocca, L. Manica, and A. Massa, “An Improved Excitation Matching Method Based on an Ant Colony Optimization for Suboptimal- Free Clustering in Sum-Difference Compromise Synthesis,” IEEE Transactions on Antennas and Propagation, vol. 57, no. 8, pp. 2297– 2306, 2009. [16] A. A. Minasian and T. S. Bird, “Particle Swarm Optimization of Microstrip Antennas for Wireless Communication Systems,” IEEE Transactions on Antennas and Propagation, vol. 61, no. 12, pp. 6214– 6217, 2013. [17] D. Lin Yi Lu, L. Maman et al., “Optimization of Antenna Array Configurations Using Deep Learning,” IEEE Open Journal of Antennas and Propagation, vol. 6, no. 5, pp. 1367–1374, 2025. [18] K. Stoyka, G. Di Capua et al., “Identification of ferrite core inductors parameters by evolutionary algorithms,” in 2015 IEEE 13th International Conference on Industrial Informatics (INDIN), 2015, pp. 1648–1653. [19] S. K. Mandal, A. Goyel, and A. Gupta, “Swarm optimization based onchip inductor optimization,” in 2009 4th International Conference on Computers and Devices for Communication (CODEC), 2009, pp. 1–4. [20] X. Shen, J. Kong et al., “Multi-Objective Optimal Design of a DC Inductor Using Particle Swarm Optimization Techniques,” in 2024 IEEE Design Methodologies Conference (DMC), 2024, pp. 1–6.

[21] T. Wang, Y. Wang, and K. Chen, “A global genetic algorithm based optimization technique for spiral inductor on silicon design,” in Fifth World Congress on Intelligent Control and Automation (IEEE Cat. No.04EX788), vol. 3, 2004. [22] K. Deb, A. Pratap et al., “A fast and elitist multiobjective genetic algorithm: NSGA-II,” IEEE Transactions on Evolutionary Computation, vol. 6, no. 2, pp. 182–197, 2002. [23] K. Deb and H. Jain, “An Evolutionary Many-Objective Optimization Algorithm Using Reference-Point-Based Nondominated Sorting Approach, Part I: Solving Problems With Box Constraints,” IEEE Transactions on Evolutionary Computation, vol. 18, no. 4, pp. 577–601, 2014. [24] T. Liebig, A. Rennings et al., “openEMS – a free and open source equivalent-circuit (EC) FDTD simulation platform supporting cylindrical coordinates suitable for the analysis of traveling wave MRI applications,” International Journal of Numerical Modelling: Electronic Networks, Devices and Fields, vol. 26, no. 6, pp. 680–696, 2013. [25] Eberhart and Y. Shi, “Particle swarm optimization: developments, applications and resources,” in Proceedings of the 2001 Congress on Evolutionary Computation (IEEE Cat. No.01TH8546), vol. 1, 2001, pp. 81–86 vol. 1.

145 Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:10:31 UTC from IEEE Xplore.  Restrictions apply.
