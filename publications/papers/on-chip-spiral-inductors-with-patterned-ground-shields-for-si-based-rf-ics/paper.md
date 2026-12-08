<!-- Page 1 -->

IEEE JOURNAL OF SOLID-STATE CIRCUITS, VOL. 33, NO. 5, MAY 1998 743

# On-Chip Spiral Inductors with Patterned Ground Shields for Si-Based RF IC’s

C. Patrick Yue, Student Member, IEEE, and S. Simon Wong, Senior Member, IEEE

Abstract—This paper presents a patterned ground shield inserted between an on-chip spiral inductor and silicon substrate. The patterned ground shield can be realized in standard silicon technologies without additional processing steps. The impacts of shield resistance and pattern on inductance, parasitic resistances and capacitances, and quality factor are studied extensively. Experimental results show that a polysilicon patterned ground shield achieves the most improvement. At 1–2 GHz, the addition of the shield increases the inductor quality factor up to 33% and reduces the substrate coupling between two adjacent inductors by as much as 25 dB. We also demonstrate that the quality factor of a 2-GHz LC LC LC tank can be nearly doubled with a shielded inductor.

Index Terms— Inductor, inductor model, patterned ground shield, quality factor, self-resonance, substrate loss, substrate noise coupling.

I. INTRODUCTION R ECENTLY, interest in on-chip spiral inductors has surged with the growing demand for radio frequency integrated circuits (RF IC’s) [1]. For silicon-based RF IC’s, the inductor quality factor (

) degrades at high frequencies due to energy dissipation in the semiconducting substrate [2]. Noise coupling via the substrate at gigahertz frequencies has been reported [3]. As inductors occupy substantial chip area, they can potentially be the source and receptor of detrimental noise coupling. Furthermore, the physical phenomena behind the substrate effects are complicated to characterize. Therefore, decoupling the inductor from the substrate can enhance the overall performance: increase

, improve isolation, and simplify modeling. Some approaches have been proposed to address the substrate issues; however, they are accompanied by drawbacks. Ashby et al. [4] suggested the use of high-resistivity (150–200

cm) silicon substrate to mimic the low-loss semi-insulating GaAs substrate, but this is an uncommon option for current silicon technologies. Chang et al. [5] demonstrated that etching a pit in the silicon substrate under the inductors can remove the substrate effects. However, the etch adds extra processing cost, and is not readily available. Moreover, it raises reliability concerns such as packaging yield and long-term mechanical stability. For low-cost integration of inductors, the solution to substrate problems should avoid increasing process complexity.

Manuscript received September 1997; revised December 3, 1997. This work was supported in part by the Center for Integrated Systems Industrial Sponsors and by the National Science Foundation under Contract MIP-9313701. The authors are with the Center for Integrated Systems, Stanford University, Stanford, CA 94305 USA (e-mail: yuechik@haydn.Stanford.EDU). Publisher Item Identiﬁer S 0018-9200(98)02230-6.

In this paper, we present a patterned ground shield, which is compatible with standard silicon technologies, to reduce the unwanted substrate effects. To provide some background, Section II presents a discussion on the fundamental deﬁnitions of an inductor

. Next, a physical model for spiral inductors on silicon is described. The magnetic energy storage and loss mechanisms in an on-chip inductor are discussed. Based on this insight, it is shown that energy loss can be reduced by shielding the electric ﬁeld of the inductor from the silicon substrate. Then, the drawbacks of a solid ground shield are analyzed. This leads to the design of a patterned ground shield. Design guidelines for parameters such as shield pattern and resistance are given. In Section III, experiment design, on-wafer testing technique, and parasitic extraction procedure are presented. Experimental results are then reported to study the effects of shield resistance and pattern on inductance, parasitic resistances and capacitances, and inductor

and an

tank

. Next, the improvement in

of a 2-GHz

tank using a shielded inductor is illustrated. A study of the noise coupling between two adjacent inductors and the efﬁciency of the ground shield for isolation are also presented. Lastly, Section IV gives some conclusions.

II. DESIGN CONSIDERATIONS

A. Deﬁnitions of Quality Factor

which is deﬁned as [6]

The quality of an inductor is measured by its

energy stored energy loss in one oscillation cycle

(1)

Interestingly, (1) also deﬁnes the

tank. The deﬁnition in (1) is fundamental in the sense that it does not specify what stores or dissipates the energy. The subtle distinction between an inductor

of an

lies in the intended form of energy storage. For an inductor, only the energy stored in the magnetic ﬁeld is of interest. Any energy stored in the inductor’s electric ﬁeld, because of some inevitable parasitic capacitances in a real inductor, is counterproductive. Hence,

and an

tank

is proportional to the net magnetic energy stored, which is equal to the difference between the peak magnetic and electric energies. An inductor is at self-resonance when the peak magnetic and electric energies are equal. Therefore,

vanishes to zero at the selfresonant frequency. Above the self-resonant frequency, no net magnetic energy is available from an inductor to any external circuit. In contrast, for an

tank, the energy stored is the

0018–9200/98$10.00 1998 IEEE

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:56 UTC from IEEE Xplore.  Restrictions apply.

---

<!-- Page 2 -->

744 IEEE JOURNAL OF SOLID-STATE CIRCUITS, VOL. 33, NO. 5, MAY 1998

sum of the average magnetic and electric energies. Since the energy stored in a (lossless)

tank is constant and oscillates between magnetic and electric forms, it is also equal to the peak magnetic energy, or the peak electric energy. The rate of the oscillation process is the tank’s resonant frequency at which

is inﬁnite. To illustrate the distinction between these two cases, consider a simple parallel

is deﬁned. For a lossless

tank,

circuit ﬁrst as an inductor model, then as an

tank model. The expressions for the energies and the resonant frequency

are:

(2)

(3)

(4)

(5)

(6)

and

LC (7)

where

denotes the peak voltage across the circuit terminals. In terms of an inductor model,

is regarded as the parasitic capacitance of the inductor. The inductor

is shown in (8), found at the bottom of the page, which equals zero at

, and is less than zero beyond

. It is worthwhile to mention that the result in (8) can also be obtained using the ratio of the imaginary to the real part of the circuit impedance. The circuit impedance is inductive below

and capacitive above

is regarded as the tank capacitance of the

. In terms of an

tank model,

tank. The tank

is deﬁned at

and is expressed in (9), shown at the bottom of the page. The same result can also be derived using a more well-known relationship: the ratio of the resonant frequency to the

3-dB bandwidth. Both

deﬁnitions discussed are of importance, and their applications are determined by the intended function in a circuit. When evaluating the quality of an on-chip inductor

peak magnetic energy

Fig. 1. Lumped physical model of a spiral inductor on silicon.

as a single element, the deﬁnition in (8) is more appropriate. In Section III, when

tanks are studied, the deﬁnition in (9) will be used.

B. Understanding of Substrate Effects

The physical model of an inductor on silicon with one port and the substrate grounded is shown in Fig. 1 [2]. An on-chip inductor is physically a three-port element including the substrate. The one-port connection shown in Fig. 1 avoids unnecessary complexity in the following analysis and at the same time preserves the inductor characteristics. In the model, the series branch consists of

represents the spiral inductance which can be computed using the Greenhouse method [7].

,

, and

.

is the metal series resistance whose behavior at radio frequency (RF) is governed by the eddy current effect. This resistance symbolizes the energy losses due to the skin effect in the spiral interconnect structure, as well as the induced eddy current in any conductive media close to the inductor. The series feedforward capacitance

accounts for the capacitance due to the overlaps between the spiral and the center-tap underpass [8]. The effect of the interturn fringing capacitance is usually small because the adjacent turns are almost equipotential and therefore it is neglected in our model. The overlap capacitance is more signiﬁcant because of the relatively large potential difference between the spiral and the center-tap underpass. The parasitics in the shunt branch are modeled by

represents the oxide capacitance between the spiral and the substrate. The silicon substrate capacitance and resistance are modeled by

,

, and

.

and

(8)

RC

(9)

peak electric energy energy loss in one oscillation cycle

average magnetic energy + average electric energy

energy loss in one oscillation cycle

peak magnetic energy energy loss in one oscillation cycle

peak electric energy energy loss in one oscillation cycle

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:56 UTC from IEEE Xplore.  Restrictions apply.

![Lumped physical model of a spiral inductor on silicon.](./figures/figure_01.png)

---

<!-- Page 3 -->

YUE AND WONG: ON-CHIP SPIRAL INDUCTORS 745

signiﬁes the energy dissipation in the silicon substrate. In Fig. 2, the combined impedance of

, respectively, [9], [10]. The ohmic loss in

,

, and

is substituted by

, which are therefore frequency dependent, while

and

remain unchanged as in Fig. 1. The reason for this substitution is twofold: it facilitates the analysis of

,

, and

and the extraction of the shunt parasitics from measured

’s effect on

parameters (see Fig. 8). In terms of the circuit elements in Fig. 2, the energies can be expressed as

(10)

(11)

and

(12)

where

(13)

(14)

and

denotes the peak voltage across the inductor terminals. The inductor

can be derived by substituting (10)–(12) into (8):

substrate loss factor

self-resonance factor (15)

where

accounts for the magnetic energy stored and the ohmic loss in the series resistance. The second term in (15) is the substrate loss factor representing the energy dissipated in the semiconducting silicon substrate. The last term is the self-resonance factor describing the reduction in

due to the increase in the peak electric energy with frequency and the vanishing of

at the self-resonant frequency. Hence, the selfresonant frequency can be solved by equating the last term in (15) to zero. Fig. 3 shows the measured frequency behavior of

and the degradation factors for a typical on-chip inductor. At 1 GHz, the measured element set

is equal to

. A detailed comparison between modeled and measured values for a wide variety of spiral inductors can be found in [2]. In Fig. 3(a) at low frequencies,

8.2 nH, 13.4

, 26 fF, 102.7 fF, 1.7 k

when both degradation factors have values close to unity. As frequency increases, the degradation factors decrease from unity, as shown in Fig. 3(b). This illustrates that the reduction of

is well described by

Fig. 2. Equivalent model with the combined impedance of Cox, CSi, and RSi in Fig. 1 substituted by Rp and Cp.

(a)

(b)

Fig. 3. Typical frequency behavior of (a) Q and (b) the degradation factors.

at high frequencies is a combined effect of substrate loss and self-resonance. In particular, the substrate loss alone causes 10–30% reduction from

at 1–2 GHz. Physically, the substrate loss stems from the penetration of electric ﬁeld into the silicon. As the potential drop in the semiconductor, i.e., across

in Fig. 1, increases with frequency, the energy dissipation in the substrate becomes more severe. From (15), it can be seen that the substrate loss factor approaches unity as

approaches inﬁnity. In other words, by increasing

to inﬁnity, we can reduce the substrate loss. From (13), it can be shown that

approaches inﬁnity as

goes to zero or inﬁnity. This is an important observation because it implies that

can be improved by making the silicon substrate either a short or an open, thereby eliminating

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:56 UTC from IEEE Xplore.  Restrictions apply.

![Equivalent model with the combined impedance of Cox, CSi, and RSi in Fig. 1 substituted by Rp and Cp.](./figures/figure_02.png)

![Typical frequency behavior of (a) Q and (b) the degradation factors.](./figures/figure_03.png)

---

<!-- Page 4 -->

746 IEEE JOURNAL OF SOLID-STATE CIRCUITS, VOL. 33, NO. 5, MAY 1998

energy dissipation. Using high-resistivity silicon or etching away the silicon is equivalent to making the substrate an open circuit. In this paper, we explored the option of shorting the substrate to eliminate the loss. The approach is to insert a ground plane to block the inductor electric ﬁeld from entering the silicon.

C. Drawback of Solid Ground Shields

The effectiveness of solid ground shield for reducing silicon parasitics has been reported [11], [12]. Rofougaran et al. used metal one as ground shields for metal-two bond pads to improve the input impedance matching of a low-noise ampliﬁer fabricated in a CMOS process. Tsukahara et al. used a similar technique with a polysilicon layer as ground shields for metal–insulator–metal capacitors in a bipolar process. The polysilicon ground shields eliminated the silicon parasitics associated with the bottom plate of the capacitors. At 1 GHz, 30-dB reduction in substrate crosstalk was reported. A solid conductive ground shield can be inserted between the inductor and the substrate to provide a short to ground. This is equivalent to placing a small resistance in parallel with

and

of the circuit model in Fig. 1. Physically, the electric ﬁeld of the inductor is terminated before reaching the silicon substrate. One of the serious drawbacks with this approach is that the solid ground shield also disturbs the inductor’s magnetic ﬁeld. According to Lenz’s law, image current, also known as loop current, will be induced in the solid ground shield by the magnetic ﬁeld of the spiral inductor. The image current in the solid ground shield will ﬂow in a direction opposite to that of the current in the spiral. The resulting negative mutual coupling between the currents reduces the magnetic ﬁeld, and thus the overall inductance. Using an equivalent circuit model, one can treat the inductor with the ground shield as a transformer. In Fig. 4, the primary and secondary circuits represent the spiral and the solid ground shield, respectively. The induced current ﬂowing in the secondary inductor will impose a counter electromotive force on the primary inductor. This effect can be accounted for by adding a reﬂected impedance

in series with the impedance of the primary circuit [13].

can be expressed in terms of the mutual inductance

and the series impedance of the secondary circuit as

(16)

Therefore, the input impedance seen by the source is

(17)

Note that the imaginary part of

is negative, which signiﬁes the reduction in the overall inductance. Also of importance is the increase in the overall resistance due to the real part of

, which denotes the additional energy loss due to the ground shield conductor. From (16) and (17), one can easily show that the effect of

approaches inﬁnity. An inﬁnite

on

diminishes as

can be achieved by inserting features in the ground shield that oppose the ﬂow of the image current.

Fig. 4. Circuit model for illustrating the effects of negative mutual coupling between a spiral inductor and a solid ground shield.

Fig. 5. Close-up photo of the patterned ground shield.

D. Design of Patterned Ground Shields

To increase the resistance to the image current, the ground shield is patterned with slots orthogonal to the spiral as illustrated in Fig. 5. The slots act as an open circuit to cut off the path of the induced loop current. The slots should be sufﬁciently narrow such that the vertical electric ﬁeld cannot leak through the patterned ground shield into the underlying silicon substrate. With the slots etched away, the ground strips serve as the termination for the electric ﬁeld. The ground strips are merged together around the four outer edges of the spiral. The separation between the merged area and the edges is not critical. However, it is crucial that the merged area does not form a closed ring around the spiral since it can potentially support unwanted loop current. The shield should be strapped with the top layer metal to provide a low-impedance path to ground. The general rule is to prevent negative mutual coupling while minimizing the impedance to ground. The shield resistance is another critical design parameter. The purpose of the patterned ground shield is to provide a good short to ground for the electric ﬁeld. Since the ﬁnite shield resistance contributes to energy loss of the inductor, it must be kept minimal. Speciﬁcally, by keeping the shield resistance small compared to the reactance of the oxide capacitance, the voltage drop that can develop across the shield resistance is small. As a result, the energy loss due to the shield resistance is insigniﬁcant compared to other losses. A typical

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:56 UTC from IEEE Xplore.  Restrictions apply.

![Circuit model for illustrating the effects of negative mutual coupling between a spiral inductor and a solid ground shield.](./figures/figure_04.png)

![Close-up photo of the patterned ground shield.](./figures/figure_05.png)

---

<!-- Page 5 -->

YUE AND WONG: ON-CHIP SPIRAL INDUCTORS 747

on-chip spiral inductor has parasitic oxide capacitance between 0.25–1 pF depending on the size and the oxide thickness. The corresponding reactance due to the oxide capacitance at 1–2 GHz is on the order of 100

and, hence, shield resistance of a few ohms is sufﬁciently small not to cause any noticeable loss. As the magnetic ﬁeld passes through the patterned ground shield, its intensity is weakened due to the skin effect [14]. This directly causes a decrease in the inductance since the magnetic ﬂux is lessened in the space occupied by the ground shield layer. To avoid this attenuation, the shield must be signiﬁcantly thinner than the skin depth at the frequency of interest. For example, the skin depth of aluminum at 2 GHz is approximately 2

m, which is only 3–4 times the typical metal-one thickness. This implies that using a typical metalone layer for the shield may result in reduction of the magnetic ﬁeld intensity and, hence, the inductance.

III. EXPERIMENTAL RESULTS

A. Experiment Design

In Fig. 6, the test structures are shown for the inductors studied in this work: (a) no ground shield (NGS); (b) solid ground shield (SGS); and (c) patterned ground shield (PGS). Each spiral is fabricated using 2-

m-thick aluminum with 12 m

m-thick underpass is used to contact the center of the spiral. The spiral and the ground shield are separated by 5.2

sheet resistance. A 1-

m of oxide. The ground shield is separated from the silicon substrate by 0.4

m of oxide. The inductors are fabricated on 10–20

cm bulk silicon substrates. Each inductor has seven turns, 15-

m line width, and 5-

m line space. The outer dimension of the spirals is 300

m. The spiral layout is optimized for the unshielded inductor to achieve maximum

at about 1.5 GHz. The same layout is used for the shielded inductors to demonstrate the general advantage of inserting the PGS beneath an inductor without deliberate optimization. This implies that further improvement for the shielded inductor is attainable with layout optimization accounting for the parasitics of the shield. To investigate the effect of shield pattern, ground shields with different slot widths (1.5 and 2.5

m) and pitches (5 and 20

m) are fabricated. To study the effect of shield resistance, 0.5-

m doped polysilicon (12

m aluminum (64 m

) and 0.5-

) are used to implement the shield. The polysilicon sheet resistance is chosen to be similar to that of MOSFET gates or BJT emitters. In technologies with silicided gate or emitter, the sheet resistance of the polysilicon layer can be as low as a few ohms per square, which is more suitable for our purpose. Nevertheless, the measured results will reveal that the doped polysilicon is conductive enough not to cause any observable loss. Noise coupling between inductors is also studied. Crosstalk was measured between two adjacent unshielded inductors on substrate with different resistivities. The test structure is shown in Fig. 7. Each inductor has one end grounded, and the metal ground rings surrounding the inductors are not connected. The efﬁciency of the ground shield for isolation is evaluated using

(a)

(b)

(c)

Fig. 6. Die photos of ground–signal–ground (GSG) test structure and the inductors: (a) spiral inductor with no ground shield (NGS), (b) solid ground shield (SGS) shown without spiral, and (c) patterned ground shield shown without and with spiral.

Fig. 7. Two-port test structure for measuring crosstalk via substrate between two adjacent inductors (shown with unshielded inductors).

the same test structure with shields inserted underneath the inductors.

B. Testing and Extraction Techniques

On-wafer testing was performed with an HP8720B Network Analyzer and Cascade Microtech coplanar ground–signal–ground (GSG) probes. During measurements, the substrate was grounded from the wafer back side through the testing chuck. The shunt parasitics of the test structure were de-embedded using open calibration structures fabricated next to the device under test (DUT). Two-port

parameters

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:56 UTC from IEEE Xplore.  Restrictions apply.

![Die photos of ground–signal–ground (GSG) test structure and the inductors: (a) spiral inductor with no ground shield (NGS), (b) solid ground shield (SGS) shown without spiral, and (c) patterned ground shield shown without and with spiral.](./figures/figure_06.png)

![Two-port test structure for measuring crosstalk via substrate between two adjacent inductors (shown with unshielded inductors).](./figures/figure_07.png)

---

<!-- Page 6 -->

748 IEEE JOURNAL OF SOLID-STATE CIRCUITS, VOL. 33, NO. 5, MAY 1998

were measured, instead of a one-port parameter, to allow extraction of the inductance and other parasitics without curve ﬁtting. The extraction procedure is summarized in Fig. 8. From the de-embedded

parameters, the complex propagation constant and characteristic impedance are computed. Then, the lumped elements in the series and shunt branches of the inductor model (the model from Fig. 2 in its two-port conﬁguration) are solved using the relationships shown in the bottom block of Fig. 8. To extract

from the real and imaginary parts of the measured series impedance, some assumptions about

,

, and

and

need to be made.

and

are subject to skin effect, which governs the magnetic ﬁeld intensity and current density in the conductor at high frequencies [14]. As frequency increases, the penetration of the magnetic the ﬁeld into the conductor is attenuated, which causes a reduction in the magnetic ﬂux internal to the conductor. However,

does not decrease signiﬁcantly with increasing frequency because it is predominantly determined by the magnetic ﬂux external to the conductor. Thus,

can be approximated as constant with frequency. The skin effect on

is directly affected by the nonuniform current distribution in the conductor.

is much more pronounced because

is considered independent of frequency since it represents the metal-to-metal overlap capacitance between the spiral and the center tap. At low frequencies, the reactance is dominated by

because

is much greater than

.

value and the resonant frequency of the series branch. Then, with

is extracted using the low-frequency

held constant,

are solved using the real and imaginary parts of the series impedance at each measurement frequency. In the shunt branch,

and

can be extracted readily from the real and imaginary parts of the shunt admittance, respectively. The extraction technique described has been conﬁrmed with experimental and published data of inductors having different geometric and process parameters [2].

and

C. Results and Discussion

In Fig. 9(a), measurement results for the effect of aluminum ground shields on

are plotted. Two inductors with NGS on 11 and 19

cm substrates are included for comparison. The extracted

’s are about 8 nH: the slight decrease with frequency justiﬁes the assumption that

is almost frequency invariant. Furthermore, no noticeable difference in the

’s is observed for the two cases, conﬁrming that the magnetic ﬁelds of the inductors do not interact strongly with the substrates. The extracted

’s are 18 fF: both inductors have the same

since the layout and process parameters are identical except for the substrate resistivity. In the shielded inductors, however,

can no longer be assumed as frequency invariant due to the induced loop current and attenuation of the magnetic ﬂux in the shield layer. The extraction of

, consequently, is more difﬁcult. In contrast, it is reasonable to expect

to remain the same with the introduction of the shield. Therefore,

of the shielded inductors are extracted with

equal to 18 fF. For the inductor with SGS, the extracted

decreases signiﬁcantly as the frequency increases. This is caused by the negative mutual coupling between the spiral and the SGS,

Fig. 8. Parameter extraction procedure for the lumped elements in the inductor model shown in Fig. 2 (l is the overall length of a spiral inductor).

as explained in Section II-C. With the PGS, most of the inductance is recovered, which conﬁrms the effectiveness of the slot pattern for stopping the image current. Close inspection reveals that the inductance for the PGS case is lower than the two NGS cases, and the difference increases with frequency. This suggests that aluminum is too conductive to be optimal as the ground shield layer. In Fig. 9(b), the extracted

of the inductors with NGS increases with frequency due to the skin effect of the spiral conductor. The SGS case has a signiﬁcantly higher

due to the image current. On the other hand, the inductor with PGS has the same

as the inductors with NGS because there is no image current. For the shunt parasitics shown in Fig. 9(c)–(d), the two NGS cases show a strong frequency dependence. The frequency behaviors of

. At low frequencies, the electric ﬁeld terminates at the oxide–Si interface, and

and

are governed by

,

, and

. Since almost all electric energy is stored within the oxide layer along the spiral, little conduction current ﬂows in the silicon substrate, and thus

is primarily determined by

is large. As frequency increases, the electric ﬁeld starts to penetrate into the silicon substrate, which reduces

because of the series connection of oxide and silicon substrate capacitances. The roll-off in

signiﬁes increasing energy dissipation in the silicon substrate. For the shielded inductors,

’s are determined by the oxide capacitance between the spiral and the ground shield, which is slightly higher than the unshielded cases because of a thinner oxide.

’s of the shielded inductors are very large, indicating that there

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:56 UTC from IEEE Xplore.  Restrictions apply.

![Parameter extraction procedure for the lumped elements in the inductor model shown in Fig. 2 (l is the overall length of a spiral inductor).](./figures/figure_08.png)

---

<!-- Page 7 -->

YUE AND WONG: ON-CHIP SPIRAL INDUCTORS 749

(a) (b)

is essentially no energy loss in the ground shields. Although lower

’s for the NGS cases would seem more desirable, they imply the existence of the lossy

’s. It will be shown that eliminating the substrate loss, i.e., making

approach inﬁnity, is more important for improving the inductor

. That is, the PGS eliminates the lossy frequency-variant capacitance with a slightly larger lossless frequency-invariant one. In Fig. 10(a)–(d), the measured results for inductors with polysilicon ground shields are plotted against the same unshielded inductors. In the SGS case, the image current starts to build up above 1 GHz. Although it does not lead to noticeable reduction in

to increase more rapidly than the NGS cases. On the other hand, the polysilicon PGS does not deteriorate

, it causes

, and terminates the inductor’s electric ﬁeld to provide the desired shielding from the substrate. For both aluminum and polysilicon PGS’s, the measurement results show no variation for the different slot widths and pitches. Figs. 11 and 12 show the effects of aluminum and polysilicon ground shields on

or

. The inductor with aluminum SGS has the lowest

. In Fig. 12, the polysilicon SGS yields a

because of its lowest

and highest

similar to those of the NGS cases, indicating that it is resistive enough to prevent most of the image current from ﬂowing. Finally, the polysilicon PGS, which combines the appropriate sheet resistance and

pattern, yields the most improvement in

(ranges from 10 to 33%) between 1–2 GHz. Note that the inclusion of the ground shields increases

above the peak-

, which causes a fast roll-off in

frequency and a reduction in the self-resonant frequency. Comparison between the inductor parameters for the NGS (11

cm) and polysilicon PGS cases is shown in Table I. The results at 2 GHz are compared to emphasize the relative importance of the degradation mechanisms near the peak-

frequency. In particular, the unshielded inductor suffers greatly from substrate loss with nearly 50% reduction from

. Although the shielded inductor has a lower self-resonance factor, it is almost free of substrate loss. The overall effect is a 33% improvement in

at 2 GHz with the addition of polysilicon PGS. Further optimization of the shielded inductor layout to decrease the self-resonance factor and to increase the

is possible. In RF circuits, an inductor is often used to form an

tank. Fig. 13 plots the frequency behavior of the tank impedance for two 2-GHz

tanks to demonstrate the impact of the 8-nH inductor with polysilicon PGS on the tank quality factor,

. The tuning capacitances for the shielded and unshielded cases are 0.5 and 0.7 pF, respectively, to account for the difference in the inductors’ parasitic capacitance. As mentioned in Section II-A,

can be determined by ratio of the resonant frequency, at which the tank impedance is

(c) (d)

Fig. 9. Effect of aluminum ground shields on: (a) spiral inductance (Ls), (b) series resistance (Rs), (c) parasitic capacitance (Cp), and (d) parasitic resistance (Rp).

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:56 UTC from IEEE Xplore.  Restrictions apply.

![Effect of aluminum ground shields on: (a) spiral inductance (Ls), (b) series resistance (Rs), (c) parasitic capacitance (Cp), and (d) para- sitic resistance (Rp).](./figures/figure_09.png)

---

<!-- Page 8 -->

750 IEEE JOURNAL OF SOLID-STATE CIRCUITS, VOL. 33, NO. 5, MAY 1998

(a) (b)

Fig. 11. Effect of aluminum ground shields on Q.

maximum, to the

3-dB bandwidth. Even though the parasitic capacitances of both inductors are incorporated as part of the tank capacitance, the tank with the unshielded inductor suffers from a lossy

is improved from 6.0 for the tank with the unshielded inductor to 10.2 for the one with the shielded inductor. It is important to note that

. As a result,

exceeds the inductor

for both inductors at 2 GHz (see Table I). This can be attributed to the fact that the reduction of the inductors’

caused by their parasitic capacitances becomes irrelevant as the capacitances are “absorbed” by the

tanks.

Fig. 12. Effect of polysilicon ground shields on Q.

Substrate noise coupling between two adjacent inductors is measured by the magnitude of the transmission coefﬁcient

. Fig. 14 shows that for the unshielded inductors, the one on a more conductive substrate (11

cm) has stronger coupling due to the higher substrate admittance. The peaks in

for the NGS cases correspond to the onset of signiﬁcant electric ﬁeld penetration into the silicon substrate, and hence more coupling. In contrast, the inductors shielded by the polysilicon PGS’s show signiﬁcantly better isolation, up to 25 dB, at gigahertz frequencies. It should be noted that, like any

(c) (d)

Fig. 10. Effect of polysilicon ground shields on: (a) spiral inductance (Ls), (b) series resistance (Rs), (c) parasitic capacitance (Cp), and (d) parasitic resistance (Rp).

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:56 UTC from IEEE Xplore.  Restrictions apply.

![Effect of polysilicon ground shields on: (a) spiral inductance (Ls), (b) series resistance (Rs), (c) parasitic capacitance (Cp), and (d) para- sitic resistance (Rp).](./figures/figure_10.png)

![Effect of polysilicon ground shields on Q.](./figures/figure_12.png)

![Effect of aluminum ground shields on Q.](./figures/figure_11.png)

---

<!-- Page 9 -->

YUE AND WONG: ON-CHIP SPIRAL INDUCTORS 751

TABLE I COMPARISON OF MEASURED INDUCTOR PARAMETERS FOR THE NGS (11  cm) AND POLYSILICON PGS CASES AT 2 GHz

Fig. 13. Effect of polysilicon patterned ground shield on Q of a 2-GHz LC tank.

Fig. 14. Effect of polysilicon patterned ground shield on substrate coupling between two adjacent inductors.

other isolation structure, such as a guard ring, the efﬁciency of the PGS is highly dependent on the integrity of the ground connection. Designers often need to make a tradeoff between the desired isolation level and the chip area that is required for a low-impedance ground.

IV. CONCLUSIONS

On-chip spiral inductors with patterned ground shields are presented. The parasitic effects of an inductor on silicon are analyzed with the aid of a physical model. A patterned ground shield is devised to eliminate the silicon parasitics of the on-chip spiral inductor. The effects of shield resistance and pattern are studied both theoretically and experimentally. Measurement results conﬁrmed that a patterned ground shield improves the

and isolation of an on-chip inductor. Furthermore, with the addition of the ground shield, an inductor’s characteristics are less dependent on substrate variation, and hence are easier to model. The implementation of the ground shield is compatible with standard silicon IC technology. The experimental results presented in this work are exclusively based on lightly doped (10–20

cm) substrates. Given the increasing interest in CMOS RF IC’s, investigation on the effects of heavily doped (10–20 m

cm) substrates on shielded inductors are underway, and will be reported in the near future.

ACKNOWLEDGMENT

The authors would like to thank the Stanford Nanofabrication Facility staff for their assistance in processing.

REFERENCES

[1] P. R. Gray and R. G. Meyer, “Future directions in silicon IC’s for RF personal communications,” in Proc. IEEE 1995 Custom Integrated Circuits Conf., May 1995, pp. 83–90. [2] C. P. Yue, C. Ryu, J. Lau, T. H. Lee, and S. S. Wong, “A physical model for planar spiral inductors on silicon,” in Int. Electron Devices Meet. Tech. Dig., Dec. 1996, pp. 155–158. [3] M. Pfost, H.-M. Rein, and T. Holzwarth, “Modeling substrate effects in the design of high speed Si-bipolar IC’s,” IEEE J. Solid-State Circuits, vol. 31, pp. 1493–1501, Oct. 1996. [4] K. B. Ashby, I. A. Koullias, W. C. Finley, J. J. Bastek, and S. Moinian, “High Q inductors for wireless applications in a complementary silicon bipolar process,” IEEE J. Solid-State Circuits, vol. 31, pp. 4–9, Jan. 1996. [5] J. Y.-C. Chang, A. A. Abidi, and M. Gaitan, “Large suspended inductors on silicon and their use in a 2-mm CMOS RF ampliﬁer,” IEEE Electron Device Lett., vol. 14, pp. 246–248, May 1993. [6] H. G. Booker, Energy in Electromagnetism. London/New York: Peter Peregrinus (on behalf of the IEE), 1982. [7] H. M. Greenhouse, “Design of planar rectangular microelectronic inductors,” IEEE Trans. Parts, Hybrids, Packaging, vol. PHP-10, pp. 101–109, June 1974. [8] L. Wiemer and R. H. Jansen, “Determination of coupling capacitance of underpasses, air bridges and crossings in MIC’s and MMIC’s,” Electron. Lett., vol. 23, pp. 344–346, Mar. 1987. [9] I. T. Ho and S. K. Mullick, “Analysis of transmission lines on integratedcircuit chips,” IEEE J. Solid-State Circuits, vol. SC-2, pp. 201–208, Dec. 1967. [10] H. Hasegawa, M. Furukawa, and H. Yanai, “Properties of microstrip line on Si–SiO2 system,” IEEE Trans. Microwave Theory Tech., vol. MTT-19, pp. 869–881, Nov. 1971. [11] A. Rofougaran, J. Y.-C. Chang, M. Rofougaran, and A. A. Abidi, “A 1 GHz CMOS RF front-end IC for a direct-conversion wireless receiver,” IEEE J. Solid-State Circuits, vol. 31, pp. 880–889, July 1996. [12] T. Tsukahara and M. Ishikawa, “A 2 GHz 60 dB dynamic-range Si logarithmic/limiting ampliﬁer with low-phase deviations,” in Int. Solid- State Circuits Conf. Dig. Tech. Papers, Feb. 1997, pp. 82–83. [13] P. H. Young, Electronic Communication Techniques. New Jersey: Macmillan, 1994. [14] H. A. Wheeler, “Formulas for the skin effect,” Proc. IRE, vol. 30, pp. 412–424, Sept. 1942.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:56 UTC from IEEE Xplore.  Restrictions apply.

![Effect of polysilicon patterned ground shield on Q of a 2-GHz LC tank.](./figures/figure_13.png)

![Effect of polysilicon patterned ground shield on substrate coupling between two adjacent inductors.](./figures/figure_14.png)

---

<!-- Page 10 -->

752 IEEE JOURNAL OF SOLID-STATE CIRCUITS, VOL. 33, NO. 5, MAY 1998

C. Patrick Yue (S’93) received the B.S. degree in electrical engineering with highest honors from the University of Texas at Austin in 1992, and the M.S. degree in electrical engineering from Stanford University, Stanford, CA, in 1994, where he is currently working toward the Ph.D. degree. His present research interests include the design and characterization of passive components and interconnects at high frequencies. Mr. Yue is a member of Tau Beta Pi.

S. Simon Wong (S’77–M’78–SM’92) received the B.E.E and B.M.E. degrees from the University of Minnesota, Minneapolis, in 1975 and 1976, respectively, and the M.S. and Ph.D. degrees from the University of California, Berkeley, in 1978 and 1983, respectively. From 1978 to 1980, he was with National Semiconductor Corporation, designing MOS dynamic memories. From 1980 to 1985 he was with Hewlett Packard Laboratories, working on advanced MOS technologies. From 1985 to 1988 he was an Assistant Professor in the School of Electrical Engineering, Cornell University, Ithaca, NY. In 1988 he joined Stanford University, Standord, CA, where he is now a Professor of Electrical Engineering and the Associate Director of the Stanford Nanofabrication Facility. He has been visiting the Hong Kong University of Science and Technology since 1994. His present research interests include high-performance device structures, advanced interconnection technologies, and multichip modules.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:56 UTC from IEEE Xplore.  Restrictions apply.
