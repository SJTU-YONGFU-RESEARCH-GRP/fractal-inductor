<!-- Page 1 -->

2026 IEEE 8th International Conference on Artificial Intelligence Circuits and Systems (AICAS)

# QR-Coded Microstrip Antennas: End-to-End Co-Design of URL Extensions and RF Performance

# for IoT and IP Protection

Yuting Hou1,2†, Chao Wang2,†, Jinghua Zhang2, Fu Qi Chua2, Liyuan Du1, Mayank Kumar Singh2, Guoliang Feng1,∗, and Yongfu Li2,∗

1. Xi’an Railway Vocational Technical Institute, Xi’an, China. 2. School of Integrated Circuits, Shanghai Jiao Tong University, Shanghai, China.

2026 IEEE 8th International Conference on Artificial Intelligence Circuits and Systems (AICAS) | 979-8-3195-4305-9/26/$31.00 ©2026 IEEE | DOI: 10.1109/AICAS69579.2026.11762185

Abstract—Quick response (QR) codes are ubiquitous for linking physical assets to digital content, yet in most systems, the QR pattern and the radio-frequency (RF) front-end are designed independently, creating security vulnerabilities that allow counterfeit devices to reproduce QR labels without matching the RF behavior. This paper presents an end-toend framework that treats the URL extension of a QR code as a discrete design variable and maps the resulting QR pattern directly into a microstrip antenna geometry, enabling codesign of standard, camera-decodable QR codes and functional antennas. A tightly coupled software pipeline converts candidate URL extensions into QR matrices, maps them deterministically into openEMS finite-difference time-domain (FDTD) models, evaluates multi-band S-parameters, and applies both singleobjective and multi-objective evolutionary optimization over the URL extension space. Target bands include 433 MHz, 915 MHz, and 2.4 GHz, which are widely used in IoT and short-range wireless applications. Simulation results show that the method can automatically discover valid, decodable QR-coded antennas that achieve strong matching in one or more target bands, while revealing clear trade-offs across 433 MHz, 915 MHz, and 2.4 GHz in the multi-objective setting. The framework provides a reproducible basis for exploring security and IP-protection use cases in which the visual QR pattern and the antenna RF response are inseparably linked, supporting future studies of hardware fingerprinting and RF-assisted verification for IoT devices.

Index Terms—QR code, microstrip antenna, openEMS, IoT, genetic algorithm, NSGA-II, security, IP protection

I. INTRODUCTION T

HE proliferation of Internet of Things (IoT) devices has made identity assurance and secure linkage between physical assets and digital services critical system requirements [1], [2]. However, IoT devices are susceptible to cloning, spoofing, and unauthorized access [3], [4], whereas traditional cryptographic authentication remains vulnerable to key extraction and replication [5]. Quick response (QR) codes [6] are widely used to encode URLs and identifiers, but in conventional systems, they serve purely as visual identifiers, printed separately from the device’s radio-frequency (RF) front-end. This decoupling creates a security gap: counterfeit devices can reproduce QR labels without matching RF

This work is supported in part by the National Natural Science Foundation of China under Grants No. 62350610271 and 62434006, and in part by the Explorers Program of Shanghai (Basic Research Funding) under Grant No. 24TS140020. The corresponding authors are Guoliang Feng (fengguoliang@xatzy.edu.cn), and Yongfu Li (yongfu.li@sjtu.edu.cn).

979-8-3195-4305-9/26/$31.00 ©2026 IEEE 481

Fig. 1. End-to-end pipeline from URL extension strings to QR-coded antenna evaluation and optimization.

behavior, or vice versa [4]. Similarly, microstrip antennas for IoT bands (433 MHz, 915 MHz, 2.4 GHz) are designed independently, without consideration of visual identity.

Recent work has shown that electromagnetic responses can encode information through chipless RFID tags [7], coded metasurfaces [8], and device fingerprinting [5], [9], [10], but these approaches require specialized substrates, custom readers, or sophisticated signal processing. Early attempts to bridge QR codes and RF have been reported [11], in which RFID tag antennas with QR patterns were designed at 2.45 GHz but were limited to specific encodings. Chipless RFID tags with a QR-like appearance have been created using genetic algorithms [12], but they are not decodable by standard QR codes. Chipless RFID resonators have been embedded in QR modules [13], yet focus on passive backscatter rather than functional antennas for active communication.

This paper addresses a fundamental gap: the co-design of standard, camera-decodable QR codes and functional microstrip antennas for IoT communication. If the QR pattern itself serves as the antenna geometry, the same structure simultaneously carries machine-readable identity and RF functionality, enabling verification beyond what QR labels or antennas provide in isolation: a verifier can read the QR, reconstruct the expected S11 profile, and compare it with RF characteristics as part of a potential verification workflow [3], [14]. We therefore present an open-source pipeline that treats URL extension strings as optimization variables, generates QR matrices deterministically, maps them to microstrip antenna geometries in openEMS, evaluates multiband S11 metrics with two-tier simulation, and applies both

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:09:49 UTC from IEEE Xplore.  Restrictions apply.

![End-to-end pipeline from URL extension strings to QR-coded antenna evaluation and optimization.](./figures/figure_01.png)

---

<!-- Page 2 -->

single-objective (GA, PSO, DE, CMA-ES, SA, BO, ACO) and multi-objective (NSGA-II [15], NSGA-III [16], SPEA2, MOEA/D) optimization over the URL extension space [17]– [21]. The main contributions are: (1) an end-to-end co-design pipeline from URL extension to QR-coded microstrip antenna; (2) deterministic QR-to-antenna mapping with topology-aware feed placement; (3) multi-band evaluation with scalar and vector optimization objectives; and (4) a security- and IPoriented perspective on QR-coded antennas as distinctive hardware identifiers for IoT devices.

II. SYSTEM ARCHITECTURE

A. End-to-End Data Flow

Fig. 1 illustrates the overall pipeline. First, QR parameters and a base URL are configured, and each candidate extension string is mapped to a binary QR matrix and then deterministically converted into a microstrip antenna geometry. openEMS is executed with a selected quality preset, and a two-tier scheme can rerun promising designs with accurate settings. S-parameters over a multi-band sweep are then converted to band metrics. Next, single-objective optimizers use scalar evaluators such as “any-band” or “weighted-all” to search the extension space with evaluation caching. Finally, multi-objective algorithms use per-band objective vectors to produce Pareto fronts, with optional surrogate-assisted search and shortlist generation for post-processing.

B. Deterministic QR-to-Microstrip Mapping

The core of our co-design framework is a deterministic mapping from QR matrices to microstrip antenna geometries. Each dark QR module (binary value 1) is mapped to a square copper pixel on the top layer of a microstrip stackup, while white modules (binary value 0) correspond to substrate regions. The mapping process first validates that the QR matrix is square and strictly binary according to the ISO/IEC 18004 specification [6], then converts module indices into physical coordinates using a fixed module size and origin. The resulting copper pattern is placed on an FR4 substrate (relative permittivity εr = 4.3) backed by a finite ground plane, following standard microstrip patch antenna design principles [17]. This deterministic mapping ensures a one-to-one correspondence between URL extensions and physical antenna geometries, which is essential for scientific reproducibility and supports the verification concept described in the Introduction: a verifier can reconstruct the expected antenna layout and S11 profile from the QR code alone.

C. Topology-Aware Feed Placement and Validation

Unlike conventional microstrip antennas with fixed feed positions, feed placement in our system adapts to the QR topology. The algorithm identifies connected copper components in the QR matrix, selects the largest as the primary radiating patch, and chooses a feed pixel in the leftmost column near the vertical center, within the global left half of the QR. It then verifies that the feed lies on copper and that the nearby copper region is sufficiently connected. If

these checks fail, or if the openEMS finite-difference timedomain (FDTD) solver raises errors, the evaluator assigns a large negative fitness value (e.g., −1 × 109), allowing robust search over URL strings that may produce invalid or poorly performing geometries. To balance cost and fidelity, we employ a two-tier simulation strategy: a fast FDTD preset screens all candidates during optimization, and designs whose minimum S11 over bands meets a threshold (e.g., −15 dB) are rerun with an accurate preset for final reporting and visualization.

D. Band-Level Metrics and Objectives

Band-level performance metrics are derived from the simulated S-parameters by extracting the minimum S11(dB) within a configured frequency window around each target band, such as 433 MHz, 915 MHz, and 2.4 GHz. For single-objective optimization, two scalar objectives are considered. The “weighted-all” objective computes a weighted sum of clipped S11(dB) across all configured bands, encouraging uniformly good performance across the IoT spectrum. The “any-band” objective rewards candidates that achieve strong matching (low S11) in at least one target band window. For multi-objective optimization, a vector evaluator returns a three-dimensional objective vector f(x) = (−˜S(433) 11 , −˜S(915) 11 , −˜S(2.4G) 11 ), where each ˜S11 denotes the minimum S11(dB) extracted over the corresponding band window and clipped at a floor (e.g., −30 dB). The resulting objective space therefore uses clipped per-band rewards, enabling explicit exploration of trade-offs among different IoT bands via Pareto-optimal fronts. Unless otherwise stated, experiments use an FR4-like substrate with εr = 4.3, thickness h = 0.8–1.6 mm, QR module size p = 1.0 mm, target bands at 433/915/2.4 GHz, and typical evaluation budgets of population size 40 with 20–100 generations or iterations.

III. EVOLUTIONARY OPTIMIZATION AND BENCHMARKING PROTOCOL

A. Search Space and Constraints

The optimization operates directly over URL extension strings appended to a fixed base URL (e.g., https://yongfu-li.github.io/), treating each extension as a candidate solution in the search space. The search space is constrained by: (1) an alphabet of lowercase letters, digits, dash, and underscore; (2) configurable length bounds (1–16 characters in our experiments); and (3) implicit QR code constraints requiring that the resulting QR code be valid under the chosen version and error-correction level settings according to ISO/IEC 18004 [6]. This discrete string space differs fundamentally from continuous parameter spaces typically encountered in antenna optimization [17], [19], requiring specialized genetic operators adapted for variablelength string manipulation. Fig. 2 illustrates the candidate evaluation workflow. Each extension string is first converted into a binary QR matrix according to the QR code specification [6]. The QR matrix is then deterministically mapped to a microstrip antenna geometry with topology-aware feed placement, as described

482 Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:09:49 UTC from IEEE Xplore.  Restrictions apply.

---

<!-- Page 3 -->

Fig. 2. Candidate evaluation workflow from URL extension to objective computation.

in Section II-C. The openEMS finite-difference time-domain (FDTD) solver computes S11 over a frequency sweep covering the target IoT bands (433 MHz, 915 MHz, and 2.4 GHz). Band-specific metrics are extracted over configured frequency windows around each target band, and these values are aggregated into either scalar objectives (for singleobjective optimizers) or vector objectives (for multi-objective algorithms). Failures in QR generation, geometry mapping, or electromagnetic simulation are handled gracefully by assigning very poor objective values (e.g., −1 × 109) without terminating the optimization run, ensuring robust search over the URL extension space where many candidates may produce invalid geometries.

B. Optimization Algorithms

The pipeline implements a suite of optimization algorithms that operate directly on the discrete URL extension space, leveraging established evolutionary computation techniques for antenna design [17]–[21]. For single-objective optimization, we provide genetic algorithm (GA) [12], particle swarm optimization (PSO) [17], differential evolution (DE) [19], covariance matrix adaptation evolution strategy (CMA-ES) [18], simulated annealing (SA) [22], Bayesian optimization (BO) [20], and ant colony optimization (ACO) [23]. These algorithms use scalar objectives computed from per-band windowed S11 metrics, such as “anyband” or “weighted-all,” as described in Section II-D. For multi-objective optimization, the framework includes NSGA-II [15], NSGA-III [16], SPEA2, and MOEA/D, which optimize the three-dimensional objective vector f(x) = (−˜S(433) 11 , −˜S(915) 11 , −˜S(2.4G) 11 ) to explore trade-offs across IoT bands. All algorithms share a common infrastructure designed for efficiency and reproducibility. Fitness evaluations are cached per extension to avoid redundant openEMS simulations across runs and random seeds. String-level genetic operators (tournament selection, one-point crossover with length adaptation, character-level mutation) are adapted for the discrete URL extension space, while trajectory-based methods (SA, BO, ACO) refine one or a small set of starting points. Experiments use fixed QR and electromagnetic configurations, comparable evaluation budgets across algorithms, and multiple random seeds (typically 20 per algorithm) to capture stochastic variability.

IV. EXPERIMENTAL RESULTS AND ILLUSTRATIVE DESIGNS

A. Single-Objective Optimization Results

We evaluated seven single-objective algorithms (GA [12], PSO [17], DE [19], CMA-ES [18], SA [22], BO [20], ACO [23]) using the “any-band” objective, with population size 40, 100 generations, and 20 random seeds per algorithm. In the current repository implementation, this objective is computed from per-band windowed S11 metrics rather than the global minimum over the full sweep. Table I therefore reports S11,min only as an auxiliary full-sweep statistic, where S11,min denotes the minimum value over the full simulated frequency sweep. Under this global-minimum criterion, CMA-ES achieves the deepest best-case notch (−75.0 dB), while SA exhibits the strongest median performance (−18.6 dB) and the highest success rate (44%) for runs reaching S11,min ≤−20 dB.

B. Multi-Objective Optimization Results

We evaluated NSGA-II [15], NSGA-III [16], SPEA2, and MOEA/D using the three-dimensional objective vector f(x) = (−˜S(433) 11 , −˜S(915) 11 , −˜S(2.4G) 11 ), with the same experimental configuration. Table II summarizes the best per-band S11 values and average Pareto front sizes from the multi-objective runs. The results again show complementary strengths across algorithms: SPEA2 attains the deepest 433 MHz and 2.4 GHz matches (−31.5 and −54.5 dB), whereas NSGA-II achieves the strongest 915 MHz notch (−44.2 dB). Average front sizes are similar across NSGA-II, NSGA-III, and SPEA2 (about seven non-dominated designs per seed), while MOEA/D yields somewhat smaller fronts. Fig. 3 presents representative specialist designs for the three target IoT bands, highlighting the practical trade-off structure of the multi-objective search space: QR-coded antennas that achieve strong matching at 433 MHz, 915 MHz, or 2.4 GHz typically show weaker response in the other bands. Fig. 4 complements these examples with the corresponding NSGA-II Pareto front in objective space.

C. Comparative Analysis and Discussion

Single-objective methods can all produce deep, narrow notches, but their aggregate behavior differs substantially across algorithms. Under the global-minimum statistic in Table I, CMA-ES achieves the deepest single-best notch, whereas SA offers the strongest median performance and

483 Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:09:49 UTC from IEEE Xplore.  Restrictions apply.

![Candidate evaluation workflow from URL extension to objective computation.](./figures/figure_02.png)

---

<!-- Page 4 -->

TABLE I SINGLE-OBJECTIVE ALGORITHM PERFORMANCE COMPARISON

Algorithm Best S11,min (dB) Mean Best S11,min (dB) Std. Dev. (dB) Median S11,min (dB) Success Rate (%)

GA −48.4 −16.8 7.5 −15.6 30 PSO −57.9 −16.5 7.7 −15.2 29 DE −57.4 −16.7 7.8 −15.5 30 CMA-ES −75.0 −16.9 7.9 −15.8 31 SA −60.0 −18.4 7.3 −18.6 44 BO −37.4 −17.5 7.4 −16.6 32 ACO −57.6 −17.2 7.3 −16.1 20

TABLE II MULTI-OBJECTIVE ALGORITHM PERFORMANCE COMPARISON

Algorithm Best S11 at 433 MHz (dB) Best S11 at 915 MHz (dB) Best S11 at 2.4 GHz (dB) Front Size (avg.)

NSGA-II −31.3 −44.2 −37.3 7.1 NSGA-III −22.9 −37.0 −32.2 7.2 SPEA2 −31.5 −35.4 −54.5 7.0 MOEA/D −21.6 −38.2 −35.1 5.3

Fig. 3. Representative three-band trade-off examples from the multi-objective optimization results. For visualization, non-physical openEMS segments with S11 > 0 dB are omitted from the plotted curve and indicated as solver artifacts.

the highest success rate. In the multi-objective setting, the algorithms exhibit distinct band preferences rather than a single uniformly best performer: SPEA2 is strongest at 433 MHz and 2.4 GHz, NSGA-II is strongest at 915 MHz, and NSGA-III produces front sizes comparable to NSGA-II and SPEA2. Together, Table II, Fig. 3, and Fig. 4 confirm a clear trade-off structure: QR-coded antennas rarely optimize all target bands simultaneously, but the framework can reliably identify diverse specialist designs across the IoT spectrum.

V. CONCLUSION

This paper presents a reproducible, open-source framework for co-designing QR codes and microstrip antennas via

Fig. 4. Three-dimensional Pareto front from NSGA-II optimization in the three-band objective space.

evolutionary optimization over URL extensions. By mapping each URL-derived QR matrix deterministically into an openEMS model and optimizing multi-band S11 with both single-objective and multi-objective algorithms, we demonstrate in simulation that QR-coded antenna candidates with favorable matching characteristics can be automatically discovered for common IoT bands. Beyond RF performance, the tight coupling between visual QR patterns and antenna behavior opens promising avenues for security, IP protection, and hardware fingerprinting in IoT systems. The software architecture, experiment orchestration, and reporting tools in this work provide a solid foundation for further exploration of advanced optimizers, surrogate models, fabrication studies, and security analyses.

REFERENCES

[1] A. Cirne, P. R. Sousa et al., “Hardware Security for Internet of Things Identity Assurance,” IEEE Communications Surveys Tutorials, vol. 26, no. 2, pp. 1041–1079, Secondquarter 2024.

484 Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:09:49 UTC from IEEE Xplore.  Restrictions apply.

![Three-dimensional Pareto front from NSGA-II optimization in the three-band objective space.](./figures/figure_04.png)

![Representative three-band trade-off examples from the multi-objective optimization results. For visualization, non-physical openEMS segments with S11 > 0 dB are omitted from the plotted curve and indicated as solver artifacts.](./figures/figure_03.png)

---

<!-- Page 5 -->

[2] V. Hassija, V. Chamola et al., “A Survey on IoT Security: Application Areas, Security Threats, and Solution Architectures,” IEEE Access, vol. 7, pp. 82 721–82 743, 2019. [3] M. N. Aman, M. H. Basheer, and B. Sikdar, “Two-Factor Authentication for IoT With Location Information,” IEEE Internet of Things Journal, vol. 6, no. 2, pp. 3335–3351, April 2019. [4] K. Bu, M. Weng et al., “You Can Clone But You Cannot Hide: A Survey of Clone Prevention and Detection for RFID,” IEEE Communications Surveys Tutorials, vol. 19, no. 3, pp. 1682–1700, thirdquarter 2017. [5] Q. Xu, R. Zheng et al., “Device fingerprinting in wireless networks: Challenges and opportunities,” IEEE Communications Surveys Tutorials, vol. 18, no. 1, pp. 94–104, Firstquarter 2016. [6] “ISO/IEC 18004:2024 – Information technology — Automatic identification and data capture techniques — QR code bar code symbology specification,” International Organization for Standardization (ISO) and International Electrotechnical Commission (IEC), 2024, international Standard. Published Aug 2024. [Online]. Available: https://www.iso.org/standard/83389.html [7] A. Vena, E. Perret et al., “Design of chipless rfid tags printed on paper by flexography,” IEEE Transactions on Antennas and Propagation, vol. 61, no. 12, pp. 5868–5877, Dec 2013. [8] Z. Ning, M. Li et al., “Multifunctional time-modulated metasurfaceenabled electromagnetic tags for cooperative target recognition,” IEEE Transactions on Microwave Theory and Techniques, vol. 73, no. 5, pp. 2978–2991, May 2025. [9] D. R. Reising, M. A. Temple, and J. A. Jackson, “Authorized and rogue device discrimination using dimensionally reduced rf-dna fingerprints,” IEEE Transactions on Information Forensics and Security, vol. 10, no. 6, pp. 1180–1192, June 2015. [10] W. E. Cobb, E. D. Laspe et al., “Intrinsic physical-layer authentication of integrated circuits,” IEEE Transactions on Information Forensics and Security, vol. 7, no. 1, pp. 14–24, Feb 2012. [11] A. Md Numan-Al-Mobin, W. M. Cross et al., “RFID integrated QR code tag antenna,” in IEEE MTT-S International Microwave Symposium, May 2015, pp. 1–3. [12] D. Betancourt, M. Barahona et al., “Design of Printed Chipless-RFID Tags With QR-Code Appearance Based on Genetic Algorithm,” IEEE Transactions on Antennas and Propagation, vol. 65, no. 5, pp. 2190– 2195, May 2017. [13] X. Wang, Y. Tao et al., “Design of High-Data-Density Chipless RFID Tag Embedded in QR Code,” IEEE Transactions on Antennas and Propagation, vol. 70, no. 3, pp. 2189–2198, March 2022. [14] S. Tomasin, H. Zhang et al., “Challenge-response physical layer authentication over partially controllable channels,” IEEE Communications Magazine, vol. 60, no. 12, pp. 138–144, December 2022. [15] K. Deb, A. Pratap et al., “A fast and elitist multiobjective genetic algorithm: Nsga-ii,” IEEE Transactions on Evolutionary Computation, vol. 6, no. 2, pp. 182–197, April 2002. [16] K. Deb and H. Jain, “An evolutionary many-objective optimization algorithm using reference-point-based nondominated sorting approach, part i: Solving problems with box constraints,” IEEE Transactions on Evolutionary Computation, vol. 18, no. 4, pp. 577–601, Aug 2014. [17] A. A. Minasian and T. S. Bird, “Particle swarm optimization of microstrip antennas for wireless communication systems,” IEEE Transactions on Antennas and Propagation, vol. 61, no. 12, pp. 6214– 6217, Dec 2013. [18] P. J. Gorman, M. D. Gregory, and D. H. Werner, “Design of ultrawideband, aperiodic antenna arrays with the cma evolutionary strategy,” IEEE Transactions on Antennas and Propagation, vol. 62, no. 4, pp. 1663–1672, April 2014. [19] B. Liu, H. Aliakbarian et al., “An efficient method for antenna design optimization based on evolutionary computation and machine learning techniques,” IEEE Transactions on Antennas and Propagation, vol. 62, no. 1, pp. 7–18, Jan 2014. [20] Y. Liu, B. Liu et al., “An efficient method for antenna design based on a self-adaptive bayesian neural network-assisted global optimization technique,” IEEE Transactions on Antennas and Propagation, vol. 70, no. 12, pp. 11 375–11 388, Dec 2022. [21] B. Liu, M. O. Akinsolu et al., “An efficient method for complex antenna design based on a self adaptive surrogate model-assisted optimization technique,” IEEE Transactions on Antennas and Propagation, vol. 69, no. 4, pp. 2302–2315, April 2021. [22] P. J. Bevelacqua and C. A. Balanis, “Optimizing antenna array geometry for interference suppression,” IEEE Transactions on Antennas and Propagation, vol. 55, no. 3, pp. 637–641, March 2007.

[23] P. Rocca, L. Manica, and A. Massa, “An improved excitation matching method based on an ant colony optimization for suboptimal-free clustering in sum-difference compromise synthesis,” IEEE Transactions on Antennas and Propagation, vol. 57, no. 8, pp. 2297–2306, Aug 2009.

485 Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:09:49 UTC from IEEE Xplore.  Restrictions apply.
