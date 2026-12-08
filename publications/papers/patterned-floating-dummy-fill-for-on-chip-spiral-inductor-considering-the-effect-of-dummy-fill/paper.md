<!-- Page 1 -->

IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 56, NO. 12, DECEMBER 2008 3217

# Patterned Floating Dummy Fill for On-Chip Spiral Inductor Considering the Effect of Dummy Fill

Akira Tsuchiya, Member, IEEE, and Hidetoshi Onodera, Member, IEEE

Abstract—This paper discusses the effect of dummy ﬁlls on the performance of spiral inductors. In Si-CMOS processes that use copper wire, metal dummy ﬁlls are required to prevent thickness ﬂuctuation in the chemical mechanical polishing stage. Dummy ﬁlls have been thought to affect the wire capacitance; however, in high frequency, dummy ﬁlls also affect the wire resistance and the wire inductance due to the eddy current in dummy ﬁlls. This work evaluates the effect of the dummy ﬁlls by three-dimensional ﬁeld solver and proposes a structure to suppress the effect of dummy ﬁlls. Experimental results show that the proposed method can decrease the effect of dummy ﬁlls on the

-factor by 83% compared with the conventional dummy ﬁll insertion.

Index Terms—Dummy ﬁll, eddy current, spiral inductor.

I. INTRODUCTION A CCORDING to the progress of the LSI fabrication technologies, the performance of Si-CMOS circuits is improving. The peak

is predicted to reach 300 GHz by 2011 [1] and the use of Si-CMOS has been considered for high-frequency application such as millimeter-wave circuits. However, in Si-CMOS processes, one of the performance bottlenecks is on-chip inductors. In recent fabrication processes, copper wire is used to reduce the wire resistance. On the other hand, copper wire is vulnerable to thickness variation in the chemical mechanical polishing (CMP) stage. Thus, metal dummy ﬁlls are inserted to insure uniformity of the metal density. Dummy ﬁlls have been discussed mainly from the viewpoint of the wire capacitance [2], [3]. However, as the frequency becomes higher, dummy ﬁlls affect not only capacitance but also resistance and inductance due to the eddy current in dummy ﬁlls [4], [5]. There are several works that discuss the effect of ﬂoating metals around spiral inductors [6]–[13]. Floating metal is utilized as a shield [10], [12] or an adjuster of the self-resonant frequency [11]. However, ﬂoating metal has negative effects on the electrical performance, such as, for example, increasing the parasitic capacitance. The principle purpose of dummy ﬁll is to satisfy the metal density. Since

Manuscript received May 08, 2008; revised September 23, 2008. First published November 18, 2008; current version published December 05, 2008. This work was supported in part by Kyoto University through the Global-COE Program “Center of Excellence for Education and Research on Photonics and Electronics Science and Engineering.” A. Tsuchiya is with the Department of Communications and Computer Engineering, Graduate School of Informatics, Kyoto University, Kyoto 606-8501, Japan (e-mail: tsuchiya@vlsi.kuee.kyoto-u.ac.jp). H. Onoder is with the Department of Communications and Computer Engineering, Graduate School of Information, and the Photonics and Electronics Science and Engineering Center (PESEC), Kyoto University, Kyoto 606-8501, Japan (e-mail: onodera@vlsi.kuee.kyoto-u.ac.jp). Digital Object Identiﬁer 10.1109/TMTT.2008.2007362

the design constraint is strict, it is difﬁcult to avoid the bad effect of the dummy ﬁll. As discussed in [6]–[9] and [13], dummy ﬁlls affect the quality factor and the self-resonant frequency of spiral inductors. Eddy current in dummy ﬁlls increases the loss and decreases the inductance, and then the quality factor degrades. Dummy ﬁlls also increase the capacitance, and then the self-resonant frequency shifts to a lower frequency. Therefore, it is necessary to develop a dummy ﬁll insertion method that satisﬁes the metal density rule and suppresses the effect of dummy ﬁlls on the electrical characteristics. The work in [7] has shown that the designer can suppress the effect of dummy ﬁlls by enlarging the distance between dummy ﬁlls and the wire of spiral inductor. However, in recent fabrication processes, large spacing results in violation of the metal density rule because the metal density is checked in each small area, for example, 100

m square. The work in [13] has discussed the effect of dummy ﬁll under a realistic density rule. In [13], the authors proposed a strategy to make a region without dummy ﬁlls near the wire as effective to improve the

-factor and self-resonant frequency. In [13], only squareshaped dummy ﬁll is discussed. To achieve a higher

-factor and self-resonant frequency, the shape of the dummy ﬁll should be also discussed. This paper proposes a dummy ﬁll structure specialized to spiral inductors. The proposed structure, named patterned ﬂoating dummy ﬁll (PFD), has a similar structure to a patterned ground shield [14]. The PFD can realize a smaller width of dummy ﬁll or larger spacing between the wire of the spiral inductor and dummy ﬁlls, thus the proposed structure enhances the beneﬁt of the strategy proposed in [13]. The effect of the PFD is evaluated by a three-dimensional (3-D) ﬁeld-solver [15]. The experimental results show that the PFD is effective in improving the maximum

-factor compared with the concentrated square-shaped dummy ﬁll in [13]. The proposed structure suppress the

-factor degradation due to dummy ﬁll by 83% compared with the uniform dummy ﬁll and by 60% compared with the concentrated square-shaped dummy in [13]. The contributions of this paper is the proposal of dummy ﬁll structure specialized to enhance the high-frequency characteristics of spiral inductors. Section II explains the effect of dummy ﬁlls. Section III introduces the proposed dummy ﬁll structure. Section IV describes the evaluated spiral inductor, and Section V shows experimental results. Section VI concludes the discussion.

II. IMPACT OF DUMMY FILLS ON SPIRAL INDUCTORS

Here, we explains the fundamentals of dummy ﬁlls and its impact on spiral inductors. We ﬁrst illustrate the metal density

0018-9480/$25.00 © 2008 IEEE Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:23:26 UTC from IEEE Xplore.  Restrictions apply.

---

<!-- Page 2 -->

3218 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 56, NO. 12, DECEMBER 2008

Fig. 1. Thickness variation by erosion in the CMP stage.

Fig. 2. Dummy ﬁlls and density check window.

rule and why dummy ﬁlls are required. Then, the impact on the high-frequency characteristics of spiral inductors is described.

A. Metal Density Rule and Dummy Fill

In recent fabrication processes, the process variation has become a serious problem, and one of the causes of the variation is the CMP stage. Fig. 1 shows the thickness variation in the CMP stage. Since silicon-dioxide is more rigid than copper wire, the thickness of the sparse area becomes thicker and that of the dense area becomes thinner. To prevent this thickness variation, the metal density is required to be within a certain density. However, it is difﬁcult to achieve the required density by the usual signal wires, thus ﬂoating dummy ﬁlls are used to adjust the metal density. Fig. 2 shows the top view of dummy ﬁlls. In most cases, the metal density is checked in each density check window, thus even small empty areas have to be ﬁlled by dummy ﬁlls. The size of the window is typically 100

m square and is smaller than the diameter of most of the spiral inductors. Therefore, we have to insert dummy ﬁlls around the spiral inductors.

B. Effect on the Performance of Spiral Inductors

Dummy ﬁlls do not change the interconnection, however, they affect the electrical performance of spiral inductors. Fig. 3 shows the coupling between the wire and the dummy ﬁlls. One of the signiﬁcant effects of the dummy ﬁll is capacitance. The dummy ﬁlls increase the wire capacitance [2], [3]. From the viewpoint of the spiral inductor, increase in the capacitance reduces the self-resonant frequency. Additionally, as the frequency becomes higher, the eddy current in the dummy ﬁll becomes signiﬁcant. The eddy current increases loss and the magnetic coupling between the signal current and the eddy current decreases the wire inductance. According to [5], the wire resistance increases by 20% at 50 GHz. Therefore, in

Fig. 3. Electromagnetic coupling between the wire and dummy ﬁlls.

Fig. 4. Square-shaped dummy ﬁlls.

high frequencies where the eddy current becomes signiﬁcant, dummy ﬁlls degrade the quality factor of the spiral inductors.

III. DUMMY FILL STRUCTURE FOR SPIRAL INDUCTORS

Here, we describe the structure of dummy ﬁlls for spiral inductors. Conventionally, square-shaped dummy ﬁlls are commonly used. Conventional square-shaped dummy ﬁll is a reasonable structure to ﬁll irregular sparse areas. In this paper, a dummy ﬁll structure specialized to spiral inductors is also discussed.

A. Square-Shaped Dummy Fill (Conventional Structure)

As shown in Fig. 2, square-shaped dummy ﬁll is commonly used for dummy ﬁll insertion. In typical cases, square-shaped dummy ﬁlls are inserted uniformly to keep the metal density in a certain range. An example of square-shaped dummy ﬁlls is shown in Fig. 4. The design parameters are the width

and the spacing

. The metal density is expressed as

metal density

%

(1)

In [13], insertion methods of square-shaped dummy ﬁlls are evaluated. From [13], the dummy ﬁlls adjacent to interconnect have a strong impact on the

-factor and self-resonant frequency. Thus, the work in [13] proposes a “concentrated pattern,” shown in Fig. 5. The concentrated dummy ﬁlling has a dummy-less region near the interconnect of the spiral inductor. To meet the required metal density, this method has a high-density region at the center of the spiral inductor.

B. Patterned Floating Dummy Fill

In [13], square-shaped dummy ﬁll is discussed. The key idea of [13] is the dummy-less region. As the density of the high-den-

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:23:26 UTC from IEEE Xplore.  Restrictions apply.

![Thickness variation by erosion in the CMP stage.](./figures/figure_01.png)

![Electromagnetic coupling between the wire and dummy ﬁlls.](./figures/figure_03.png)

![Square-shaped dummy ﬁlls.](./figures/figure_04.png)

![Dummy ﬁlls and density check window.](./figures/figure_02.png)

---

<!-- Page 3 -->

TSUCHIYA AND ONODERA: PFD FOR ON-CHIP SPIRAL INDUCTOR CONSIDERING THE EFFECT OF DUMMY FILL 3219

Fig. 5. Concentrated dummy ﬁll insertion in [13].

Fig. 6. Structure of PFD.

sity region becomes higher, the area of the dummy-less region becomes larger. However, the metal density of square-shaped dummy ﬁll is expressed by (1) and the maximum density is not high because the maximum width

and minimum spacing

is limited. Therefore, it is expected that the

-factor and the self-resonant frequency can be improved by specialized dummy ﬁll structures. This paper proposes PFD shown in Fig. 6. As shown in Fig. 6, the PFD has a similar structure to a patterned ground shield [14]. To prevent eddy current, the PFD has slits orthogonal to the interconnect of the spiral inductor. The difference in the patterned ground shield is that each piece of the pattern is ﬂoating metal. The design parameters of PFD are the width

and the spacing

. When the area of the high-density region is large, the metal density of a patterned ﬂoating structure is approximately expressed as

metal density

%

(2)

Fig. 7 shows the comparison of the maximum density between conventional square-shaped dummy ﬁll and PFD. The spacing

is changed. From Fig. 7, PFD can achieve higher density at the same width

is ﬁxed to 1

m and the width

. When the maximum width

is limited to a certain value, PFD can realize higher density. That means PFD can ensure a larger dummy-less region. When the required density of the high-density region is ﬁxed, PFD can use smaller width

for ﬂoating metals. Eddy current in ﬂoating metals decreases as the width

becomes smaller. Therefore, the PFD is effective to improve the

-factor and the self-resonant frequency of spiral inductors.

Fig. 7. Comparison of the maximum density between square-shaped dummy ﬁll and PFD.

Fig. 8. Top view of the spiral inductor.

IV. SIMULATION SETUP

To verify the effect of dummy ﬁll structure, a spiral inductor with various dummy ﬁll structures is evaluated by a 3-D ﬁeld solver. Here, we describe the structure of the spiral inductor and the assumed metal density rule under discussion.

A. Basic Structure of a Spiral Inductor

The basic structure of the spiral inductor is shown in Figs. 8 and 9. Fig. 8 shows the top view of the spiral inductor. The diameter is 100

m and the number of turns is 2.5. The line width and the spacing are 4 and 1

m, respectively. The thickness and the height from the substrate are shown in Fig. 9. We assume that the 65-nm process is a loadmap [1]. The electrical characteristics of the spiral inductor are shown in Fig. 10. The characteristics are evaluated by a 3-D ﬁeld-solver [15]. As shown in Fig. 10, the inductance is 1.8 nH, the maximum

-factor is 11.8 at 28 GHz, and the self-resonant frequency is 46 GHz.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:23:26 UTC from IEEE Xplore.  Restrictions apply.

![Concentrated dummy ﬁll insertion in [13].](./figures/figure_05.png)

![Comparison of the maximum density between square-shaped dummy ﬁll and PFD.](./figures/figure_07.png)

![Structure of PFD.](./figures/figure_06.png)

![Top view of the spiral inductor.](./figures/figure_08.png)

---

<!-- Page 4 -->

3220 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 56, NO. 12, DECEMBER 2008

Fig. 9. Cross section of the interconnect structure.

Fig. 10. Frequency characteristics of the spiral inductor without dummy ﬁlls.

B. Metal Density Rule and Size of the High-Density Region

As a restriction of metal density, this paper assumes that the minimum metal density is 20% and the size of the density check window is 100

m square. The dummy ﬁll is designed to satisfy this density rule. The top view of the spiral inductor and the high-density region are shown in Fig. 11. The size of the highdensity region

is decided by the following equation:

(3)

where

is the minimum metal density required by the density rule, and

is the size of the density check window,

is the metal density in the high-frequency region. The clearance

means the distance between the high-density region and the interconnect of the spiral inductor. In this paper, the window size

m and 20%, respectively. The density

and the required density

are ﬁxed to 100

depends on the structure of the dummy ﬁll. The structures evaluated in this paper are summarized in Table I. The spacing

is changed. The highest density

is ﬁxed to 1

m and the width

means that the

Fig. 11. Density check window and the size of the high-density region.

TABLE I EVALUATED DUMMY FILL STRUCTURES

dummy ﬁll is one square plate (44

m) and the structures of the square-shaped dummy ﬁll and the PFD are exactly the same. The experimental results are described in Section V.

m

44

V. EXPERIMENTAL RESULTS

Here, we show the experimental results. The spiral inductors with dummy ﬁll described in Section IV are evaluated by a 3-D ﬁeld-solver[15]. The maximum

-factor and the self-resonant frequency are shown in Figs. 12 and 13, respectively. In Figs. 12 and 13, “PFD” means the proposed patterned ﬂoating dummy, “Square-shaped” means the concentrated square-shaped dummy proposed in [13], “w/ uniform dummy” means the result when square-shaped dummy ﬁll is uniformly placed, and “w/o dummy ﬁll” means the result when no dummy ﬁll is inserted. Fig. 12 shows the relationship between the density

and the

-factor. As shown in Table I, the width of the dummy ﬁll becomes small when the density

is small. Small dummy ﬁlls prevent the eddy current. Thus, as the density

becomes lower, the

-factor becomes higher. On the other hand, as the density

becomes larger. Large clearance makes the magnetic coupling weaker. Thus, the

becomes higher, the clearance

region. Since the size and the clearance affect the

-factor increases in the high

-factor, the change of the

-factor becomes a bathtub curve, as shown in Fig. 12. This trend is common in both PFD and square-shaped dummy ﬁll. However, from Fig. 12, we can see that PFD is superior to the concentrated square-shaped dummy ﬁll. When

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:23:26 UTC from IEEE Xplore.  Restrictions apply.

![Density check window and the size of the high-density region.](./figures/figure_11.png)

![Cross section of the interconnect structure.](./figures/figure_09.png)

![Frequency characteristics of the spiral inductor without dummy ﬁlls.](./figures/figure_10.png)

---

<!-- Page 5 -->

TSUCHIYA AND ONODERA: PFD FOR ON-CHIP SPIRAL INDUCTOR CONSIDERING THE EFFECT OF DUMMY FILL 3221

Fig. 12. Comparison in the maximum Q-factor.

Fig. 13. Comparison in the self-resonant frequency.

the conventional uniform dummy ﬁll is used, the

-factor decreases by 2.02 (17% of the

-factor without dummy ﬁll). The concentrated square-shaped dummy ﬁll suppress the

-factor degradation to 0.85 (7.2%). The proposed PFD can suppress the

-factor degradation to 0.34 (2.9%). In other words, the proposed PFD structure suppress the

-factor degradation due to dummy ﬁll by 83% compared with the uniform dummy ﬁll and by 60% compared with the concentrated square-shaped dummy in [13]. From Fig. 13, the self-resonant frequency decreases monotonically as the density

becomes small. This is because the self-resonant frequency is affected by the capacitance of the spiral inductor, and the clearance

between the wire and the high-density region is the dominant factor to decide the capacitance. The structure of the dummy ﬁll affects the parasitic capacitance even when the density

is the same. When the density

is high, the difference between the PFD and the square-shaped dummy ﬁll is small. When the density

is low, the parasitic capacitance of the square-shaped dummy ﬁll becomes larger as the frequency becomes higher. Thus, in the region where the density

is small, the self-resonant frequency of the PFD is higher than that of the square-shaped ﬁll. Please note that the result in Fig. 13 is evaluated with dummy ﬁlls only in the M9 layer shown in Fig. 9. If all metal layers are ﬁlled by dummy ﬁlls, the parasitic capacitance becomes larger and the self-resonant frequency shifts lower.

Fig. 14. Comparison of the frequency characteristics of the Q-factor.

Fig. 15. S

of the spiral inductors.

Fig. 16. S

of the spiral inductors.

Fig. 14 shows the

-factor of several cases in Table I. The

-parameters are shown in Figs. 15 and 16. The line “PFD

is used. This structure achieves the highest

” is the case in which the minimal

-factor. The line “

is used. In this case, the dummy ﬁll is one large ﬂoating plate. As shown in Fig. 13, this structure can achieve the highest self-resonant frequency. From the discussion above, there are two choices in the dummy ﬁll design. One is the PFD with the smallest

” is the case in which the highest

. This design achieves the highest

-factor. On the other hand, the self-resonant frequency is the lowest. If the higher self-resonant

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:23:26 UTC from IEEE Xplore.  Restrictions apply.

![Comparison of the frequency characteristics of the Q-factor.](./figures/figure_14.png)

![Comparison in the maximum Q-factor.](./figures/figure_12.png)

![S](./figures/figure_15.png)

![Comparison in the self-resonant frequency.](./figures/figure_13.png)

![S](./figures/figure_16.png)

---

<!-- Page 6 -->

3222 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 56, NO. 12, DECEMBER 2008

frequency is required, the PFD or the square-shaped with the largest

is effective, as the large clearance decreases the parasitic capacitance and the self-resonant frequency becomes higher.

VI. CONCLUSION

A dummy ﬁll structure specialized to spiral inductors, called patterned ﬂoating dummy ﬁll, is proposed. Due to the eddy current in the dummy ﬁlls, dummy ﬁll affects not only the capacitance but also the

-factor of spiral inductors. To reduce these performance degradations, concentrated insertion of dummy ﬁll is an effective strategy. The PFD enables higher density, small dummy width, and large clearance between the wire of the spiral inductors and the high-density region. The effect of the PFD is evaluated by a 3-D ﬁeld-solver. The experimental results shows that the PFD can reduce the

-factor degradation by 83% compared with the conventional uniform dummy ﬁll and by 60% compared with concentrated square-shaped dummy ﬁll.

REFERENCES

[1] International Technology Roadmap for Semiconductors 2005 Edition. San Jose, CA: Semiconductor Ind. Assoc., 2005. [2] K.-H. Lee, J.-K. Park, Y.-N. Yoon, D.-H. Jung, J.-P. Shin, Y.-K. Park, and J.-T. Kong, “Analyzing the effects of ﬂoating dummy-ﬁlls: From feature scale analysis to full-chip rc extraction,” in Tech. Dig. Int. Electron Devices Meeting, 2001, pp. 31.3.1–31.3.4. [3] A. Kurokawa, T. Kanamoto, T. I. A. Kasebe, C. W. Fong, T. Kage, Y. Inoue, and H. Masuda, “Dummy ﬁlling methods for reducing interconnect capacitance and number of ﬁlls,” in Proc. Int. Symp. Quality Electron. Design, Mar. 2005, pp. 586–591. [4] A. Tsuchiya and H. Onodera, “Analytical estimation of interconnect loss due to dummy ﬁlls,” in Proc. 15th Topical Meeting Elect. Performance Electron. Packaging, Oct. 2006, pp. 149–152. [5] A. Tsuchiya and H. Onodera, “Measurement of interconnect loss due to dummy ﬁlls,” in Proc. 11th IEEE Workshop on Signal Propagation on Interconnects, May 2007, pp. 241–244. [6] L. Nan, K. Mouthaan, Y.-Z. Xiong, J. Shi, S. C. Rustagi, and B.-L. Ooi, “Experimental characterization of the effect of metal dummy ﬁlls on spiral inductors,” in Proc. IEEE Radio Frequency Integrated Circuits (RFIC) Symp., Jun. 2007, pp. 307–310. [7] J.-H. Chang, Y.-S. Youn, H.-K. Yu, and C.-K. Kim, “Effects of dummy patterns and substrate on spiral inductors for sub-micron RF ICs,” in 2002 IEEE MTT-S Int. Microw. Symp. Dig., Jun. 2002, pp. 529–532. [8] F. Zhang, C.-F. Chu, and P. Kinget, “Voltage-controlled oscillator in the coil,” in Proc. IEEE Custom Integrated Circuits Conf., Sep. 2005, pp. 587–590.

[9] C. Detcheverry, W. van Noort, R. Hoofman, L. Tiemeijer, V. H. Nguyen, G. Verheyden, P. Bancken, R. Daamen, and R. Havens, “The effect of copper design rules on inductor performance,” in Proc. 33rd Conf. Eur. Solid-State Device Res., Sep. 2003, pp. 107–110. [10] H. Jiang, Y. Wang, J.-L. A. Yeh, and N. C. Tien, “On-chip spiral inductors suspended over deep copper-lined cavities,” IEEE Trans. Microw. Theory Tech., vol. 48, no. 12, pp. 2415–2423, Dec. 2000. [11] C. A. Chang, S.-P. Tseng, J. Y. Chuang, S.-S. Jiang, and J. A. Yeh, “Characterization of spiral inductors with patterned ﬂoating structures,” IEEE Trans. Microw. Theory Tech., vol. 52, no. 5, pp. 1375–1381, May 2004. [12] K. Kang, J. Shi, S. C. Rustagi, L.-W. Li, K. Mouthaan, W.-Y. Yin, and S. Zouhdi, “On-chip vertical tapered solenoid inductor with high self-resonance frequency,” Electron. Lett., vol. 43, no. 16, pp. 867–869, Aug. 2007. [13] A. Tsuchiya and H. Onodera, “Dummy ﬁll insertion considering the effect on high-frequency characteristics of spiral inductors,” in IEEE MTT-S Int. Microw. Symp. Dig., Jun. 2008, pp. 787–790. [14] C. P. Yue and S. S. Wong, “On-chip spiral inductors with patterned ground shields for Si-based RF ICs,” IEEE J. Solid-State Circuits, vol. 33, no. 5, pp. 743–752, May 1998. [15] “HFSS Manual,” Ansoft Corporation, Pittsburgh, PA, 2001.

Akira Tsuchiya (M’05) received the B.E., M.E., and Ph.D. degrees in communications and computer engineering from Kyoto University, Kyoto, Japan, in 2001, 2003, and 2005, respectively. Since 2005, he has been an Assistant Professor with the Department of Communications and Computer Engineering, Graduate School of Informatics, Kyoto University. His research interest includes modeling and design of on-chip passive components of high-frequency CMOS, and high-speed analog circuit design. Dr. Tsuchiya is a member of the Institute of Electrical, Information and Communication Engineers (IEICE), Japan, and the Information Processing Society of Japan (IPSJ).

Hidetoshi Onodera (M’87) received the B.E., M.E., and Dr. Eng. degrees in electronic engineering from Kyoto University, Kyoto, Japan, in 1978, 1980, and 1984, respectively. Since 1983, he has been an Instructor (1983–1991), an Associate Professor (1992–1998), and a Professor (1999–) with the Department of Communications and Computer Engineering, Graduate School of Informatics, Kyoto University. His research interests include computer-aided-design for integrated circuits and analog and mixed analog–digital circuits design. Dr. Onodera is a member of the Institute of Electrical, Information and Communication Engineers (IEICE), Japan, and the Information Processing Society of Japan (IPSJ), and the Association for Computing Machinery.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:23:26 UTC from IEEE Xplore.  Restrictions apply.
