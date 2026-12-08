<!-- Page 1 -->

IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 52, NO. 5, MAY 2004 1375

# Characterization of Spiral Inductors With Patterned Floating Structures

Chiaming Alex Chang, Sung-Pi Tseng, Jun Yi Chuang, Shiue-Shr Jiang, and J. Andrew Yeh, Member, IEEE

Abstract—The impact of two different types of floating patterns on spiral inductors was investigated. Both patterned trench isolation with a floating p/n junction and floating metal poles were implemented underneath reference spiral inductors. All three types of inductors have an identical spiral geometry. Combination of patterned trench isolation with a floating p/n junction increases maximum quality factor (

max) by 17% compared to the reference inductors. The floating metal poles enable adjustment of the frequency at

max. A ladder-type lump-element model was employed to analyze inductor performance after it was demonstrated to precisely capture behavior of all three inductors. Enhancement of the quality factor due to patterned trench isolation with a floating p/n junction was found to result from an increment of effective resistivity in substrates. Reduction of the frequency

max) without hampering the

max (

max due to the floating metal poles was caused by increasing effective coupling capacitance between the spiral inductors and substrate.

Index Terms—Floating structures, inductor, metal pole, model, patterned trench isolation.

I. INTRODUCTION R F INDUCTORS play an essential role in microwave front-end modules, including low-noise amplifiers (LNAs) and voltage-controlled oscillators (VCOs) [1], [2]. In cases where on-chip inductors are required, spiral inductors are commonly implemented because of their feasibility. One major drawback of implementation of an on-chip inductor is the low-quality (

) factor, which is defined as the ratio of the energy stored in the inductors to the energy loss in such inductors. Inductors with the lack of high-quality factors drain more energy and generate more electronic noises. Silicon substrates are commonly used in some RF CMOS technologies. Both a lossy silicon substrate and resistive loss of metal lines make it difficult to design high-

inductors. Still, on-chip inductors need some improvement for applications in RF integrated circuits (ICs). Over the past decades, numerous approaches were proposed to reduce energy loss caused by wired metal lines and substrates. The loss in the metal lines is the primary result due to metal re-

Manuscript received August 13, 2003; revised December 3, 2003. This work was supported in part by the Chip Implementation Center and by the Taiwan Semiconductor Manufacturing Company. C. A. Chang and S.-P. Tseng are with the Institute of Electronics Engineering, National Tsing Hua University, Hsinchu, Taiwan 300, R.O.C. (e-mail: g925001@oz.nthu.edu.tw; g915069@oz.nthu.edu.tw). J. Y. Chuang, S.-S. Jiang, and J. A. Yeh are with the Institute of Microelectromechanical Systems, National Tsing Hua University, Hsinchu, Taiwan 300, R.O.C. (e-mail: jayeh@mx.nthu.edu.tw). Digital Object Identifier 10.1109/TMTT.2004.827002

0018-9480/04$20.00 © 2004 IEEE

sistivity and skin effect. The primary solutions reported commonly replace aluminum with copper or gold to minimize resistive loss [3]–[7]. Replacement of aluminum with copper in inductors can boost the

factor from the 5–10 to 15–25 range. The skin effect limits the effective conductive cross-sectional area of the metal lines at a certain frequency. Metal thickness of the submicrometer processes provided by IC foundries are typically 1–2

m at most, which is thinner than double the skin depth of copper or gold at frequencies below 6 GHz. New fabrication processes have been developed to produce on-chip spiral inductors made of thicker copper [8]. Substrate loss is primarily caused by an eddy current, which is induced by a directional change of current flowing in the metal lines. A variety of substrates was studied, including highly resistive silicon, sapphire, glass, quartz, silicon-on-glass (SOG), silicon-on-quartz (SOQ), and silicon-on-insulator (SOI) [5], [9]–[13]. The majority of substrates mentioned above were applied to increase substrate resistivity; such substrates may not be practically compatible to standard CMOS processes. Substrate modification, including substrate removal and bulky n-well in grounded p-type substrates, was also demonstrated to decrease substrate loss and parasitic effect, increasing the quality factor [3], [4], [14], [15]. Substrate removal suffers from poor resistance of the inductor structure to environmental vibration, as well as difficult integration with standard CMOS processes. Bulky n-wells in grounded p-type substrates beneath inductors were demonstrated to reduce substrate loss to some extent; the eddy current, however, still flows inside n-wells and inside p-substrates. Other approaches to achieve higher quality factors include patterned ground planes and insulating layers of lower dielectric constant [2], [6], [16]–[19]. The patterned ground planes are implemented above substrate to minimize eddy current flowing in the substrate, resulting in higher quality factors. Insulating layers such as polyimide, SILK, and benzocyclobutene (BCB) were applied to accomplish significant reduction of parasitic effect because of their lower dielectric constants. The improvement approach reported in this paper is an implementation of floating structures underneath spiral inductors. The major distinction of floating structures and ground planes is potential uncertainty. Two floating patterns were demonstrated to minimize undesired parasitic effects of the substrate, including floating metal poles above the silicon substrate and patterned trench isolation with a floating p/n junction in the silicon substrate. The floating metal poles were proposed to constrain the eddy current flowing around the poles, and the patterned trench isolation with a floating p/n junction was proposed to increase effective substrate resistivity.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:24:17 UTC from IEEE Xplore.  Restrictions apply.

---

<!-- Page 2 -->

1376 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 52, NO. 5, MAY 2004

Fig. 1. Schematic of loss mechanism of magnetic energy due to the eddy current induced in a silicon substrate.

The main body of this paper is comprised of the design of spiral inductors, fabrication process, extraction of quality factor, proposed ladder-type lump-element models, and analysis of experimental result. The proposed model is compared to the measurement result for an accuracy study; the model is then used to analyze the influence of the floating structures on a spiral inductor.

II. FLOATING PATTERN

The substrate loss (see Fig. 1) is primarily caused by the eddy current, which is induced by magnetic coupling to the substrate. The eddy current flows in a silicon substrate of finite conductivity, attributing to resistive loss in the substrate. The eddy current intensifies as the rate of change of the magnetic flux (i.e., operation frequency) increases. To prevent the occurrence of such an energy loss mechanism, floating structures inserted above or in substrates were proposed. The objective of the floating structures is to interrupt the flowing path of the eddy current, thus reducing energy loss. Floating metal poles and patterned trench isolation with a floating p/n junction were implemented on inductors to investigate their influence. The quality factor of an inductor is defined as follows in (1) as the ratio of the energy stored to the energy loss [20]:

(1)

where

is the short-circuit input admittance for the inductors,

is the average electric energy, and

is the average magnetic energy,

is the power dissipation. The frequency at the maximum quality factor is denoted by

. The resonant frequency can be estimated by (2) [3] as follows:

(2)

where

represent the effective inductance and effective capacitance of the spiral inductor, respectively.

and

A. Floating Metal Poles

Floating metal poles was proposed to adjust the resonant frequency with little impact on the quality factor. The floating metal poles (see Fig. 2) constrain the eddy current within the poles, which minimizes the flow paths of the eddy current. The quality factor increases as the energy loss due to the eddy cur-

Fig. 2. Schematic of floating metal poles and eddy current flowing within the metal poles.

Fig. 3. Schematic of patterned trench isolation with both p-wells and n-wells.

rent drops. However, the coupling capacitance between the substrate and inductor increases because of the floating metal poles inserted in between. The coupling capacitance stores energy in the electric domain

, decreasing the quality factor. As a result, the quality factor may remain unchanged. On the other hand, the resonant frequency shifts to a lower value due to the increment of the coupling capacitance by (2).

B. Trench Isolation and Floating p/n Junction

To reduce energy loss induced by the eddy current, patterned trench isolation combined with a floating p/n junction in silicon substrates was proposed. Trench isolation was normally used to isolate NMOS devices from PMOS devices for an individually independent function. Trench isolation, made of silicon dioxide, was formed in the region between the p-well and n-well in silicon substrates. Fig. 3 shows the pattern of trench isolation that was constructed along the directions perpendicular to the direction that the eddy current flows. By doing so, the flowing path of the eddy current was sliced section by section, impairing the loss mechanism of the eddy current. The isolation trench also increases the effective resistivity of the silicon substrate because of insulation property of silicon dioxide. The p-well and n-well in a p-type silicon substrate forms p

p regions in the vertical direction (see Fig. 4). The p

p and n

-p regions function as potential droppers and junctions, respectively. The p/n junctions prevent displacement current from flowing through the junctions.

p and n

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:24:17 UTC from IEEE Xplore.  Restrictions apply.

![Schematic of loss mechanism of magnetic energy due to the eddy current induced in a silicon substrate.](./figures/figure_01.png)

![Schematic of floating metal poles and eddy current flowing within the metal poles.](./figures/figure_02.png)

![Schematic of patterned trench isolation with both p-wells and n-wells.](./figures/figure_03.png)

---

<!-- Page 3 -->

CHANG et al.: CHARACTERIZATION OF SPIRAL INDUCTORS WITH PATTERNED FLOATING STRUCTURES 1377

Fig. 4. Schematic of layers definitions of fabrication in this paper (not to scale) Metal 5 (1.5-m thick) and Metal 4 (0.57-m thick) are used in spiral inductors. Metal 1 (0.5-m thick) and via12 (1-m thick) are used in metal poles. Trench isolation inside silicon substrates is formed between the p-well and n-well.

TABLE I LISTED PARAMETERS OF SPIRAL GEOMETRY

III. INDUCTOR PATTERN AND FABRICATION

A. Fabrication Process

The on-chip inductors reported were fabricated using TSMC 0.25-

m CMOS mixed-signal technology. The technology consists of one polysilicon layer, five aluminum layers, and insulating layers (i.e., silicon dioxide) between all conductive layers. The schematic of each layer is shown in Fig. 4. The inductors were formed by an aluminum structure of spiral shape in the layer Metal 5 and by an interconnection in the layer Metal 4. 7.1-

m-thick silicon dioxide was sequentially deposited between the layer Metal 5 and silicon substrates.

B. Reference Inductor

A 4.5-turn square inductor was used as reference for comparison to the inductors with floating structures [21]. Table I summarizes the values of design parameters of the inductors. The layer Metal 5 of thickness of 1.5

m, the thickest metal layer in the process, is used in formation of spiral shape. The layer Metal 5 is located above the substrates by approximately 7.1

m. The outermost strip of the inductor, denoted by symbol a, is 200-

m long. The metal width, denoted by symbol

, is

Fig. 5. Deembedding procedure: the DUT with pads minus open probing pads equals to the DUT itself.

14

m. The spacing between the metal lines, denoted by symbol

, is 3-

m wide.

C. Inductors With Floating Patterns

The mere distinction between the inductors with floating structures and the reference inductors is insertion of the floating structures. All the inductors have identical spiral dimension. Two floating structures reported are the floating metal poles and the trench isolation with a floating p/n junction. The floating metal poles were fabricated using the layers Metal 1 and VIA12. The metal poles are 3

m, each from the top view, and are repeated with a spacing of 2

m

3

m. The pattern of trench isolation is defined in the layout using the layers p-well and n-well (see Figs. 3 and 4). Each p-well or n-well is 1.5-

m wide from the top view, while the spacing between two neighboring wells is 1.5-

m wide (i.e., width of trench isolation).

IV. MEASUREMENT, MODEL, AND PARAMETER EXTRACTION

Three types of inductors that were measured and analyzed are the reference inductors (Ind-R), the inductors with floating metal poles (Ind-M), and the inductors with trench isolation and floating p/n junction (Ind-T). This section is comprised of four parts, including measurement, measurement results, and extracted quality factors using single-

models, ladder-type lump-element models, and parameters extraction using a ladder-type model and analysis.

A. Measurement

On-wafer measurement of inductors was conducted using a vector network analyzer HP8510 C and coplanar ground–signal–ground (GSG) probes. The parasitic effect of probing pads (see Fig. 5) was deembedded using open probing pads geometrically identical to those used in the device-under-test (DUT), i.e., the inductors. The deembedding procedure consists of two steps [22]. First, convert measured

-parameters of the inductors and the open probing pads to

-parameters, abbreviated as

and

. Next, subtract

to remove the parasitic effect of the pads. The deembedded result was extracted to obtain the equivalent-circuit models of the inductors.

by

B. Measurement Results and Extracted Quality Factors

Experimental result of the three inductors was sketched in a Smith chart (see Fig. 6).

-parameters using (1). Fig. 7 reveals the

factors were extracted from

factors of the inductors with respect to frequencies. The maximum

values

were found to be 6.43 and 7.50 at 3.2 GHz for Ind-R and Ind-T, and 6.59 at 3 GHz for Ind-M, respectively. In addition, the

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:24:17 UTC from IEEE Xplore.  Restrictions apply.

![Deembedding procedure: the DUT with pads minus open probing pads equals to the DUT itself.](./figures/figure_05.png)

![Schematic of layers definitions of fabrication in this paper (not to scale) Metal 5 (1.5-m thick) and Metal 4 (0.57-m thick) are used in spiral inductors. Metal 1 (0.5-m thick) and via12 (1-m thick) are used in metal poles. Trench isolation inside silicon substrates is formed between the p-well and n-well.](./figures/figure_04.png)

---

<!-- Page 4 -->

1378 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 52, NO. 5, MAY 2004

and S

, respectively.

Fig. 7. Measured quality factors (Q) of the reference inductor (Ind-R), inductor with floating metal poles (Ind-M), and inductor with trench isolation (Ind-T).

resonant frequencies

were found to be 11.3, 10.5, and 11.5 GHz for Ind-R, Ind-M, and Ind-T, respectively. The

of the inductors Ind-R and Ind-M are close, while the

of the inductor Ind-T is higher than the reference by 1.07 (

17%). As for resonant frequency

, the inductor Ind-M has the lowest resonant frequency among all three inductors.

C. Ladder-Type Lump-Element Model

model is incapable of mimicking a skin effect on inductors at high frequencies. A fourth-order ladder-type lumped-element model (see Fig. 8) was applied to precisely account for the behavior of the three inductors reported [23]. The inductor itself is characterized using serial resistor

A single-

, inductor

denotes ohmic loss of metal lines where current flows through. The inductance

, and parallel capacitor

. The serial resistance

represents the strength of the magnetic field induced when current flows through the metal lines. The parallel capacitance

models electric energy stored between segments of metal lines that have different potentials. The resistive elements

and the inductive elements

used

Fig. 6. Correlation between modeling and measurement for the inductors. (a) Ind-R, (b) Ind-M, and (c) Ind-T in a Smith chart. The results shown in the upper half-plane and lower half-plane are S

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:24:17 UTC from IEEE Xplore.  Restrictions apply.

![Correlation between modeling and measurement for the inductors. (a) Ind-R, (b) Ind-M, and (c) Ind-T in a Smith chart. The results shown in the upper half-plane and lower half-plane are S](./figures/figure_06.png)

![Measured quality factors (Q) of the reference inductor (Ind-R), inductor with floating metal poles (Ind-M), and inductor with trench isolation (Ind-T).](./figures/figure_07.png)

---

<!-- Page 5 -->

CHANG et al.: CHARACTERIZATION OF SPIRAL INDUCTORS WITH PATTERNED FLOATING STRUCTURES 1379

Fig. 8. Fourth-order ladder-type model for inductors.

TABLE II COMPARISON OF EXTRACTED VALUES OF INDUCTOR PARAMETERS FOR REFERENCE INDUCTOR (Ind-R), INDUCTOR WITH FLOATING METAL POLES (Ind-M), AND INDUCTOR WITH TRENCH ISOLATION (Ind-T)

in the ladder-type model are bounded to interpret frequency-dependent impedance due to the skin effect. The coupling effect between the inductor and substrate is represented by a coupling capacitor

. The combination of substrate resistance

and substrate capacitance

represents a lossy silicon substrate. Table II summarizes the extracted values of parameters in the ladder-type model. The Smith charts (see Fig. 6) imply that the measurement and ladder-type model are highly correlated to each other. The ladder-type model was used to characterize all three inductors in Section IV-D.

D. Parameters Extraction Using Ladder-Type Model

Table II indicates that all three spiral inductors have identical extracted values of

fF. The result implies that floating structures have no impact on behavior of the spiral inductors themselves. The extracted values of the coupling capacitor

nH,

, and

were 127, 204, and 144 fF for the inductors Ind-R, Ind-M, and Ind-T, respectively. The extracted values of

for Ind-R, Ind-M, and Ind-T, respectively, while the extracted values of shunt parasitics

were 600, 600, and 748

were 100, 94.0, and 66.9 fF for Ind-R, Ind-M, and Ind-T, respectively.

of the inductors Ind-M and Ind-R are quite the same (i.e., 600 versus 600

and

and 100 versus 94.0 fF)

because the floating metal poles of the inductor Ind-M were located above the substrate.

V. DISCUSSION OF FLOATING STRUCTURES

A. Effects of Floating Metal Poles

In Fig. 7, the inductor Ind-M performs similarly to the inductor Ind-R with a shift of the resonant frequency

and the frequency for maximum

. The result, as expected, shows that the resonant frequency shifts without influence on the quality factor. The coupling capacitance of the inductor Ind-M was nearly double compared to that of the inductor Ind-R, while the rest of extracted parameters remain intact (see Table II). The increment of the coupling capacitance corresponds to insertion of the floating metal poles between the spiral inductors and substrates underneath. The coupling capacitances of the inductors Ind-M and Ind-R were simulated using the Ansoft simulation tool Maxwell3D and were found to be 214.7 and 123.6 fF at a frequency of dc, respectively. The simulated values were close to the extracted values in the ladder-type model (see Table II). The strong correlation between the two approaches demonstrates that the floating metal poles actually increase the effective coupling capacitance between the spiral inductors and substrates.

B. Effects of Patterned Trench Isolation and Floating p/n Junctions

factor of the inductor Ind-T improves by 17% compared to the reference inductor Ind-M. Enhancement of the quality factor is primarily caused by improvement on the substrate where the extracted value of

Fig. 7 shows that the

increases by 24% and the extracted value of

reduces by 33% (see Table II). The combination of patterned trench isolation and floating p/n junction obviously raises resistivity of the substrates, decreasing energy loss due to the eddy current in the substrates. Reduction of

lowers the energy stored temporally in the substrates. HFSS simulation of the inductors shows that the intensities of the magnetic field are 700 and 0.1 A/m at the depth of 10 and 100

m from the substrate surface, respectively. Approximate 90% of the magnetic energy is dissipated within the depth of 10

m underneath the substrate surface. Trench isolation was estimated to be nearly 2-

m deep, which is insufficient to diminish loss of the magnetic energy due to the eddy current.

VI. CONCLUSION

In this paper, influence of the floating metal poles and the patterned trench isolation with a floating p/n junction on on-chip spiral inductors has been characterized. The ladder-type lumpelement model proposed has a strong correlation to measurement results and was thus used to analyze causes of the floating structures. The main impact of the floating metal poles on the inductors is a reduction of the resonant frequency and the frequency

, while the quality factor remains intact. Hence, the floating metals poles permit application of adjusting the frequency response without influencing the performance of the inductors. The combination of patterned trench isolation and the

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:24:17 UTC from IEEE Xplore.  Restrictions apply.

![Fourth-order ladder-type model for inductors.](./figures/figure_08.png)

---

<!-- Page 6 -->

1380 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 52, NO. 5, MAY 2004

floating p/n junction reduces the magnetic energy loss due to eddy current, increasing the quality factor. It is found that 90% of magnetic energy is dissipated within a depth of 10

m below the substrate surface. The trench isolation used in our inductors is too shallow to block all of the eddy current. Deeper trench isolation associated with the floating p/n junction will enable higher quality factors of inductors.

ACKNOWLEDGMENT

The authors thank to G. S. Lai, Institute of Electronics Engineering, National Tsing Hua University, Hsinchu, Taiwan, R.O.C., for his measurement assistance.

REFERENCES

[1] P. R. Gray and R. G. Meyer, “Future directions in silicon IC’s for RF personal communications,” in Proc. IEEE Custom Integrated Circuits Conf., 1995, pp. 83–90. [2] J. N. Burghartz, “Progress in RF inductors on silicon—Understanding substrate losses,” in Proc. IEEE Int. Electron Devices Meeting, 1998, pp. 523–526. [3] H. Jiang, Y. Wang, J.-L. A. Yeh, and N. C. Tien, “On-chip spiral inductors suspended over deep copper-lined cavities,” IEEE Trans. Microwave Theory Tech., vol. 48, pp. 2415–2423, Dec. 2000. [4] H. Jiang, J.-L. A. Yeh, Y. Wang, and N. C. Tien, “Electromagnetically shielded high-Q CMOS-compatible copper inductors,” in IEEE Int. Solid-State Circuits Conf., 2000, pp. 330–331. [5] J. N. Burghartz, D. C. Edelstein, K. A. Jenkins, and Y. H. Kwart, “Spiral inductors and transmission lines in silicon technology using copper-damascene interconnects and low-loss substrates,” IEEE Trans. Microwave Theory Tech., vol. 45, pp. 1961–1968, Oct. 1997. [6] X. Huo, K. J. Chen, and P. C. H. Chan, “Silicon-based high-Q inductors incorporating electroplated copper and low-K BCB dielectric,” IEEE Trans. Electron Devices Lett., vol. 23, pp. 520–522, Sept. 2002. [7] K. Kamogawa, K. Nishikawa, I. Toyoda, T. Tokumitsu, and M. Tanaka, “A novel high-Q and wide-frequency-range inductor using Si 3-D MMIC technology,” IEEE Microwave Guided Wave Lett., vol. 9, pp. 16–18, Jan. 1999. [8] S. Jenei, S. Decoutere, K. Maex, and B. Nauwelaers, “Add-on Cu/SiLK module for high-Q inductors,” IEEE Electron Device Lett., vol. 23, pp. 173–175, Apr. 2002. [9] K. Benaissa, J.-Y. Yang, D. Crenshaw, B. Williams, S. Sridhar, J. Ai, G. Boselli, S. Zhao, S. Tang, S. Ashburn, P. Madhani, T. Blythe, N. Mahalingam, and H. Shichijo, “RF CMOS on high-resistivity substrates for system-on-chip applications,” IEEE Trans. Electron Devices, vol. 50, pp. 567–576, Mar. 2003. [10] R. Dekker, P. Baltus, M. van Deurzen, W. v. d. Einden, H. Maas, and A. Wagemans, “An ultra low-power RF bipolar technology on glass,” in Proc. IEEE Int. Electron Devices Meeting, 1997, pp. 921–923. [11] J. Burghartz, D. Edelstein, M. Soyuer, H. Ainspan, and K. Jenkins, “RF circuit design aspects of spiral inductors on silicon,” in IEEE Int. Solid- State Circuits Conf., 1998, pp. 246–247. [12] D. Hisamoto, S. Tanaka, T. Tanimoto, and S. I. Kimura, “Suspended SOI structure for advanced 0.1-m CMOS RF devices,” IEEE Trans. Electron Devices, vol. 45, pp. 1039–1046, May 1998. [13] J. Kim, J.-O. Plouchart, N. Zamdmer, N. Fong, L.-H. Lu, Y. Tan, K. A. Jenkins, M. Shcrony, R. Groves, M. Kumar, and A. Ray, “High-performance three-dimensional on-chip inductors in SOI CMOS technology for monolithic RF circuit applications,” in IEEE MTT-S Int. Microwave Symp. Dig., 2003, pp. 77–80. [14] J. Y.-C. Chang, A. A. Abidi, and M. Gaitan, “Large suspended inductors on silicon and their use in a 2- CMOS RF amplifier,” IEEE Electron Device Lett., vol. 14, pp. 246–248, May 1993. [15] C.-J. Chao, S.-C. Wong, C.-H. Kao, M.-J. Chen, L.-Y. Leu, and K.-Y. Chiu, “Characterization and modeling of on-chip spiral inductors for Si RFICs,” IEEE Trans. Semiconduct. Manufact., vol. 15, pp. 19–29, Feb. 2002.

[16] C. P. Yue and S. S. Wong, “On-chip spiral inductors with patterned ground shields for Si-based RF IC’s,” IEEE J. Solid-State Circuits, vol. 33, pp. 743–752, May 1998. [17] S.-M. Yim, T. Chen, and K. K. O, “The effects of a ground shield on the characteristics and performance of spiral inductors,” IEEE J. Solid-State Circuits, vol. 37, pp. 237–244, Feb. 2002. [18] J. Rogers, T. Liang, T. Smy, N. Tait, and G. Tarr, “A high Q on-chip Cu inductor post process for Si integrated circuits,” in Proc. IEEE Int. Interconnect Technology Conf., 1999, pp. 239–241. [19] S. Jenei, S. Decoutere, G. Winderickx, H. Struyf, Z. Tokei, I. Vervoort, I. Vos, P. Jaenen, L. Carbonell, B. De Jaeger, R. A. Donaton, S. Vanhaelemeersch, K. Maex, and B. Nauwelaers, “High-Q inductor add-on module in thick Cu/SILK single damascene,” in Proc. IEEE Int. Interconnect Technology Conf., 2001, pp. 107–109. [20] K. O, “Estimation methods for quality factors of inductors fabricated in silicon integrated circuit process technologies,” IEEE J. Solid-State Circuits, vol. 33, pp. 1249–1252, Aug. 1998. [21] M. Park, S. Lee, C. S. Kim, H. K. Yu, and K. S. Nam, “The detailed analysis of high Q CMOS-compatible microwave spiral inductors in silicon technology,” IEEE Trans. Electron Devices, vol. 45, pp. 1953–1959, Sept. 1998. [22] E. P. Vandamme, D. M. M. P. Schreurs, and C. van Dinther, “Improved three-step de-embedding method to accurately account for the influence of pad parasitics in silicon on-wafer RF test-structures,” IEEE Trans. Electron Devices, vol. 48, pp. 737–742, Apr. 2001. [23] S. Kim and D. P. Neikirk, “Compact equivalent circuit model for the skin effect,” in IEEE MTT-S Int. Microwave Symp. Dig., 1996, pp. 1815–1816.

Chiaming Alex Chang received the B.S. degree in electrical engineering and B.S. degree in power mechanical engineering from the National Tsing Hua University, Hsinchu, Taiwan, R.O.C., in 2003, and is currently working toward the M.S. degree in electronics engineering at the National Tsing Hua University. His research interests include RF devices design, modeling and simulation, RF microelectromechanical system (MEMS) devices design, RF and analog integrated-circuit design, and integration of MEMS and ICs.

Sung-Pi Tseng received the B.Sc. degree in electrical engineering from the University of the Witwatersrand, Johannesburg, South Africa, in 2001, and is currently working toward the M.S. degree in electronics engineering at the National Tsing Hua University, Hsinchu, Taiwan, R.O.C. His research interests mainly concern spiral inductors.

Jun Yi Chuang received the B.S. degree in physics from the National Chung Cheng University, Taiwan, R.O.C., in 2002, the M.S. degree in microelectromechanical system from the National Tsing Hua University, Hsinchu, Taiwan, R.O.C., in 2003, and is currently working toward the Ph.D. degree in MEMS at the National Tsing Hua University. His current research involves RF MEMS and system-in-packaging (SiP) for RF applications.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:24:17 UTC from IEEE Xplore.  Restrictions apply.

---

<!-- Page 7 -->

CHANG et al.: CHARACTERIZATION OF SPIRAL INDUCTORS WITH PATTERNED FLOATING STRUCTURES 1381

Shiue-Shr Jiang received the B.Sc. degree in electrical engineering from the National Tsing Hua University, Hsinchu, Taiwan, R.O.C., in 2003, and is currently working toward the M.S. degree in MEMS at the National Tsing Hua University. His research interests include electrostatic actuators design and modeling, RF MEMS devices design, analog IC design, and integration of MEMS and ICs.

J. Andrew Yeh (M’96) received the B.S. degree in mechanical engineering from the National Taiwan University, Taiwan, R.O.C., in 1992, and the Master degrees in mechanical engineering and electrical engineering and Ph.D. degree in electrical engineering from Cornell University, Ithaca, NY, in 1996, 1997, and 1999, respectively. He is currently an Assistant Professor with the Institute of Microelectromechanical Systems, National Tsing Hua University, Hsinchu, Taiwan, R.O.C. In early 2000, he co-founded AIP Networks Inc., Fremont, CA, an optical MEMS company. In 1999, he was a Post-Doctoral Associate with Cornell University. His current interests are in the development of microsystems, including optimization design and applications in optical and biomedical systems. Dr. Yeh is a current member of the Steering Committee for the IEEE Optical MEMS Conference.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:24:17 UTC from IEEE Xplore.  Restrictions apply.
