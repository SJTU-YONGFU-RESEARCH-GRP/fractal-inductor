<!-- Page 1 -->

# High Q Microwave Inductors in CMOS Double-Metal Technology and Its Substrate Bias Effects for 2 GHz RF ICs Application

Min Park, Cheon So0 Kim, Jong Moon Park, Hyun Kyu Yu, and Kee So0 Nam

Semiconductor Technology Division, Electronics and Telecommunications Research Institute, 16 1 Kajong-Dong, Yusong-Gu, Taejon 305-350, KOREA

.- Abstract

This paper presents the high quality factor (Q)

k microwave inductors (up to 20) fabricated on high-resistivity . - - substrate with thick-metal layer integrated by using only CMOS double-metal interconnection technology for 2 GHz RF ICs applications. The quality factor Q of 20.1 at 3.25 GHz for 11.9 nH-inductor has been achieved. And we first report the low-loss substrate bias technique to improve the Q of inductors.

## Introduction

The integration of RF ICs on silicon is one of the most challenging tasks for the growing markets of wireless communications El, 21. The use of CMOS technology presents a difficult task, particularly in the integration of inductors without sacrificing the quality factor (Q) due to substrate losses [3]. Therefore many approaches deviate from the conventional silicon integration processes. Recently, multi-metal layer of AI interconnects and Cu-damascene VLSI interconnects were used to achieve high Q-values [4, 51. In our earlier work, we took advantage of high resistivity of substrate to reduce the substrate losses [6], and the effects of geometric dependences of the Q and inductance (L) at 2 GHz [7]. In the addition of high resistivity silicon substrate, we adapted thick metal process and low-loss substrate process in order to increase the performance of inductors. The adoption of a thick-metal layer will give promise to increase the Q even more and to enter the domain govemed by discrete inductors, and to enhance the performance of RF ICs. In this paper, we present the high Q inductors fabricated on low-loss substrate by employing thick-metal process and substrate bias effect to improve the Q of inductors only using CMOS double-metal process technology.

Inductor Fabrication Process

I n-well 1 p-wel~ p-Si:>2000 R.cm I I

PMOS NMOS Spiral Inductor

I n-well I, p-wel~ gSi:>2000 Q.cm

Fig. 1 .  Thick-metal inductor fabrication process scheme.

TABLE I Process parameters of the metal interconnection Metal structure [TiW/AIl %Si/TiW)

Metal II I Metal Total Metal Substrate Substrate Substrate Spacing layers Thickness Resistivity in Coil (T) fH1) (H2)

Metal I I

Spacing

M2 1.1 pm (Ti) 2 U . c m 1.2 pn 2.0 pm 2.1 pm (T2)

3.1 pm (T3) 16 - 22 R.cm

TABLE I1

Layout dimension of the test Inductors.

IND-A IND-6

C3006c B2002c C1002d B1002e C1002e

Inner

# 3.3.1

A standard CMOS technology with the double-metal of Area (pm2) 376x376 232x232 240x240 248x248 288x288

TiWIAl- l%Si/TiW interconnects was used to fabricate Diameters(u) 100 pm 60 pm 100 pm 60 pm 100 pm various structures spiral inductors [6, 81. The thick-metal NO, (N) 4 6 6 a process for the fabrication of spiral inductor is shown in Fig. Metal width (w) 30 pm 20 pm 10 pm 10 pm 10 pm 1. To evaluate of the substrate bias effect, we used two kinds Metalspacing (S) 6pm 2pm 2pm 2pm 2pm

0-78034100-7/97/$10.00 0 1997 IEEE IEDM 97-59

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:19:38 UTC from IEEE Xplore.  Restrictions apply.

![Thick-metal inductor fabrication process scheme.](./figures/figure_01.png)

---

<!-- Page 2 -->

of 625-pm-thick p-type silicon wafers with the low resistivity of 16 - 22 Q.cm and high resistivity of 2 kQ.cm, respectively. To reduce metal resistance of A1 interconnects, we adopted the thick-metal using an oxide layer as a hard photo mask during metal etching process. The etch selectivity between metal and oxide layer was obtained above 10: 1. The parameters of the interconnect processes are described in Table I. For comparisons with previous report, the dimensions of the fabricated inductors are listed in Table 11. S-parameters were measured on using on-wafer RF probes and a HP85 10B Network Analyzer [7].

0 0 V A Meas&,] Simul.[S,,] Meas.[S,,] Simul.[S,,]

Fraquancp 0.75 t o  10.0 CHr

Fig. 2. Smith chart with measured and simulated SII, SII parameters of circular spiral inductor (SC1002e) fabricated on 2 Kn.cm Si substrate with 4.1 pm-thick metal.

0 2 4 6 8 FREQUENCY (GHz)

Fig. 3. The Q as a function of frequency for circular spiral inductors fabricated on 2 K0.cm Si substrate with various kinds of metal thickness.

BO-IEDM 97

Results and Discussion

Two-port S-parameters measurements were performed for inductor characterization (Fig. 2.). Measurements up to 20 GHz were carried out and the calculation of the deembedding was accurately performed by subtracting Yparameters of "open" pad pattern fiom the inductors [7, 91. Fig. 3 shows the frequency response of Q of circular spiral inductors SC 1002e-structure. The Q increases with the frequency up to the peak value, and drops at higher frequencies. With increase of metal thickness, the maximum quality factor (Q,,,) increases up to 20.1 at 3.25 GHz with 4.1 pm thick-metal. It becomes apparent fiom Fig. 3. that the slop of Q at very low frequency depends to first order on the series resistance of the spiral coil and is therefore similar for the four case. Fig. 4 shows the Q,, values drawn versus the inductance for various kinds of inductors fabricated by using thick-metal. IND-A-type inductors have a wide metal width

24

T , , ,I J

20

0 1.1 pin v 21pm

31gm IND-B _ _ _ . _ . _ _ _ . . . . . . . . . . . . ~ ~ '

16

X 4 U=

12

v- . '. ~ ' . . - . . . v-............

e . . . . .  'e" .......... .e. 1

.._ 8l

4 ' " . " ' 1 " ' ' . ' o 2 4 6 a 1 0 1 2 1 4

INDUCTANCE (nH)

Fig. 4. Maximum quality factor (Q,,,,) drawn versus the inductance of different spiral inductors. IND-A-type inductors have a wide metal width and lower number of turns.

Fig. 5. Lumped equivalent circuit for inductor modeling.

## 3.3.2

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:19:38 UTC from IEEE Xplore.  Restrictions apply.

![Smith chart with measured and simulated SII, SII parameters of circular spiral inductor (SC1002e) fabricated on 2 Kn.cm Si substrate with 4.1 pm-thick metal.](./figures/figure_02.png)

![Maximum quality factor (Q,,,,) drawn versus the inductance of different spiral inductors. IND-A-type inductors have a wide metal width and lower number of turns.](./figures/figure_04.png)

![The Q as a function of frequency for circular spiral inductors fabricated on 2 K0.cm Si substrate with various kinds of metal thickness.](./figures/figure_03.png)

![Lumped equivalent circuit for inductor modeling.](./figures/figure_05.png)

---

<!-- Page 3 -->

0 2 4 6 8 FREQUENCY (GHz)

Fig. 6. Measured and modeled Q as a function of frequency using the equivalent circuit for the 4.1 pm-thick metal circular spiral inductor.

TABLE I11 Electrical characteristics of the inductors.

T2 112.9/5.25 2.97 3.87 8.0 114.1/11.25 1 9 4 4.58 4.2

T3 1135/5.25 2.98 2.60 9.3 117.6/11.25 1.96 4.34 3.4

B1002e C1002e I I I GHz [ (;;) [ (n) !1=2GHzl GHz j (nH) j (n) 11=2GHz

6.813.5 19.03 5.4 16.5/2.75 13.17 22.75 5.8

T2 110.713.25 8 9 4 10.96 8 9  I 10.213 0 13.20 14.54 9.1

15.9/3.25 13.19 10.10 12.9

14.5/3.25 8.88 8.90 11.2

SciOO2e (Circular type)

T1 I GHz j (nH) i (0) /f=2GHzl GHz j (nH) j ($2) /f=2GHz

C1002d

O,.,atf/j L R j 0

R 1 0

7.4/5.0 6.86 14.62 5 2 I 8 4/3.25 12.30 20.91 6.7

i: I10.5/5.5 6.90 12,4 6.3

11.8/2.75 11.97 10.94 10.5

15.313 25 11.98 7.89 14.0

12 2/3.75 6.92 6.55 9.9

for number of 4 tuims described in Table 11. The Qmax increases with the iincrease of metal thickness. A similar improvement of Q for IND-B-type inductor was observed . It is obvious from the results that the increase in metal thickness translates into a higher Q,, over this range of inductances. For each inductor area and metal width, there is an obvious trend that small inductances show the high Qmax and strong variation. The variatilon of Q,, versus inductance, however, is smaller for the small-area IND-B -type inductor with higher number of aims. This trend is different from the results of multi-level Cu-interconnect process, which has large size of inductors with small number of tums [5]. The frequency dependence of the Q can be modeled with good accuracy by using the lumped-element model in Fig. 5 , as shown in Fig. 6. In the equivalent circuit, L and R represent the series inductance and resistance, respectively.

C, models the fringing capacitance between the metal lines. C, and C, represent the capacitance between the metal layer and the grounded substrate, and R, and R2 model the resistance associated with the substrate losses [6]. Fig. 6 shows the measured and modeled Q by fitting the lumped equivalent circuit model in Fig. 5. The electrical characteristics of the inductors are shown in Table 111. With increasing the metal thickness, the Q of inductors improved due to the reduction of inductor resistance R. We obtained high Q values from 9.3 to 14 at 2 GHz for 3.1 pm thick-metal inductor and the inductance values from 2.98 to 13.19 nH, respectively. In addition to thick-metal process, we first introduce the substrate bias technique in order to obtain high Q inductor. The reverse bias voltage (Vrev) was applied to n+ region around conventional rectangular spiral inductor as shown in Fig. 7. The depletion width of 2 KQ.cm Si substrate is about 34 pm at V, = 5 V. As the increase of reverse bias voltage, the depletion region under the inductor metal coil layer

(a) Conventional inductor

(b) Substrate bias inductor

Fig. 7. Micro photo images of inductor for the evaluation of substrate conversion effects. Bias voltage are connected in the region of n+.

n d.3.3 IEDM 97-61

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:19:38 UTC from IEEE Xplore.  Restrictions apply.

![Measured and modeled Q as a function of frequency using the equivalent circuit for the 4.1 pm-thick metal circular spiral inductor.](./figures/figure_06.png)

![Micro photo images of inductor for the evaluation of substrate conversion effects. Bias voltage are connected in the region of n+.](./figures/figure_07.png)

---

<!-- Page 4 -->

2 '  " " " ' I . I ' ' 0 2 4 6 8 1 0 1 2 BIAS VOLTAGE (v)

Fig. 8. Maximum quality factor (Q,,,,) drawn versus the bias voltage with two kinds of spiral inductor.

R,ub 2 Kc): cm

## 40 W 0 30 -

VR" 12VOlt 50 2 C

8 -

. Measured

6 -

## 2 20 2 n 10 z

4 -

2 -

. ' 1 0 0 1 2 3 4 5 6 7 FREQUENCY (GHz)

Fig. 9. Measured and modeled Q of rectangular spiral inductor as a function of frequency using the equivalent circuit for the 1.1 Fmthick metal.

increases and enhances the substrate resistance. So, this new challengeable method is more attractive for high resistivity substrate. Fig. 8 shows the Q,,, versus bias voltage with two kinds of silicon substrate. In the case of high-resistivity substrate, the Q values increase up to 30 % with increasing of the reverse bias voltage and the variation of Q,, is sensitive at low bias voltage. It is obvious that the depletion width of high-resistivity substrate is larger than that of low-resistivity substrate. In order to explain the substrate bias effect, the equivalent circuit parameters for inductors with different bias condition were analyzed. Fig. 9 shows the comparison between the measured and modeled Q for the 1.1 pm thickmetal inductor at V, = 12 V, showing a good agreement. The element parameters of the equivalent circuit describing the inductor with various bias condition are listed in Table IV. As shown in table IV, the substrate resistance of inductor increases with the increase of bias voltage. It is obvious from the results that the substrate resistance of inductor

62-IEDM 97

TABLE IV Summary of performance parameters and equivalent circuit lumped-element data for inductors with various bias condition.

are dominant factor to increase the Q of inductor due to the depletion width variation under the inductor metal coil layer.

## Conclusion

We fabricated the high Q microwave inductors by using thick-metal process with CMOS double-metal technology foi 2 GHz RF ICs applications. The high Q of 20.1 at 3.25 GHI was achieved for the inductor with 4.1 pm thick-metal on the high-resistivity Si wafer of 2 KOcm, using only the CMOS double-metal process, which is comparable with previou: results using Cu-damascene interconnect technology. We alsc studied the low-loss substrate bias effects on the Q ol inductors. In the performance of the quality factor, more thar 30 % of the enhancement is achieved in the substrate bia: condition.

Acknowledgment

The authors would like to thank Mr. S. J. An for hi: technical contributions. They also appreciate the assistancc from all members of Silicon RF IC Group in ETRI. This work was supported by the Ministry of Information anc Communications, Korea.

## References

N. Camiller et al., IEEEMTi-SInt. Microwave Symp. Dig., 1993, pp

545-548.

R. Schneiderman, Microivaves & W, pp. 3 1-36. Oct. 1994. N.M. Nguyen et al., IEEE J. Sol. St. Circuits, pp. 123-127, Vol. 27 1992. J. N. Burghartz et al., IEEE Trans. Microwave and Theory Tech., Vol

44,No. 1, pp. 100 - 104, 1996.

J .  N. BurghartzetaL,Techn. Dig. IEDM, 1996, pp. 99-102. M. Park et al., IEEE Microwave and Guided Wave Lett. Vol. 7, No. 2 pp. 45-47, Feb., 1997. M. Park et al., IEEE A477-S Int. Microwave Symp. Dig., June 1997

pp. 129-132.

M. Park et al., Electronics Lett. Vol. 32, No. 18, pp. 1731-1732, Aug 1996. P. J. van Wijnen et al., IEEE Bipolar Circuits and Technol. Meet.

1987, pp. 70-73.

## 3.3.4

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:19:38 UTC from IEEE Xplore.  Restrictions apply.

![Maximum quality factor (Q,,,,) drawn versus the bias voltage with two kinds of spiral inductor.](./figures/figure_08.png)

![Measured and modeled Q of rectangular spiral inductor as a function of frequency using the equivalent circuit for the 1.1 Fm- thick metal.](./figures/figure_09.png)
