<!-- Page 1 -->

IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 55, NO. 12, DECEMBER 2007 2579

# A Physical Model of Solenoid Inductors on Silicon Substrates

Chih-Ming Tai and Chien-Neng Liao

Abstract—In this paper, a physical model is presented to predict the frequency-dependent characteristics of solenoid-type inductors on standard silicon substrates. The model considers the skin-depth effect in the conductor, interwinding capacitance, parasitic capacitance between the conductor and substrate, substrate resistance, and substrate capacitance of a solenoid inductor on the silicon substrate, which are all computed based on the inductor’s geometric dimensions and related material properties. Surface-micromachined inductors of various geometries have been tested to validate the physical model and found a satisfactory consistency between the measured results and the theoretical predictions in the multigigahertz frequency range. It is also suggested that the increase of the solenoid aspect ratio is beneﬁcial in enhancing quality factors of solenoid inductors on the silicon substrate at a high frequency.

Index Terms—Inductor model, quality factor, self-resonance, silicon, solenoid inductor, substrate loss, surface micromachining.

I. INTRODUCTION

T HE INDUCTOR is one of the key components in many RF devices such as bandpass ﬁlters, voltage-controlled oscillators, and ampliﬁer matching networks [1]–[3]. A growing demand for compact mobile communication applications motivates the need for miniaturized inductors, which, in general, take the largest system space as compared to other passive components. Indeed, direct integration of inductors with RF integrated circuits (RFICs) is an even more favorable option in terms of system size, power loss, and reliability considerations [4]. Although modern silicon technology offers the advantage of mature processing techniques, silicon-based on-chip inductors usually suffer serious quality factor degradation at high frequency due to capacitive coupling and ohmic loss in silicon substrates [5]. In recent years, several approaches have been proposed to enhance quality factors of silicon-based inductors. Yue and Wong have inserted an additional ground shielding layer in between the inductor and the substrate to minimize the substrate loss [6]. Huo et al. have used benzocyclobutene (BCB) as an inter-layer dielectric to reduced capacitive coupling [7]. Moreover, a suspended inductor structure has also been proposed via bulk micromachining to minimize the substrate loss [8]. Nevertheless, these methods either have complex process sequences

Manuscript received January 17, 2007; revised June 13, 2007. This work was supported by the Ministry of Economic Affairs, Technology Development Program for Academia under Grant 91-EC-17-A-08-S1-003 and by National Nano Device Laboratories under Grant NDL-94S-C096. The authors are with the Department of Materials Science and Engineering, National Tsing-Hua University, Hsinchu 30013, Taiwan, R.O.C. (e-mail: cnliao@mx.nthu.edu.tw). Digital Object Identiﬁer 10.1109/TMTT.2007.910069

Fig. 1. (a) Scanning electron microscope micrograph. (b) Process sequences of the solenoid inductors on silicon substrates.

Fig. 2. Schematic diagram of an on-chip solenoid inductor.

or are uncommon options for current silicon process technology, and hence, are not widely adopted in RFIC manufacturing. For conventional planar spiral inductors, the way to raise the inductance-to-area ratio is to increase the number of metal turns at the cost of increasing parasitic capacitance and decreasing quality factor [9]. Besides, the magnetic ﬁeld induced current crowding effect in the inner coils will raise the inductor resistance markedly, leading to serious degradation of the quality factor at high frequency [10]. As compared to conventional spiral inductors, solenoid inductors have small parasitic coupling with the substrate because they only have a

0018-9480/$25.00 © 2007 IEEE Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:38 UTC from IEEE Xplore.  Restrictions apply.

![(a) Scanning electron microscope micrograph. (b) Process sequences of the solenoid inductors on silicon substrates.](./figures/figure_01.png)

![Schematic diagram of an on-chip solenoid inductor.](./figures/figure_02.png)

---

<!-- Page 2 -->

2580 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 55, NO. 12, DECEMBER 2007

TABLE I CALCULATION FORMULAS OF THE INDUCTIVE, RESISTIVE, AND CAPACITIVE COMPONENTS IN THE EQUIVALENT CIRCUIT OF AN ON-CHIP SOLENOID INDUCTOR

portion of metal wires in contact to the silicon substrate [11]. A small parasitic coupling will minimize degradation of the quality factor and raise the self-resonance frequency of on-chip inductors. Therefore, solenoid inductors are expected to have larger quality factors than planar spiral inductors within the same chip area at high frequency [12], [13]. Precise modeling of the on-chip inductor’s high-frequency properties is not a trivial task owing to many parasitic contributions involved in the RF frequency domain. A nine-element single-

circuit is the most commonly used equivalent-circuit model for on-chip inductors, which consists of various inductive, resistive, and capacitive components [14]. A number of modiﬁcations have been made on the lumped-element model to accurately simulate the high-frequency characteristics of on-chip inductors [15]. Although the full-wave electromagnetic (EM) analysis techniques can be used to model the high-frequency properties of on-chip inductors with reasonable accuracy, it is very time consuming and lacking in insight into the relation between inductor physical sizes and device

Fig. 3. Single- equivalent circuit for the solenoid inductor on silicon substrate.

performance. In our previous study [16], these equivalent-circuit parameters of inductors were obtained by using Agilent’s IC-CAP device modeling software. The extracted parameters may not be directly correlated with the dimensions and material properties of the inductor. Therefore, it would be beneﬁcial for the designers if there is a physical model available for solenoid inductors. Yue et al. presented a physical model for planar

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:38 UTC from IEEE Xplore.  Restrictions apply.

![Single- equivalent circuit for the solenoid inductor on silicon sub- strate.](./figures/figure_03.png)

---

<!-- Page 3 -->

TAI AND LIAO: PHYSICAL MODEL OF SOLENOID INDUCTORS ON SILICON SUBSTRATES 2581

TABLE II NUMERICAL RESULTS OF THE CALCULATED CIRCUIT COMPONENTS IN A SOLENOID INDUCTOR AND THE MATERIAL PROPERTIES AND PHYSICAL DIMENSIONS EMPLOYED

spiral inductors, which correlates the inductor physical sizes directly to each circuit element, and ﬁnds satisfactory consistency between the experimental data and the modeled results in the multigigahertz range [5]. It is noted that the major differences between the planar spiral inductor and the solenoid inductor are the inductive, resistive, and capacitive contributions of the “via” segments, and the unequal conductor-substrate capacitance for the upper and bottom levels of the conductors in the inductor structure. In this paper, we have developed a physical model for on-chip solenoid inductors, which provides a feasible means of predicting the performance of the solenoid inductor simply based on their physical dimensions and material properties. The solenoid inductors with different geometries were fabricated using surface micromaching techniques and measured up to 40 GHz to validate the model experimentally. In addition, the geometric dependence on the performance of on-chip solenoid inductors was also investigated.

II. EXPERIMENT

Solenoid inductors were fabricated on standard silicon wafers by surface micromachining techniques. Multiple lithographic processes were performed to make photoresist molds followed by copper electroplating in forming a 3-D solenoid inductor structure. Fig. 1 shows a scanning electron microscope image and the process sequences of the solenoid inductors. Firstly, a standard 4–in p-type 1-

orientation was spin coated with a layer of polyimide (dielectric constant

cm silicon wafer of

) for electrical isolation, whose thickness was measured to be 15

m after the polyimide was thermally cured at 350

C for 1 h. A 100-nm-thick copper ﬁlm was sputtered on the wafer, serving as a seeding layer for subsequent electroplating process. The ﬁrst photo mask was used to pattern the photoresist mold of the bottom copper wires. A copper electroplating process was then applied to form the 10-

m-thick patterned copper structure. Without removal of the ﬁrst photoresist layer, the second and third photolithography and electroplating processes were carried out in sequence for making the 40-

m-thick copper vias and the 10-

m-thick top copper wires. Finally, the solenoid structure was successfully realized on the silicon wafer by stripping off all three layers of photoresist and etching away the exposed copper seed layer. All the processes have been completed below 350

C without substrate etch, making the technology fully CMOS compatible. The aspect ratio (AR) of the

solenoid inductor is deﬁned as H/W, as shown in Fig. 1. The solenoid inductors fabricated were measured from 0.2 to 40 GHz using a vector network analyzer (HP 8510C) and two coplanar probes. A short-open-load-thru (SOLT) calibration procedure has been performed up to the probe tips prior to the inductor measurements. An open structure that has the signal and ground pads only was measured to deduct the contribution of the probe pads. The inductance and quality factor were then obtained from the deembedded

-parameters as follows [17]:

(1)

(2)

where

denote the imaginary and real parts of the admittance

and

, respectively.

III. MODELING OF ON-CHIP SOLENOID INDUCTORS

Fig 2 shows a schematic of a solenoid inductor on the silicon substrate, illustrating the inductor’s physical parameters and all the inductive, resistive, and capacitive components. All these components can be calculated from the material properties and geometric dimensions of the solenoid inductor according to the formulas listed in Table I. The series inductance

is computed by adapting the Greenhouse and Grover algorithm [18]–[20], which accounts for the self-inductance

of each line segment and the mutual inductance

between each pair of line segments in the coil, where

denotes the length, width, and thickness of the line segment

, respectively.

represents the mutual inductance of the two parallel segments.

denotes the mutual inductance of the upper and bottom segments at an angle of

of the inductor is strongly dependent on frequency due to the skin and proximity effects [21]. The skin effect forces the electric current to ﬂow within the region near the conductor surface at high frequency. We can assume the electric current ﬂowing in the periphery of the conductor with a characteristic skin depth

. The series resistance

[22]. On the other hand, the magnetic ﬁeld induced by the current in the neighboring conductor may result in current crowding phenomena in the metal line, which is called the proximity effect [10]. The series resistance can be equated to be

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:38 UTC from IEEE Xplore.  Restrictions apply.

---

<!-- Page 4 -->

2582 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 55, NO. 12, DECEMBER 2007

where

is a parameter in the order of unity [18]. We found that the

value of 1 would best ﬁt the experimental data at low frequencies for the solenoid inductors investigated. The interwinding capacitance

is calculated by summing the capacitance of each pair of line segments and vias. The capacitive coupling between the inductor and silicon substrate is attributed to two components, i.e.,

, which denote the couplings of the upper conductor—silicon substrate and the bottom conductor—silicon substrate, respectively. Finally, the substrate resistance and capacitance are also modeled by

and

, respectively, which depend on silicon substrate resistivity, dielectric constant of insulating layer, and area of the bottom conductor in contact to the silicon substrate. The equivalent circuit of the solenoid inductor is described by a single

and

circuit shown in Fig. 3. The parasitic components

are further reduced into

and

and

based on fundamental circuit theory

(3)

Finally, the quality factor and inductance of the solenoid inductor are equated according to the above equivalent-circuit model [5], shown in (4) and (5) at the bottom of this page.

IV. RESULTS AND DISCUSSION

Solenoid inductors with various geometric sizes were fabricated and measured to verify the physical model in the frequency range from 0.2 to 40 GHz. The inductor’s physical dimensions, related material properties, and all the calculated inductive, resistive, and capacitive components were listed in Table II. Based on the AR deﬁnition in Fig. 1, the AR values of the solenoid inductors can be approximately calculated to be

(6)

Fig 4 shows the quality factor and inductance of these inductors as functions of frequency. The experimental results were found to reasonably agree with the theoretical predictions, except the inductance results in the frequency regime close to the self-resonance point. The deviation of the measured inductance is possibly attributed to the capacitive effect induced in-

substrate loss factor

Fig. 4. Plots of: (a) quality factor and (b) inductance with respect to frequency for the solenoid inductors with different AR values.

ductance peaking near resonance. Since the measurements appear to be more peaky than the modeled ones for the

data, it is reasonably expected that the substrate losses are less than predicted for the high AR solenoid inductors. Indeed, the calculated inductance in the physical model only accounts for the self- and mutual-inductance of the metal wires, and the eddy-current effect in the silicon substrate has been neglected. The approximation may be justiﬁed if the inductors are not applied in a very high-frequency

and

self-resonance factor

(4)

(5)

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:38 UTC from IEEE Xplore.  Restrictions apply.

![Plots of: (a) quality factor and (b) inductance with respect to frequency for the solenoid inductors with different AR values.](./figures/figure_04.png)

---

<!-- Page 5 -->

TAI AND LIAO: PHYSICAL MODEL OF SOLENOID INDUCTORS ON SILICON SUBSTRATES 2583

Fig. 5. Plots of: (a) substrate loss factor and self-resonance factor and (b) distributed components R

and C

with respect to frequency for the solenoid inductors with increasing AR values from 0.1 to 0.5.

range. Therefore, it is not surprising that the modeled inductance is somewhat higher than the experimental data around the self-resonance frequency, as shown in Fig. 4(b). The inductor quality factor is equal to

multiplied by substrate loss and self-resonance factors according to (4). Both factors are mainly dependent on the inductor’s distributed parameters

. Fig. 5 shows the frequency dependence of the substrate loss factor, self-resonance factor, and distributed parameters

and

for the solenoid inductors with increasing AR values from 0.1 to 0.5. The substrate loss factor is equal to

and

and has the reciprocal dependence of the fourth power of frequency since

is approximately proportional to

. Therefore, the substrate loss factor decreased drastically with increasing frequency. However, the inductors with higher AR values appeared to have less degradation of the quality factor at the same frequency. Due to the ﬁxed via height, the solenoid inductors with higher AR value means the shorter solenoid width, and in turn, the smaller area, are in contact with the silicon substrate. Thus,

increases and

decreases with increasing AR values from 0.1 to 0.5 owing

Fig. 6. Plots of the modeled quality factors of the AR = 0:1 and AR = 10 solenoid inductors with respect to frequency. (a) Physical model. (b) EM simulations.

to the enlarged

, as shown in Fig. 5(b). Since the quality factor is proportional to the term

and the reduced

and

, it is rather difﬁcult to differentiate the AR effect on the properties of the solenoid inductors if they have different

and

values. Thus, we compute the quality factors of the

and

inductors with increasing frequency according to the physical model, as shown in Fig. 6(a). Both the solenoid inductors have the same physical dimensions, and hence, the similar

values. Due to the lack of experimental results of the high-AR solenoid inductor, an EM simulation analysis has also been performed on the solenoid inductors using a 2.5-D EM solver (Sonnet), as shown in Fig. 6(b). It is found that the EM simulation results are slightly lower than the predictions from the physical model, but the trend remains the same in the frequency range of interest. The superior RF performance of the high-AR inductor should be attributed to the reduced parasitic coupling between the conductor and silicon substrate, which are reﬂected by a lesser degree of quality degradation caused by the substrate loss and self-resonance effects, as shown in Fig. 7. In addition, the only way to increase inductance without occupying

and

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:38 UTC from IEEE Xplore.  Restrictions apply.

![Plots of the modeled quality factors of the AR = 0:1 and AR = 10 solenoid inductors with respect to frequency. (a) Physical model. (b) EM simulations.](./figures/figure_06.png)

![Plots of: (a) substrate loss factor and self-resonance factor and (b) dis- tributed components R](./figures/figure_05.png)

---

<!-- Page 6 -->

2584 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 55, NO. 12, DECEMBER 2007

Fig. 7. Plots of the substrate loss factor and self-resonance factor with respect to frequency for the inductors with AR = 0:1 and 10.

much precious chip area is to increase the via height of the solenoid inductors. Hence, we may conclude that the solenoid inductor with large AR value is a preferred option in terms of the quality factor and inductance density considerations. Although the high-AR solenoid inductor has the desired high-frequency performance, there are still some technical problems associated with the mechanical support and protection of the high-AR structure. One feasible solution is to encapsulate the entire structure with spin-on dielectric. A low-dielectric-constant polyimide, for example, is one of the possible candidates that are currently used in integrated circuit (IC) packaging. However, the parasitic capacitance induced by encapsulation and its inﬂuence on the inductor characteristics should be evaluated. The capacitive component

is the most likely affected parameter in the lumped-element circuit model of the encapsulated inductor. The immediate impact of the increased

on inductor performance is the decline of the self-resonance factor according to (4). Nevertheless, the self-resonance factor is less signiﬁcant than the substrate loss factor, except at the frequency near the self-resonance regime, as shown in Fig. 5(a). Therefore, it is reasonably expected that the encapsulation material may have little impact on the inductor characteristics in a multigigahertz frequency range. Choi et al. have reported on the effect of encapsulation on the suspended spiral inductor using a BCB spin-on dielectric and found only a slight degradation of the quality factor [23]. Therefore, it is a technically feasible option to preserve the integrity of the high-AR solenoid inductors without sacriﬁcing inductor performance by adapting the encapsulating techniques. This is an essential requirement for the proposed solenoid inductors to be implemented on RFICs.

V. CONCLUSION

In this study, a physical model for solenoid-type inductors on silicon substrates has been presented to predict the inductor performance in the multigigahertz frequency range. The modeled results agree reasonably well with the measured data for the solenoid inductors with various AR values. By assuming the same physical dimensions of the solenoid inductors, the high-AR one (

) demonstrates a 25% higher peak quality factor than

the corresponding low-AR one (

), which is mainly attributed to the reduced coupling between the inductor and silicon substrate, i.e., large

. It has also been suggested that the high-AR inductors can be encapsulated using a low-

and small

dielectric for supporting and protecting the inductor without substantial degradation of the quality factor.

REFERENCES [1] M. J. Yu, H. H. Wu, and Y. J. Chan, “900 MHz/1.8 GHz thin-ﬁlm microwave bandpass ﬁlter,” in Proc. Asia–Paciﬁc Microw. Conf., Dec. 1999, pp. 686–689. [2] E. C. Park, S. H. Baek, T. S. Song, J. B. Yoon, and E. Yoon, “Performance comparison of 5 GHz VCOs integrated by CMOS compatible high Q MEMS inductors,” in IEEE MTT-S Int. Microw. Symp. Dig., Jun. 2003, pp. 721–724. [3] Y. E. Chen, Y. K. Yoon, J. Laskar, and M. Allen, “A 2.4 GHz integrated CMOS power ampliﬁer with micromachined inductors,” in IEEE MTT-S Int. Microw. Symp. Dig, May 2001, pp. 523–526. [4] J. W. M. Rogers, V. Levenets, C. A. Pawlowicz, N. G. Tarr, T. J. Smy, and C. Plett, “Post-processed Cu inductors with application to a completely integrated 2-GHz VCO,” IEEE Trans. Electron Devices, vol. 48, no. 6, pp. 1284–1287, Jun. 2001. [5] C. P. Yue, C. Ryu, J. Lau, T. H. Lee, and S. S. Wong, “A physical model for planar spiral inductors on silicon,” in Int. Electron Devices Meeting Tech. Dig, Dec. 1996, pp. 155–158. [6] C. P. Yue and S. S. Wong, “On-chip spiral inductors with patterned ground shields for Si-based RF ICs,” IEEE J. Solid-State Circuits, vol. 33, no. 5, pp. 743–752, May 1998. [7] X. Huo, K. J. Chen, and P. C. H. Chan, “Silicon-based high-Q inductors incorporating electroplated copper and low-K BCB dielectric,” IEEE Electron Device Lett., vol. 23, no. 6, pp. 520–522, Sep. 2002. [8] H. Jiang, Y. Wang, J. L. A. Yeh, and N. C. Tien, “On chip spiral inductors suspended over deep copper-lined cavities,” IEEE Trans. Microw. Theory Tech., vol. 48, no. 12, pp. 2415–2423, Dec. 2000. [9] C. B. Sia, B. H. Ong, K. W. Chan, K. S. Yeo, J. G. Ma, and M. A. Do, “Physical layout design optimization of integrated spiral inductors for silicon-based RFIC applications,” IEEE Trans. Electron Devices, vol. 52, no. 12, pp. 2559–2567, Dec. 2005. [10] W. B. Kuhn and N. M. Ibrahim, “Analysis of current crowding effects in multiturn spiral inductors,” IEEE Trans. Microw. Theory Tech., vol. 49, no. 1, pp. 31–39, Jan. 2001. [11] J. B. Yoon, B. K. Kim, C. H. Han, E. Yoon, and C. K. Kim, “Surface micromachined solenoid on-Si and on-glass inductors for RF applications,” IEEE Electron Device Lett., vol. 20, no. 9, pp. 487–489, Sep. 1999. [12] C. S. Lin, Y. K. fang, S. F. Chen, C. Y. Lin, M. C. Hsieh, C. M. Lai, T. H. Chou, and C. H. Chen, “A deep submicrometer CMOS process compatible high-Q air-gap solenoid inductor with laterally laid structure,” IEEE Electron Device Lett., vol. 26, no. 3, pp. 160–162, Mar. 2005. [13] C. H. Chen, Y. K. Fang, C. W. Yang, and C. S. Tang, “A deep submicron CMOS process compatible suspending high-Q inductor,” IEEE Electron Device Lett, vol. 22, no. 11, pp. 522–523, Nov. 2001. [14] H. Ronkainen, H. Kattelus, E. Tarvainen, T. Riihisaari, M. Andersson, and P. Kuivalainen, “IC compatible planar inductors on silicon,” Proc. Inst. Elect. Eng.—Circuits, Devices, Syst., vol. 144, no. 1, pp. 29–35, Feb. 1997. [15] A. C. Watson, D. Melendy, P. Francis, K. Hwang, and A. Weisshaar, “A comprehensive compact-modeling methodology for spiral inductors in silicon-based RFICs,” IEEE Trans. Microw. Theory Tech, vol. 52, no. 3, pp. 849–857, Mar. 2004. [16] C. M. Tai and C. N. Liao, “High-quality solenoid inductors on silicon wafers,” in Proc. Int. Commun., Circuits, Syst. Conf., Jun. 2006, pp. 866–869. [17] J. B. Yoon, Y. S. Choi, B. I. Kim, Y. Eo, and E. Yoon, “CMOS-compatible surface-micromachined suspended-spiral inductors for multigigahertz silicon RF ICs,” IEEE Electron Device Lett., vol. 23, no. 10, pp. 591–593, Oct. 2002. [18] H. M. Greenhouse, “Design of planar rectangular microelectronic inductors,” IEEE Trans. Parts, Hybrids, Packag., vol. PHP-10, no. 2, pp. 101–109, Jun. 1974. [19] Y. K. Koutsoyannopoulos and Y. Papananos, “Systematic analysis and modeling of integrated inductors and transformers in RF IC design,” IEEE Trans. Circuits Syst. II, Analog Digit. Signal Process., vol. 47, no. 8, pp. 699–713, Aug. 2000.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:38 UTC from IEEE Xplore.  Restrictions apply.

![Plots of the substrate loss factor and self-resonance factor with respect to frequency for the inductors with AR = 0:1 and 10.](./figures/figure_07.png)

---

<!-- Page 7 -->

TAI AND LIAO: PHYSICAL MODEL OF SOLENOID INDUCTORS ON SILICON SUBSTRATES 2585

[20] F. W. Grover, Inductance Calculations. New York: Van Nostrand, 1946. [21] Y. S. Choi and J. B. Yoon, “Experimental analysis of the effect of metal Thickness on the quality factor in integrated spiral inductors for RF ICs,” IEEE Electron Device Lett., vol. 25, no. 2, pp. 76–79, Feb. 2004. [22] R. F. Dana and Y. L. Chow, “The current distribution and AC resistance of a microstrip structure,” IEEE Trans. Microw. Theory Tech, vol. 38, no. 9, pp. 1268–1277, Sep. 1990. [23] Y. S. Choi, E. Yoon, and J. B. Yoon, “Encapsulation of the micromachined air-suspended inductors,” in IEEE MTT-S Int. Microw. Symp. Dig, Jun. 2003, pp. 1637–1640.

Chih-Ming Tai received the B.S. and M.S. degrees in mechanical engineering from National Central University, Chung-Li, Taiwan, R.O.C., in 2000 and 2002, respectively, and is currently working toward the Ph.D. degree at National Tsing-Hua University, Hsinchu, Taiwan, R.O.C.

Chien-Neng Liao received the B.S. degree from National Tsing-Hua University, Hsinchu, Taiwan, R.O.C., in 1990, the M.S. degree from the University of Texas at Austin, in 1995, and the Ph.D. degree from the University of California at Los Angeles (UCLA), in 1999, all in materials science and engineering. In 2001, he joined the faculty of the Department of Materials Science and Engineering, National Tsing-Hua University, Hsinchu, Taiwan, R.O.C., as an Assistant Professor, and became an Associate Professor in 2006. His research interests include the area of passive RF microelectronics.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:38 UTC from IEEE Xplore.  Restrictions apply.
