<!-- Page 1 -->

IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 53, NO. 2, FEBRUARY 2005 523

# A Simple Systematic Spiral Inductor Design With Perfected Q Improvement for CMOS RFIC Application

Chih-Yuan Lee, Tung-Sheng Chen, Joseph Der-Son Deng, and Chin-Hsing Kao

## Abstract—In this paper, a systematic design procedure based on key factor analysis of the

curve has been proposed. In addition to inductor design, we also present a technique that combines optimized shielding poly, and proton implantation treatment is utilized to improve the inductor

value. The shielding effect of poly-silicon and the semi-insulating characteristics of proton-bombarded substrate have added a 37% and 54% increment to the

value of the inductors, respectively. The combination of the two means has created a multiplication of their individual contribution rather than addition. The dramatic improvement of the

value resulted from the doping level and ﬁlm thickness optimization of a poly shield layer combined with a proton implantation treatment. A phenomenal

-value increment as high as 122% of 4-nH spiral inductors can be realized. This technique shall become a critical measure to put inductors on a silicon substrate with satisfactory performance for Si-based RF integrated-circuit applications.

value, RF integrated circuit (RFIC), spiral inductor.

Index Terms—Poly shield, proton implant,

I. INTRODUCTION T HE RACE of on-chip spiral inductor design has been accelerated in recent years due to the strong push of a system-on-chip (SOC) notion for handheld portable communication applications. On-chip inductors generally enhance the reliability and efﬁciency of silicon-integrated RF circuits. They can offer circuit solutions with superior performance and contribute to high-level integration. However, there are some efforts required for the purpose of achieving satisfactory inductor performance such as sufﬁcient quality (

) factor and designated inductance value (

) in the designing stage of silicon-based communication integrated circuits (ICs) [1]. Since inductors with sufﬁcient

values are indispensable in many RF circuits, it is essential to develop a practical way of constructing inductors by a CMOS process with reasonable

values. In the past, SPICE and electromagnetic (EM) simulators have been applied to assist designing planar inductors and predicting their performance [2], [3]. However, it is usually not sufﬁcient to rely on simulation alone. Due to the lossy nature of silicon substrate, the physical model of spiral inductors over the

Manuscript received April 21, 2004. This work was supported by the National Nano-Device Laboratory under Contract NDL-92S-C-079. C.-Y. Lee and C.-H. Kao are with the Department of Applied Physics, Chung-Cheng Institute of Technology, National Defense University, 335 Taiwan, R.O.C. (e-mail: cylee@ccit.edu.tw). T.-S. Chen and J. D.-S. Deng are with the Department of Electric Engineering and School of Defense Science, Chung-Cheng Institute of Technology, National Defense University, 335 Taiwan, R.O.C. Digital Object Identiﬁer 10.1109/TMTT.2004.841216

silicon substrate has become the beacon of proper design [4]. The substrate effect that limits spiral inductor performance has been considered carefully in previous analysis such as Greenhouse’s work [5]. Even the substrate effect known as the optimized inductor design was still difﬁcult. When a spiral inductor on silicon operates at high frequency, two substrate-related energy loss mechanisms take place. One is caused by the transient electric ﬁeld radiating from the inductor metal strips and the other is induced by the quasi-TEM EM wave propagating from the inductor core. As the electric ﬁeld penetrates into the silicon substrate, ohmic dissipation results. In addition, the time-varying magnetic ﬁeld of the EM wave would induce an eddy current in the lossy substrate and lead to energy dissipation. As a result, the energy stored by the inductor is subtracted and

value drops. Up to now, much effort, such as the micromachining process or silicon-on-insulator (SOI) structure, has been adopted in reducing substrate loss [6], [7]. However, most techniques involve a complicated process. In this paper, we propose a simple procedure of systematic design for an Si-based spiral inductor. In addition, a feasible technology that combines a grounded poly shield and proton implant to reduce substrate loss has been demonstrated for the sake of pursuing

-value improvement. Although a poly shield has been utilized in the past [8], [9], most results are unsatisfactory due to the negligence of process conditions. In our experiment, careful optimization of poly doping concentration has been conducted. Moreover, a selected proton implant condition has been employed to maximize the inductor

value.

II.

-CURVE ANALYSIS

The design procedure begins with the consideration of the parallel equivalent-circuit model of a spiral inductor, as shown in Fig. 1. The series inductance

, series feed-forward capacitance

, series resistance

between the spiral inductor and Si substrate, Si substrate resistance

, oxide capacitance

, and parasitic capacitance

are represented as follows [4]:

(1)

(2)

(3)

(4)

(5)

0018-9480/$20.00 © 2005 IEEE

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:55 UTC from IEEE Xplore.  Restrictions apply.

---

<!-- Page 2 -->

524 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 53, NO. 2, FEBRUARY 2005

Fig. 1. Circuit model and corresponding element parameters determined by the device structure and process conditions.

where

are the metal width and total length of the inductor body. In (1),

and

is the skin depth of the Al metal. In (2),

is the dc conductivity and

are the number of turns and the thickness of the interlevel dielectric between

and

and

, respectively. In (3), the thickness between the spiral inductor and Si substrate is

. In (4) and (5),

and

represent the capacitance and conductance of the Si substrate per unit area. According to the fundamental deﬁnition, one can derive the

factor of the silicon-based spiral

(6)

where

(7)

(8)

curve versus frequency can be decomposed and depicted by three critical factors, which are: 1) the low-frequency slope

Based on (6), the

; and 3) the resonant frequency

; 2) the high-frequency slope

, as shown in Fig. 2. The inductor characteristic can then be predicted as long as the key factors are determined. The general trend of element-parameter inﬂuence on

is examined ﬁrst in Fig. 3. Among all element parameters, the variations of

have exhibited the most signiﬁcant impact on

and

tend to result in a greater

. Lower

and

value. A similar trend can be achieved with increased

. For a detailed study of a high-

inductor design, the inﬂuence of crucial element parameters on key factors of the

curve must be studied. The ﬁrst element parameter considered is

. The variation trend indicates that lower

tends to result in a greater low-frequency slope and higher resonant frequency. However, inductance is basically not tunable for

optimization due to the constraint placed by circuit designers.

Fig. 2. Q curve of a spiral inductor with the Q

value and corresponding f

set by key factors S

; S

; and f

.

Fig. 3. General trend of maximum Q factor with corresponding variations of element parameters.

is determined, the element parameters that play important roles in perfecting the key factors of the

Once

curve must be recognized. Based on circuit simulation results, as shown in Fig. 4, among the variations of all element parameters, reducing serial resistance

of the inductor wire is the only effective way to increase the low-frequency slope of the

curve. Therefore, optimizing

becomes critical in setting the desired

value at the designated frequency by controlling

. Possible measures to reduce

include the metal thickness increment, geometry optimization, and the adoption of copper metallization. Still, further optimization of the high-frequency slope

is required since they must co-act to reach the desired

. A low

might jeopardize the

value even with high

. The element parameter variations indicate that the high-frequency slope can be enlarged with an increased substrate resistance, oxide thickness, or reduced inductor serial resistance. Among the three options,

. One possible way to increase the effective substrate resistance is to insert a grounded shielding layer between the inductor and substrate [9]. Another way is to create a semi-insulating substrate by proton implantation [10]. A design procedure of high-

predominates over

and

inductors can be established as shown in the ﬂowchart of Fig. 5. To begin with, the design speciﬁcation of inductance, bandwidth, working frequency, and maximum quality factor must be given ﬁrst.

can then be determined from the working point

value and its corresponding

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:55 UTC from IEEE Xplore.  Restrictions apply.

![Q curve of a spiral inductor with the Q](./figures/figure_02.png)

![Circuit model and corresponding element parameters determined by the device structure and process conditions.](./figures/figure_01.png)

![General trend of maximum Q factor with corresponding variations of element parameters.](./figures/figure_03.png)

---

<!-- Page 3 -->

LEE et al.: SIMPLE SYSTEMATIC SPIRAL INDUCTOR DESIGN WITH PERFECTED

Fig. 4. Inﬂuence of element-parameter variation on key factors of spiral inductors.

Fig. 5. Flowchart of designing optimal spiral inductors.

frequency. Meanwhile, the appropriate

value can be determined by an empirical equation summarized from Fig. 5. The resonant frequency plays an important role in total capacitance and one can extract

and

from

. Finally,

and

of the model can be decided with

. The desired

and

speciﬁcations established by the circuit designer are transformed into the three key factors of the

curve and appropriate element parameters must then be ﬁne tuned to reach the design goal.

III. EXPERIMENTAL

m) of silicon, followed by thin-ﬁlm poly-silicon deposition. Phosphorus implantation with dosage ranging from 5

The test wafers began with wet oxidation (0.8

10

cm

to 5

10

cm

were then performed over separate test wafers. After

IMPROVEMENT 525

Fig. 6. Micrograph and corresponding cross-sectional view of the test structure with a poly shielding layer.

the formation of n

m-thick tetraethylorthosilicate Si(OC

poly-silicon ﬁlm, a 1-

(TEOS) was deposited by PECVD as an insulation layer on top of poly-silicon. To ground poly-silicon as desired, contact holes through the TEOS layer were opened and CoSi

H

)

m-thick aluminum metal 1 (

was formed before the 1-

) was sputtered and served as an underpass metal of the spiral inductors. After

m) was deposited as inter-level dielectrics and via-holes were etched. Finally, aluminum metal 2 (

, another TEOS (1

m) was sputtered and patterned as the main body of spiral inductors. Fig. 6 shows the top view and cross-sectional view of the test structure (metal width of 10

, 1

m) used in this study. RF parameters were characterized before and after proton implant (dosage

m and spacing of 4

MeV) by a network analyzer (Hewlett-Packard 8510C) and the parasitic effects were eliminated through standard short-open-load-through (SOLT) calibration and a deembedding procedure.

cm

energy

IV. RESULTS AND DISCUSSION

, a practical process technique with an insertion of a grounded poly-shield layer and a proton implant treatment has been adopted to accomplish such a purpose. Although a poly shield has been utilized in the past, most results are unsatisfactory due to the negligence of process conditions. In this study, optimization of ﬁlm thickness and doping concentration has been assessed carefully and signiﬁcant improvement of the

In order to raise

by increasing effective

value has been obtained. EM simulation by IE3D indicates that the thinner the shielding-poly layer, the better inductor performance can be achieved, as shown in Fig. 7. However, current process controllability of poly ﬁlm thickness has limited it to be no less than 0.05

m. The purpose of the grounded poly-silicon layer is to obstruct the transient electric ﬁeld and EM wave from penetrating into the silicon substrate. However, the conductivity of the shielding layer must be determined carefully. If the shielding layer is highly conductive, as conventional gate poly is, a signiﬁcant eddy current tends to be formed on the shield and the

factor is actually degraded. If the shielding layer is highly insulating, on the other hand, it will be transparent to the electric ﬁeld, as well

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:55 UTC from IEEE Xplore.  Restrictions apply.

![Inﬂuence of element-parameter variation on key factors of spiral inductors.](./figures/figure_04.png)

![Micrograph and corresponding cross-sectional view of the test structure with a poly shielding layer.](./figures/figure_06.png)

![Flowchart of designing optimal spiral inductors.](./figures/figure_05.png)

---

<!-- Page 4 -->

526 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 53, NO. 2, FEBRUARY 2005

Fig. 7. Process window of poly-silicon thickness for Q

improvement.

Fig. 8. Process window of poly-silicon doping concentration for Q

reﬁnement.

as the EM wave, and plays no role in

-factor improvement. Therefore, the goal is to set up a shielding layer that can reduce the electric ﬁeld and EM wave penetration effectively without inducing a considerable eddy current on the shield itself. A process window of poly doping concentration between 10

has been established from EM simulation and minimum implant dosage available in existing process technology, as shown in Fig. 8. The major inﬂuence of a grounded shielding layer is to obstruct the penetration of the transient electric ﬁeld, as well as the quasi-TEM mode EM ﬁeld. The interception of transient ﬁelds has caused increased effective

–10

cm

-value improvement due to reduction of substrate loss. Notice that a poly-Si optimization is critical since a conductive layer tends to induce eddy current on it, while an insulating layer would become transparent to all transient ﬁelds. Another way to raise

, which, in turn, leads to

directly is to implant the substrate with a proton, which creates deep-trapping levels in the forbidden gap to annihilate free carriers [10]. For maximum

-value enhancement to be achieved, an optimized process condition of proton implantation is required, as shown in Fig. 9. By analyzing the equivalent-circuit model in Fig. 1 and measured data of test structures with various process conditions and treatment, the extracted model parameter values through the ﬁne-tuned curve-ﬁtting procedure of acquired data have been obtained and are listed in Table I. It is found that the inﬂuence of

Fig. 9. Improvement of Q curve with various proton implant conditions.

TABLE I EXTRACTED PARAMETER VALUES OF THE COMPONENTS IN THE EQUIVALENT-CIRCUIT MODEL

the poly-silicon layer is reﬂected on a certain element value in the equivalent-circuit model. Speciﬁcally, the oxide capacitance

is decreased by 30% and the equivalent substrate resistance

is increased by 100% with a grounded poly-silicon layer compared to the one without poly-silicon. For proton implant treatment, the increment of

by approximately three times is the result of proton-induced deep trapping levels that are capable of capturing free carriers and preventing them from conducting current [10]. The decline of

imply that the insertion of a grounded poly shield or the treatment of proton implantation has successfully reduced energy coupling and dissipation in the substrate. For the case where a grounded poly shield structure and proton implant treatment are both incorporated, the electric-ﬁeld obstruction and eddy current reduction have been reinforced by the combined mechanisms. The grounded poly shield that impedes the electric ﬁeld and EM wave has served as the ﬁrst defense line and the increased substrate resistivity caused by proton implant has served as the second to avoid energy dissipation. The combination of a proton implant with a poly shield even reduces the substrate loss further. It is obvious to see that the most important parameter and

and the increase of

-curve factor of the proposed techniques are substrate resistance

and high-frequency slope

, respectively. The technique utilized to increase

and

in this study is combining the grounded shielding

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:55 UTC from IEEE Xplore.  Restrictions apply.

![Process window of poly-silicon thickness for Q](./figures/figure_07.png)

![Improvement of Q curve with various proton implant conditions.](./figures/figure_09.png)

![Process window of poly-silicon doping concentration for Q](./figures/figure_08.png)

---

<!-- Page 5 -->

LEE et al.: SIMPLE SYSTEMATIC SPIRAL INDUCTOR DESIGN WITH PERFECTED

(a)

(b)

Fig. 10. (a) Q-value improvement by various test structures and process conditions. (b) Inductance of various test structures and process conditions.

Fig. 11. Frequency dependence of a Q factor for 3.5-turn inductors with different matallization technology.

poly with the proton implant treatment. The result has lead to high

, as shown in Fig. 10(a). The major inﬂuence of a grounded shielding layer is to obstruct the penetration of the transient electric ﬁeld, as well as the quasi-TEM mode EM ﬁeld. The interception of transient ﬁelds has caused increased effective

-value improvement due to reduction of substrate loss. Another way to raise

, which, in turn, leads to

directly is to implant the substrate with a proton, which create deep-trapping levels to annihilate free carriers. The increments of

provided by a grounded poly shield, proton implant,

IMPROVEMENT 527

and their combination are 37%, 54%, and 122%, respectively. The dramatic improvement of the

value reveals that effective shielding on a semi-insulating substrate can multiply their individual contribution. Since the technique adopted in this study does not affect the original inductance design, as shown in Fig. 10(b), and no complicated process steps are involved, it is very attractive in CMOS technology. One concern that might be raised is the inﬂuence of proton implantation on poly-silicon ﬁlm. If poly-silicon turns into an insulating layer after proton implant, the shielding effect would then vanish. Fortunately, experimental results indicate that the poly shielding effect is sustained even after the proton implant. The ineffectiveness of proton implantation on the conductivity of the poly shielding layer can be explained by the noncrystalline nature of poly-silicon that makes it difﬁcult to create activated proton-induced trapping sites. It is, therefore, a practical tactic to promote the inductor

value by incorporating a poly-silicon layer with a proton implant without jeopardizing the shielding effect. Further improvement can be expected if copper metallization is adopted. Simulation results indicate that extremely high increments of 188% and 356% can be achieved if 1- and 3-

m-thick copper are utilized, respectively, as shown in Fig. 11. Since copper metallization has become more and more popular in CMOS technology recently, it can be expected that a high-

inductor should be realized for SOC communication application in the near future.

V. CONCLUSION

A promising technique of designing and creating a high-

inductor has been demonstrated and proven to be very successful. The process optimization of poly-silicon with low dosage (10

-factor increment of 37%. Further improvement is supplied when proton implant treatment is incorporated as well. The overall improvement (as high as 122%) has been achieved for the inductor with a poly shield and proton implant treatment. Since poly-silicon is fully compatible with the current CMOS process and proton implant can be focused on a passive element only, it is a feasible technique suitable for future RFIC design.

cm

) has resulted in a maximum

ACKNOWLEDGMENT

The authors would like to thank Dr. G.-W. Huang and Dr. K.-M. Chen, both of the National Nano-Device Laboratory (NDL), Hsinchu, Taiwan, R.O.C., for their useful suggestions and assistance. The authors also thank T.-S. Duh, Institute of Nuclear Energy Research, Lungtan, Taoyuan, Taiwan, R.O.C., for proton implantation.

REFERENCES

[1] J. Craninckx and M. S. J. Steyaert, “A 1.8-GHz low-phase-noise CMOS VCO using optimized hollow spiral inductors,” IEEE J. Solid-State Circuits, vol. 32, no. 5, pp. 736–744, May 1997. [2] E. Ragonese, G. Girlando, and G. Palmisano, “A very accurate design of monolithic inductors in a 2D EM simulator,” in IEEE Electronics, Circuits, Systems Technique Dig., vol. 3, 2002, pp. 1199–1202. [3] J. R. Long and M. A. Copeland, “The modeling, characterization, and design of monolithic inductors for silicon RF IC’s,” IEEE J. Solid-State Circuits, vol. 32, no. 3, pp. 357–369, Mar. 1997.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:55 UTC from IEEE Xplore.  Restrictions apply.

![(a) Q-value improvement by various test structures and process conditions. (b) Inductance of various test structures and process conditions.](./figures/figure_10.png)

![Frequency dependence of a Q factor for 3.5-turn inductors with different matallization technology.](./figures/figure_11.png)

---

<!-- Page 6 -->

528 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 53, NO. 2, FEBRUARY 2005

[4] C. P. Yue and S. S. Wong, “Physical modeling of spiral inductors on silicon,” IEEE Trans. Electron Devices, vol. 47, no. 3, pp. 560–568, Mar. 2000. [5] H. M. Greenhouse, “Design of planar rectangular microelectronic inductors,” IEEE Trans. Parts, Hybrids, Packag., vol. PHP-10, no. 2, pp. 101–109, 1974. [6] J. B. Yoon, B. K. Kim, C. H. Han, E. Yoon, and C. K. Kim, “Surface micromachined solenoid on-Si and on-glass inductors for RF applications,” IEEE Electron Device Lett., vol. 20, no. 9, pp. 487–489, Sep. 1999. [7] C. M. Nam and Y. S. Kwon, “High-performance planar inductor on thick oxidized porous silicon (OPS) substrate,” IEEE Microwave Guided Wave Lett., vol. 7, no. 8, pp. 236–238, Aug. 1997. [8] T. Yoshitomi, Y. Sugawara, E. Morifuji, T. Ohguro, H. Kimijima, T. Morimoto, H. S. Momose, Y. Katsumata, and H. Iwai, “On-chip spiral inductors with diffused shields using channel-stop implant,” in Int. Electron Devices Meeting Tech. Dig., 1998, pp. 540–543. [9] C. P. Yue and S. S. Wong, “On-chip spiral inductors with patterned ground shields for Si-based RF ICs,” IEEE J. Solid-State Circuits, vol. 33, no. 5, pp. 743–752, May 1998. [10] C. P. Liao, T. H. Huang, C. Y. Lee, D. Tang, S. M. Lan, T. N. Yang, and L. F. Lin, “Method of creating local semi-insulating regions on silicon wafers for device isolation and realization of high-Q inductors,” IEEE Electron Device Lett., vol. 19, no. 12, pp. 461–462, Dec. 1998.

Chih-Yuan Lee received the B.S. degree in physics from the Chung-Cheng Institute of Technology (CCIT), Taiwan, R.O.C., in 1994, the M.S. degree in electrooptical engineering from National Sun-Yat-San University, Taiwan, R.O.C., in 1998, and the Ph.D. degree in physics from the Chung-Cheng Institute of Technology, National Defense University, Taiwan, R.O.C., in 2004. He is currently an Assistant Professor with the Department of Applied Physics, Chung-Cheng Institute of Technology, National Defense University. His research topics include RFIC-related devices, high-Q spiral inductors, and RFIC crosstalk issues.

Tung-Sheng Chen received the B.S. degree in physics from the Chung-Cheng Institute of Technology (CCIT), Taiwan, R.O.C., in 1986, the M.S. degree in electrical engineering from the Naval Postgraduate School, Monterey, CA, in 1990, and the Ph.D. degree in electrical engineering from the University of Texas at Austin, in 1998. While working toward the Ph.D. degree, he was also a Teaching Assistant with the University of Texas at Austin. In Summer 1997, he was an Intern with the Motorola Semiconductor Technology Laboratory. He is currently an Associate Professor with the Department of Electrical Engineering, CCIT, National Defense University (NDU), Tahsi, Taoyuan, Taiwan, R.O.C. His research interest include gigabyte digital random access memories (DRAMs), piezoresistive sensors, packaging-induced stressing effect on microelectronic devices, crosstalk related issues in RFIC, high-Q spiral inductors, and Flash memory development.

Joseph Der-Son Deng was born in Taiwan, R.O.C., in 1965. He received the B.S. degree in applied physics from the Chung-Cheng Institute of Technology (CCIT), Taiwan, R.O.C., in 1988, the M.S. degree in electrical engineering from the Polytechnic University, New York, NY, in 1994, and is currently working toward the Ph.D. degree at the National Defensive University, CCIT. His doctoral research concerns the topic of high-Q Si-based spiral inductors. Since 1988, he has been with the Chung-Shang Institute of Science and Technology (CSIST), Lungtan, Taoyuan, Taiwan, R.O.C. His ﬁelds of research include quartz crystal resonators, monolithic crystal ﬁlters (MCFs), and microwave package and passive component design, as well as characterization.

Chin-Hsing Kao received the B.S. degree in physics from the Chung-Cheng Institute of Technology, Taiwan, R.O.C., in 1980, and the Ph.D. degree in electrical engineering from the National Tsing-Hua University, Taiwan, R.O.C., in 1990. In 1990, he joined the Department of Applied Physics, Chung-Cheng Institute of Technology, where he is currently the Director of the College of Science. His research interests including MOS device analysis, CMOS low-temperature characteristics, radiation hardness of the CMOS devices, RFIC-related devices, RFIC crosstalk issues, and Flash memory development.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:55 UTC from IEEE Xplore.  Restrictions apply.
