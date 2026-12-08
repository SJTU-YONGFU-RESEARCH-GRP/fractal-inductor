<!-- Page 1 -->

IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 53, NO. 6, JUNE 2005 1883

# An On-Chip Vertical Solenoid Inductor Design for Multigigahertz CMOS RFIC

Hau-Yiu Tsui, Member, IEEE, and Jack Lau, Member, IEEE

Abstract—This paper presents a compact and high-quality on-chip vertical solenoid inductor design. By taking advantage of an ever increasing number of metal layers in the modern CMOS process, the proposed structure can continuously reduce the inductor area and increase the quality factor (QF) and self-resonant frequency (SRF). Experimental results show that, compared to the 4.1-nH planar spiral inductor using a six-metal layer process, the 4.8-nH vertical solenoid inductor approximately gives a 20% increase in the maximum QF and 50% increase in the SRF, but only occupies 20% of the area. A detailed design methodology for the optimal inductor geometry will be explained. Using a standard six-metal layer CMOS process, simulation results indicate that an inductor with a 40-

m metal width should be used for an ampliﬁer load, which requires 30% frequency tuning range at 5.2 GHz. An additional 7.8-dB signal gain can be obtained if the frequency tuning range requirement is reduced by one-half. Furthermore, to help the designers’ decision, contour plots will be presented as a guideline. Lastly, several design guidelines will be presented.

m radius and 10-

Index Terms—CMOS analog integrated circuits, inductors, quality factor (QF).

I. INTRODUCTION T ECHNOLOGICAL advances in CMOS process offer some interesting possibilities for RF circuit designers [1]–[3]. Some circuits that would have to be done with GaAs monolithic microwave integrated circuits (MMICs), for instance, are now possible in CMOS. Yet, while the transistor speed has been improving signiﬁcantly, fuller integration of RF integrated circuits (RFICs) is often retarded by the absence of high-quality and area-efﬁcient on-chip passive components. While the gate length of the transistors shrinks with increasingly advance process, the size of the on-chip inductors do not. Planar inductors that are commonly used occupy a signiﬁcant portion of the precious dies. At the same time, the quality factor (QF) of on-chip inductors is greatly limited by the conductive silicon substrate—a problem that the low-loss substrate in GaAs technology does not have to deal with as much. While solutions such as that of the patterned ground shield (PGS) [4] and careful layout [5] have been reported, implementations using them are still challenging. The lack of efﬁ- cient simulation tools and design rules for these solutions would

Manuscript received June 2, 2004; revised January 15, 2005. This work was supported by the Research Grant Council of the Hong Kong Government. H.-Y. Tsui was with the Department of Electrical and Electronic Engineering, The Hong Kong University of Science and Technology, Kowloon, Hong Kong. He is now with Supertex Ltd., Kowloon, Hong Kong. J. Lau is with the Department of Electrical and Electronic Engineering, The Hong Kong University of Science and Technology, Kowloon, Hong Kong (e-mail: eejlau@ee.ust.hk). Digital Object Identiﬁer 10.1109/TMTT.2005.848090

make them difﬁcult to use. Other approaches such as reducing parasitics by micromachine have also been demonstrated by researchers [6]–[8]. However, those approaches require extra processing steps, which may increase the cost and reduce the yield. However, accompanying the advanced CMOS lithography process is the increased number of metal layers. As the number of metal layers increases, the height of the top metal layer also increases. An on-chip transmission line using a top metal layer was proposed to replace the on-chip inductor for future tens of gigahertz applications [9], [10]. However, even at that high of a frequency, the size of the on-chip transmission line is still extreme large and is not attractive to low-cost applications. The performance of the conventional on-chip planar spiral inductor using a top metal layer only will also be improved as it moves away from the lossy substrate. The inductor series resistance can be reduced by connecting several metal layers in parallel [11]. The improvement in these two cases is roughly proportional to the

is the number of metal layer. On the other hand, if we connect all the metal layers in series to construct the inductor [12]–[14], the inductance will be increased as

where

for a ﬁxed inductor size. As the inductance is roughly proportional to the radius of the inductor coil [15], the inductor size can be reduced as

for a ﬁxed inductance. The remaining work is to show how to construct the inductor in a way such that the QF and self-resonant frequency (SRF) will not be degraded. In this paper, we will discuss the design and performance of a simple vertical solenoid structure [16]. Unlike the horizontal solenoid inductors [17], [18], which require special process and low-resistance vertical connection, this vertical structure using standard CMOS process offers a compact design without compromising the QF and SRF. In addition, this structure takes full advantage of the increased number of metal layer and scales well with the CMOS process in terms of the QF, structure area, and operating frequency. Interestingly, the built-in self-shielding property of the structure eliminates the need of a PGS and, thus, further increases the SRF. The miniature three-dimensional (3-D) inductor structure reported in [14] lacks this important self-shielding property and still suffers from both low QF and low SRF. In this paper, we will also show that the structure allows a larger inductor turns compared to the conventional planar spiral inductor and, thus, takes better advantage of the mutual inductance. The net effect is a larger inductance-to-area ratio. The vertical structure also calls for a shorter metal distance and, thus, reduces the series resistance as well. Lastly, this inductor structure is very simple to design and has only two design parameters, which are coil radius

and metal width

.

0018-9480/$20.00 © 2005 IEEE

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:23:38 UTC from IEEE Xplore.  Restrictions apply.

---

<!-- Page 2 -->

1884 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 53, NO. 6, JUNE 2005

Fig. 1. Equivalent parallel RLC circuit for an inductor. External tuning capacitor C

can be added in parallel to change the resonant frequency of the LC tank.

II. QF DEFINITIONS

The most important ﬁgure-of-merit of the inductor is the QF. The fundamental deﬁnition of the inductor QF is given as

energy stored energy loss in one oscillation cycle

quality factor

(1) Depending on how we deﬁne the energy stored, two different deﬁnitions are commonly used for the inductor QF. We will discuss the ﬁgure-of-merit of the inductor structure using both deﬁ- nitions. For the inductor alone, the energy stored in the magnetic ﬁeld is more important than the energy stored in the electric ﬁeld of parasitic capacitances. This QF or

can be shown [4] as

peak magnetic energy

peak electric energy energy loss in one oscillation cycle

(2)

where

are the impedance and admittance of the inductor, respectively, when one terminal is connected to the ground. The subscripts

and

represent the real and imaginary part of the impedance or admittance. Assume the inductor is modeled by a parallel RLC tank, as shown in Fig. 1, then

and

(3)

(4)

The QF at high frequency can be increased if the parasitic capacitance

is reduced alone. At frequency where peak magnetic energy equals peak electric energy, or

, the QF falls to zero. This frequency is deﬁned as the SRF of the inductor. Beyond this frequency, the inductor no longer behaves as an inductor and becomes useless. When the inductor is used in an LC resonant tank with an external resonant capacitor, as shown in Fig. 1, the parasitic capacitance of the inductor can be treated as part of the tank capacitance. To differentiate the QF in this case from (2), we denote this QF by

, which can be derived from the rate of change of phase at resonance [19]

peak magnetic energy energy loss in one oscillation cycle

(5)

Fig. 2. Cross-sectional view of the conventional planar spiral inductor.

Using the admittance

of the inductor and adding an ideal capacitor in parallel to the inductor, it can be shown that

(6)

In (3), the imaginary part of the admittance is the difference of the amount due to the inductance and capacitance, which is analogous to that the energy stored is the difference of the peak magnetic energy and peak electric energy. However, for the QF deﬁned in (5), only the peak magnetic energy is counted. It is expected that this QF will be equal to the ratio of the imaginary part of the admittance due to the inductance only to the real part of the admittance. Since the capacitance can be separated from the inductance after taking differentiation because they have opposite sign, the derived result in (6) actually agrees with the observation above. Although the QF deﬁned in (5) will not be degraded by the presence of parasitic capacitances, in practice, some frequency tuning is required through varying the value of

. A high QF inductor with large parasitic capacitance leaves no room for external capacitor

and will not be useful in most situation. The choice of which representation of QF to adopt is application dependent. In this paper, both equations will be used for comparison between conventional planar spiral inductors and our proposed vertical solenoid inductors.

III. VERTICAL SOLENOID INDUCTOR

A conventional planar spiral inductor occupies a signiﬁcant portion of the precious RF chip area. As the inductance is proportional to the area enclosed by the coil, increasing the inductance without increasing the area requires special technique. One way to increase the inductance-to-area ratio is by using the mutual inductance of a multiturn coil. For the planar-type inductor, as shown in Fig. 2, the area enclosed by the internal coils gets smaller, as well as their contribution to the total inductance. On the other hand, the magnetic ﬁeld of the inductor induces eddy current in the metal of internal coils [5], [20], [21]. The formation of this eddy current effectively increases the resistance of the metal wire. Thus, for an on-chip planar-type inductor, it is recommended [5] that only a few turns should be used in order to have a high QF, but limited inductance-to-area ratio can be achieved. Our proposed vertical solenoid inductor structure, as shown in Fig. 3, does not have to face this dilemma. On each metal

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:23:38 UTC from IEEE Xplore.  Restrictions apply.

![Equivalent parallel RLC circuit for an inductor. External tuning capacitor C_t can be added in parallel to change the resonant frequency of the LC tank.](./figures/figure_01.png)

![Cross-sectional view of the conventional planar spiral inductor.](./figures/figure_02.png)

---

<!-- Page 3 -->

TSUI AND LAU: ON-CHIP VERTICAL SOLENOID INDUCTOR DESIGN FOR MULTIGIGAHERTZ CMOS RFIC 1885

Fig. 3. Cross-sectional view of the vertical solenoid inductor.

Fig. 4. Simulated QF of 4.8-nH solenoid inductors with a different number of metal layers using EM simulation. The performance of the inductor in terms of QF and SRF, as well as the area occupied improves with the number of metal layers available from the process.

layer, there is only a one-turn inductor coil. All coils are overlapped to each other and are connected in series. Each inductor coil encloses the same amount of area and there is no internal coil. To maximize the utilization of the mutual inductance, all metal layers are used by the inductor. The number of inductor turn is only limited by the number of metal layers available. The current commercially available deep sub-micrometer CMOS process routinely provides nine metal layers. A nine-turn vertical solenoid inductor can be built using this process, which is much more than the number of turns of a common planar spiral inductor. Apart from saving the cost per chip, inductor performance will also be improved along with size reduction. The inductor energy loss from the magnetic coupling to the silicon substrate will be reduced as the area of the inductor is reduced [5]. If the area of the inductor is increased, the magnetic ﬁeld of the inductor will penetrate deeper into the conductive substrate. Consequently, additional eddy current will be generated in the substrate with more energy loss. Since the more the inductor turns, the smaller the total inductor coil length required for a given inductance, the total dc resistance of the inductor will also be reduced. Fig. 4 shows the QF of some 4.8-nH solenoid inductors by a two-and-one-half-dimensional (2.5-D) electromagnetic (EM) simulation1 with a different number of metal layers. The thickness and relative dielectric constant of the oxide between two metal layers is ﬁxed at 0.8

m and 3.9, respectively, after matching the simulation result of the six-turn inductor to the measurement result. The metal width is 14

m for all inductors. The number of inductor turns is equal to the

1HP ADS Momentum, Agilent Technol., Palo Alto, CA, 2003.

Fig. 5. Single-turn stacked inductor can be represented by the distributed model. It has a smaller effective resonant capacitance, as well as higher SRF, as shown by the simpliﬁed ﬁrst-order model. For a ﬁxed inductance, the greater the number of metal layers n, the smaller the metal–metal overlapping capacitance C due to reduced coil radius. As a result, the total capacitance C=n will be reduced even more.

number of metal layers used. The more inductor turns, the higher the inductance-to-area ratio. Simulation results show that the maximum QF is increased, as well as the SRF. From another point-of-view, by using a newer generation of a CMOS process with additional metal layers provided, the inductor performance will be improved and the inductor size will also be downscaled together with the active devices. For example, if one changes the process from a six- to ten-metal layer, the maximum QF of the 4.8-nH solenoid inductor will be increased by 20%, the SRF will be increased by 56%, while the inductor area will be reduced by 63% as the external radius is decreased from 54 to 33

m. The key point for the vertical solenoid inductor to maintain high SRF is to use only one turn on each metal layer. By doing so, the parasitic capacitors between other than the adjacent coils are minimized. Those capacitors will dominate the SRF of the inductor and complicate the inductor modeling. Additional inner coils on the same metal layer are of lower quality and are less efﬁcient anyway, as discussed above. Nonetheless, one may think that the single-turn stacked inductor still suffers from low SRF due to the large inter-metal overlapping capacitance between inductor coils on adjacent metal layers. In fact, this capacitor only resonates with a small inductance of the single coil, as shown by the distributed inductor model in Fig. 5. If we assume that all the RLC tanks, which represent each single coil, are identical, then the equivalent ﬁrst-order model shows that the effective parallel capacitance of the whole inductor is reduced by

-turn inductor. For the planar spiral inductor, without requiring an extra processing step, putting a ground shield underneath the inductor is a simple and effective way to improve the inductor QF. The ground shield minimizes the inductor energy loss due to the electrical coupling to the lossy substrate. Extensive studies have been done by researchers to investigate the impact of different ground shield structures on inductor performance [4], [22], [23]. The basic idea is to build a better ground plane above the lossy substrate ground at the expense of increased parasitic capacitance of the inductor and layout complexity. However, if the inductor has a built-in shielding property, putting a ground shield will no longer be required. As seen in Fig. 3, the inductor coil on each metal layer electrically shields the coil above it from

times for the

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:23:38 UTC from IEEE Xplore.  Restrictions apply.

![Cross-sectional view of the vertical solenoid inductor.](./figures/figure_03.png)

![Single-turn stacked inductor can be represented by the distributed model. It has a smaller effective resonant capacitance, as well as higher SRF, as shown by the simpliﬁed ﬁrst-order model. For a ﬁxed inductance, the greater the number of metal layers n, the smaller the metal–metal overlapping capacitance C due to reduced coil radius. As a result, the total capacitance C=n will be reduced even more.](./figures/figure_05.png)

![Simulated QF of 4.8-nH solenoid inductors with a different number of metal layers using EM simulation. The performance of the inductor in terms of QF and SRF, as well as the area occupied improves with the number of metal layers available from the process.](./figures/figure_04.png)

---

<!-- Page 4 -->

1886 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 53, NO. 6, JUNE 2005

the coil below it. The bottom inductor coil shields the whole inductor from the substrate and effectively function as a ground shield. Notice that the output node of the bottom coil will be connected to the ac ground or virtual ground of the differential circuit. Due to this self-shielding property of the solenoid inductor structure, poly PGS is not required in the vertical solenoid inductor design. It will be shown by the measurement results in Section V that, without using the poly PGS, the degradation in terms of the QF is insigniﬁcant. The SRF, however, will be increased, which will help to improve the tuning range of the LC tank formed. Since the dc resistance of each metal coil is in the order of a single ohm, the contact resistance between two coils should be kept below one-tenth of an ohm in order to minimize its contribution to the total inductor resistance. Assume each metal contact via has a resistance of approximately 10

, then at least 100 contact vias are required for each coil-to-coil connection.

IV. DESIGN EXAMPLE

If all metal layers are used for the inductor connecting in series, then only the metal width and coil radius of the inductor are the design parameters available to the circuit designers. The optimal inductor geometry depends on various factors such as the operating frequency and the tuning range of the resonant frequency. Different design goals will also affect the result. For example, if the inductor is used as a tuned ampliﬁer load, the design goal will be to maximize the tank impedance at resonance in order to increase the ampliﬁer gain and reduce the power consumption. If the inductor is used as a resonator of an oscillator, then the goal will be to maximize the tank QF

in order to suppress the phase noise. In a practical circuit, frequency tuning is required in order to cover the operating frequency range and counter the process variation. Referring to the inductor equivalent circuit with a varactor

can be shown to be

, shown in Fig. 1, the resonant frequency

(7)

where

is the total tank capacitance

(8)

From (7), the frequency tuning range can be found as

(9)

From (8), the relationship between the tuning range of

and

can be found as

(10)

(11)

where

represents the percentage of the total tank capacitance available to the external tuning capacitor. The larger the parasitic capacitance of the inductor, the smaller the

. Combining (9) and (10), we get

(12)

Fig. 6. Contour plot of: (a) the impedance and (b) the QF of the LC tank using solenoid inductors resonating at 5.2 GHz with different metal width and coil radius. The two dashed lines indicate the percentages of total tank capacitance available to the external tuning capacitor. Different design goal leads to different optimal design parameters.

From (12), we can see that, for a given frequency tuning range requirement and a varactor with ﬁxed tuning range available,

will be constrained. Consider that we are going to design an on-chip vertical solenoid inductor using a six-metal layer CMOS process. The inductor will be used for an ampliﬁer or oscillator operating at 5.2 GHz. What will be the geometry of the inductor if the frequency tuning range is no less than 30%? What happens if only 15% of the frequency needs to be tuned? Assume that the CMOS on-chip varactor has 70% tuning range and its QF is much higher than that of the on-chip inductor. Using the contour plots of the simulated LC-tank impedance and LC-tank QF for different coil radius

, as shown in Fig. 6, we can summarize the optimal inductor geometry in Table I. For simplicity, other parasitic capacitance of connecting wires and transistors are ignored. For the case of maximizing the tank impedance, the optimal metal width is approximately 10

and metal width

m for both frequency tuningrange requirements. Larger inductance can be used for the reduced frequency tuning range and 7.8-dB gain increase is expected for the ampliﬁer with the same power consumption. On the other hand, when the tank QF is more critical for the circuit

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:23:38 UTC from IEEE Xplore.  Restrictions apply.

![Contour plot of: (a) the impedance and (b) the QF of the LC tank using solenoid inductors resonating at 5.2 GHz with different metal width and coil radius. The two dashed lines indicate the percentages of total tank capacitance available to the external tuning capacitor. Different design goal leads to different optimal design parameters.](./figures/figure_06.png)

---

<!-- Page 5 -->

TSUI AND LAU: ON-CHIP VERTICAL SOLENOID INDUCTOR DESIGN FOR MULTIGIGAHERTZ CMOS RFIC 1887

TABLE I OPTIMAL INDUCTOR GEOMETRY FOR DIFFERENT DESIGN SPECIFICATIONS, f

= 5:2 GHz

Fig. 7. Optimal inductor geometries for the maximum LC-tank impedance and maximum LC-tank QF at 5.2 GHz under the constrain of a ﬁxed percentage of total tank capacitance available to the external tuning capacitor.

performance, such as the phase noise of an oscillator, the resulting inductors will have smaller inductances (smaller radius) and lower wire resistances (larger metal width). Similarly, with the relaxed frequency tuning range requirement, a 5-dB phase noise reduction is expected for the oscillator when it is operating in a current-limited regime. Optimal combinations of the inductor coil radius and metal width for the two different goals are plotted in Fig. 7.

V. EXPERIMENTAL RESULTS

To demonstrate that our proposed vertical solenoid inductor structure has improved performance compared to the conventional planar spiral inductor, both vertical solenoid inductors and planar spiral inductors have been fabricated on the same chip using a standard 0.18-

m six-metal-layer bulk CMOS process. A simple poly PGS structure similar to [4] was also included for some inductors to investigate the effect of PGS on the inductor performance. Fig. 8 shows the die photographs of both vertical solenoid inductors and planar spiral inductors with poly PGS. The size of the vertical solenoid inductors are signiﬁcantly smaller than the planar spiral inductors with similar inductance. Fig. 9(a) shows the QF using (2) for 4.8-nH vertical solenoid inductors and 4.1-nH planar spiral inductors. Both inductors have either poly PGS or nwell underneath. The poly PGS improves the maximum QF of the spiral inductor signiﬁcantly, as expected. For the case of the solenoid inductor, it turns out that

Fig. 8. Die photographs of: (top) vertical solenoid inductors and (bottom) planar spiral inductors. Poly PGS is used underneath the inductor.

Fig. 9. Measured QFs of solenoid inductors and spiral inductors. The poly PGS improves the maximum QF for the spiral inductors, but not for the solenoid inductors due to their self-shielding property. Poly PGS reduces the SRF for both inductors.

the improvement at frequency before the maximum QF is insigniﬁcant. This shows that the self-shielding property of the solenoid inductor is good enough to fulﬁll the function of the poly PGS. The poly PGS reduces the SRF of both inductors as indicated by the frequencies where the QF falls to zero. Thus, for the solenoid inductor, it is no longer worthwhile to include the poly PGS. Comparing the solenoid inductor without the poly PGS to the spiral inductor with poly PGS, the maximum QF is increased

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:23:38 UTC from IEEE Xplore.  Restrictions apply.

![Die photographs of: (top) vertical solenoid inductors and (bottom) planar spiral inductors. Poly PGS is used underneath the inductor.](./figures/figure_08.png)

![Optimal inductor geometries for the maximum LC-tank impedance and maximum LC-tank QF at 5.2 GHz under the constrain of a ﬁxed percentage of total tank capacitance available to the external tuning capacitor.](./figures/figure_07.png)

![Measured QFs of solenoid inductors and spiral inductors. The poly PGS improves the maximum QF for the spiral inductors, but not for the solenoid inductors due to their self-shielding property. Poly PGS reduces the SRF for both inductors.](./figures/figure_09.png)

---

<!-- Page 6 -->

1888 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 53, NO. 6, JUNE 2005

Fig. 10. QF of the inductor extracted from the measurement results using (6). Solenoid inductors have higher QF and poly PGS provides only little improvement.

by 20% and the SRF is increased by 50%. A similar conclusion can also be drawn from the measured QF of 2.8-nH solenoid inductors and 2.4-nH spiral inductors showed in Fig. 9(b). The QFs

of inductors extracted from the measurement results using (6) are also plotted in Fig. 10. The QF for solenoid inductors with and without the poly PGS are almost the same. This again shows that the self-shielding property of the solenoid structure is functioning as good as the poly PGS. In this case, the solenoid inductor performs better than the spiral inductor at the high-frequency region. The vertical solenoid inductor has much smaller parasitics compared with the planar spiral inductor due to its self-shielding property and compact structure. As a result, fewer lumped-circuit components are needed to represent the electrical property of the inductor with wider frequency range. Fig. 11 shows the lumped-circuit model for the inductor in which both series inductor

are frequency independent, while the series resistor

and shunt capacitor

is a function of frequency. Shunt capacitor

can be calculated from the SRF and low-frequency inductance. Effective inductance

can be directly extracted from the measured inductor impedance after deducting the admittance of the shunt capacitance

and resistance

. The extracted inductance

for both solenoid inductors and spiral inductors are plotted in Fig. 12. The inductance of solenoid inductors remain ﬂat beyond the SRF, while the inductance of spiral inductors roll off greatly after approximate SRF.

Fig. 11. Simple lumped-circuit model for an on-chip inductor. In this model, only the series resistor R

is frequency dependent.

Fig. 12. Extracted inductance L

when C

is constant. The inductance of vertical solenoid inductors remain roughly ﬂat over a wide frequency range.

Fig. 13. Magnitude of S

without pad deembedding for different inductor pairs and ﬂoating probes. The solenoid inductors have much better isolation due to the size reduction. The nwell with substrate contacts is more effective for substrate noise absorption. At 11 GHz, the signal coupling between solenoid inductors with nwell is dominated by that of probes and is still approximately 10 dB lower than that of spiral inductors with nwell.

To investigate the inductor induced substrate noise issue, the transmission coefﬁcient

of both vertical solenoid inductors and planar spiral inductors were measured and plotted in Fig. 13. The coil edge separation of the inductor pairs are both 60

m. Our vertical solenoid inductor shows signiﬁcantly lower substrate noise coupling due to the substantially reduced inductor size. The coupling between the ﬂoating probes depends on their separation and sets the lower bound for the measurement setup and testing devices. At high frequency, the noise coupling is dominated by the magnetic ﬁeld induced substrate

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:23:38 UTC from IEEE Xplore.  Restrictions apply.

![Simple lumped-circuit model for an on-chip inductor. In this model, only the series resistor R_s is frequency dependent.](./figures/figure_11.png)

![Extracted inductance L_s when C_s is constant. The inductance of vertical solenoid inductors remain roughly flat over a wide frequency range.](./figures/figure_12.png)

![QF of the inductor extracted from the measurement results using (6). Solenoid inductors have higher QF and poly PGS provides only little improvement.](./figures/figure_10.png)

![Magnitude of S_21 without pad deembedding for different inductor pairs and floating probes. The solenoid inductors have much better isolation due to the size reduction. The nwell with substrate contacts is more effective for substrate noise absorption. At 11 GHz, the signal coupling between solenoid inductors with nwell is dominated by that of probes and is still approximately 10 dB lower than that of spiral inductors with nwell.](./figures/figure_13.png)

---

<!-- Page 7 -->

TSUI AND LAU: ON-CHIP VERTICAL SOLENOID INDUCTOR DESIGN FOR MULTIGIGAHERTZ CMOS RFIC 1889

Fig. 14. Measured inductance and SRF against the inductor coil radius of vertical solenoid inductors. The metal width is ﬁxed at 14 m. The inductance is roughly proportional to the inductor coil radius, while the SRF is inversely proportional to the inductance.

current, which cannot be shielded by the poly ground alone. The nwell with substrate contacts is more effective for substrate noise absorption. Fig. 14 shows the vertical solenoid inductor coil internal radius against the inductance. The inductance is roughly proportional to the coil radius and can be estimated easily for other dimensions. The SRF of the inductors are also shown in Fig. 14. The largest inductor of 7.86 nH is still usable for the 5-GHz application.

VI. CONCLUSION

A simple and compact on-chip vertical solenoid inductor design for multigigahertz CMOS RFIC has been presented. Its advantages over the conventional planar spiral inductor have also been discussed. This structure already shows superior performance when a six-metal layer CMOS process is used. The performance improvement scales with CMOS technology as additional metal layers will be provided. Its reduced parasitics also facilitates the inductor modeling over a wide frequency range. The inductor geometry optimization should also consider the amount of parasitic capacitance that can be tolerated in addition to maximizing the QF or resonant impedance. Base on the measurement and simulation results above, we can summarize the following design rules for a compact and high-performance on-chip inductor design used in multigigahertz applications. • All available metal layers should be used for the inductor coil and connected in series. • Only a single turn should be used on each metal layer and inductor coils on all the layers should overlap to each other; • A ground shield is not required and a circular coil should be used instead of a square coil if it is supported by the layout tools and process foundry. • An optimal inductor metal width for a maximum LC-tank impedance and a frequency tuning range at 5.2 GHz is approximately 10

m. • An optimal inductor metal width for a maximum LC-tank QF and a frequency tuning range at 5.2 GHz is approximately 16

m, and increases linearly to 22

m for

m, further increasing the inductor size results degraded QF.

m for

REFERENCES

[1] T. H. Lee and S. S. Wong, “CMOS RF integrated circuits at 5 GHz and beyond,” Proc. IEEE, vol. 88, no. 10, pp. 1560–1571, Oct. 2000. [2] J. N. Burghartz, M. Hargrove, C. S. Webster, R. A. Groves, M. Keene, K. A. Jenkins, R. Logan, and E. Nowak, “RF potential of a 0.18-m CMOS logic device technology,” IEEE Trans. Electron Devices, vol. 47, no. 4, pp. 864–870, Apr. 2000. [3] L. F. Tiemeijer, H. M. J. Boots, R. J. Havens, A. J. Scholten, P. H. W. de Vreede, P. H. Woerlee, A. Heringa, and D. B. M. Klaassen, “A record high 150 GHz f

realized at 0.18 m gate length in an industrial RF-CMOS technology,” in IEEE Int. Electron Devices Meeting, Dec. 2001, pp. 10.4.1–10.4.4. [4] C. P. Yue and S. S. Wong, “On-chip spiral inductors with patterned ground shields for Si-based RF IC’s,” IEEE J. Solid-State Circuits, vol. 33, no. 5, pp. 743–752, May 1998. [5] J. Craninckx and M. Steyaert, “A 1.8-GHz low-phase-noise CMOS VCO using optimized hollow spiral inductors,” IEEE J. Solid-State Circuits, vol. 32, no. 5, pp. 736–744, May 1997. [6] J. Y.-C. Chang, A. A. Abidi, and M. Gaitan, “Large suspended inductors on silicon and their use in a 2-m CMOS RF ampliﬁer,” IEEE Electron Device Lett., vol. 14, no. 5, pp. 246–248, May 1993. [7] H. Lakdawala, X. Zhu, H. Luo, S. Santhanam, L. R. Carley, and G. K. Fedder, “Micromachined high-Q inductors in a 0.18-m copper interconnect low-k dielectric CMOS process,” IEEE J. Solid-State Circuits, vol. 37, no. 3, pp. 394–403, Mar. 2002. [8] N. P. Pham, P. M. Sarro, K. T. Ng, and J. N. Burghartz, “IC-compatible two-level bulk micromachining process module for RF silicon technology,” IEEE Trans. Electron Devices, vol. 48, no. 8, pp. 1756–1764, Aug. 2001. [9] B. Kleveland, T. H. Lee, and S. S. Wong, “50-GHz interconnect design in standard silicon technology,” in IEEE MTT-S Int. Microwave Symp. Dig., Jun. 1998, pp. 1913–1916. [10] B. Kleveland, C. H. Diaz, D. Vock, L. Madden, T. H. Lee, and S. S. Wong, “Monolithic CMOS distributed ampliﬁer and oscillator,” in IEEE Int. Solid-State Circuits Conf. Tech. Dig., Feb. 1999, pp. 70–71. [11] J. N. Burghartz, M. Soyuer, K. A. Jenkins, and M. D. Hulvey, “High-Q inductors in standard silicon interconnect technology and its application to an integrated RF power ampliﬁer,” in IEEE Int. Electron Devices Meeting, Dec. 1995, pp. 1015–1018. [12] J. Burghartz, K. Jenkins, and M. Soyuer, “Multilevel-spiral inductors using VLSI interconnect technology,” IEEE Electron Device Lett., vol. 17, no. 9, pp. 428–430, Sep. 1996. [13] A. Zolfaghari, A. Chan, and B. Razavi, “Stacked inductors and transformers in CMOS technology,” IEEE J. Solid-State Circuits, vol. 36, no. 4, pp. 620–628, Apr. 2001. [14] C.-C. Tang, C.-H. Wu, and S.-I. Liu, “Miniature 3-D inductors in standard CMOS process,” IEEE J. Solid-State Circuits, vol. 37, no. 4, pp. 471–480, Apr. 2002. [15] S. Ramo, J. R. Whinnery, and T. V. Duzer, Fields and Waves in Communication Electronics. New York: Wiley, 1984, pp. 191–191. [16] H. Y. Tsui and J. Lau, “Experimental results and die area efﬁcient self-shielded on-chip vertical solenoid inductors for multiGHz CMOS RFIC,” in IEEE Radio Frequency Integrated Circuits Symp., Jun. 2003, pp. 243–246. [17] D. C. Edelstein and J. N. Burghartz, “Spiral and solenoidal inductor structures on silicon using Cu–damascene interconnects,” in Proc. IEEE Int. Interconnect Technology Conf., Jun. 1998, pp. 18–20. [18] J.-B. Yoon, B.-K. Kim, C.-H. Han, E. Yoon, and C.-K. Kim, “Surface micromachined solenoid on-Si and on-glass inductors for RF applications,” IEEE Electron Device Lett., vol. 20, no. 9, pp. 487–489, Sep. 1999. [19] A. M. Niknejad and R. G. Meyer, “Analysis, design, and optimization of spiral inductors and transformers for Si RF ICs,” IEEE J. Solid-State Circuits, vol. 33, no. 10, pp. 1470–1481, Oct. 1998. [20] H.-S. Tsai, J. Lin, R. C. Frye, K. L. Tai, M. Y. Lau, D. Kossives, F. Hrycenko, and Y.-K. Chen, “Investigation of current crowding effect on spiral inductors,” in IEEE MTT-S Wireless Applications Technologies Symp. Dig., Feb. 1997, pp. 139–142. [21] W. B. Kuhn and N. M. Ibrahim, “Analysis of current crowding effects in multiturn spiral inductors,” IEEE Trans. Microw. Theory Tech., vol. 49, no. 1, pp. 31–38, Jan. 2001. [22] J. N. Burghartz, “Progress in RF inductors on silicon—Understanding substrate losses,” in IEEE Int. Electron Devices Meeting, Dec. 1998, pp. 523–526. [23] S.-M. Yim, T. Chen, and K. O, “The effects of a ground shield on the characteristics and performance of spiral inductors,” IEEE J. Solid-State Circuits, vol. 37, no. 2, pp. 237–244, Feb. 2002.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:23:38 UTC from IEEE Xplore.  Restrictions apply.

![Measured inductance and SRF against the inductor coil radius of vertical solenoid inductors. The metal width is ﬁxed at 14 m. The inductance is roughly proportional to the inductor coil radius, while the SRF is inversely proportional to the inductance.](./figures/figure_14.png)

---

<!-- Page 8 -->

1890 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 53, NO. 6, JUNE 2005

Hau-Yiu Tsui (S’97–M’05) received the B.Eng., M.Phil., and Ph.D. degrees in electrical and electronic engineering from The Hong Kong University of Science and Technology (HKUST), Kowloon, Hong Kong, in 1996, 1998, and 2004, respectively. In 2004, he joined Supertex Ltd., Kowloon, Hong Kong. His interests are low-power high-frequency analog integrated-circuit (IC) designs.

Jack Lau (S’89–M’90) received the B.S. and M.S. degrees in electrical engineering [under the Honors Degree Program (Option H.)] from the University of California at Berkeley, in 1989 and 1990, respectively, and the Ph.D. degree from The Hong Kong University of Science and Technology, Kowloon, Hong Kong, in 1994. His M.S. thesis concerned the design and analysis of integrated pin drivers for in-circuit testing. His Ph.D. dissertation concerned integrated magnetic sensors in both bulk silicon and silicon-on-insulator (SOI) technologies. He was with Hewlett-Packard as a Technical Support Intern and with Schlumberger as an Automatic Test Equipment Engineer. He was a CPU Design Engineer with Integrated Information Technology, Santa Clara, CA. From 1995 to 1996, he was a Visiting Scholar with the Center for Integrated Systems, Stanford University, Stanford, CA, where he researched RF CMOS circuits and substrate noise coupling issues. He is currently an Associate Professor with the Department of Electrical and Electronic Engineering, The Hong Kong University of Science and Technology, and a Director of the Consumer Media Laboratory, The Hong Kong University of Science and Technology. Dr. Lau is a member of Eta Kappa Nu and Tau Beta Pi. He was the recipient of the University of California at Berkeley Alumni Scholarship, the Cray Research Scholarship, the Unisys Scholarship, as well as other awards. He was also the recipient of the 1995 School of Engineering Faculty Teaching Appreciation Award.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:23:38 UTC from IEEE Xplore.  Restrictions apply.
