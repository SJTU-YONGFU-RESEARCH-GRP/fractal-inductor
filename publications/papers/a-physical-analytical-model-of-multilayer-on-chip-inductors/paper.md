<!-- Page 1 -->

IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 53, NO. 4, APRIL 2005 1143

# A Physical Analytical Model of Multilayer On-Chip Inductors

K. Y. Tong and C. Tsui

Abstract—An analytical model of multilayer on-chip inductors for CMOS integrated circuits based on physical principles has been developed. It provides accurate prediction of the self-resonant frequency, and eddy-current losses in the metal and Si substrate, as compared with experimental and numerical simulation results. The model includes improvements in the evaluation of eddy currents in metals caused by the proximity effect, and the equivalent capacitances in multilayer inductors. The

factors deduced from the model agree well with experimental and numerical simulation results for multilayer inductors over a wide range of frequencies and widths of metal segments.

Index Terms—Eddy currents, inductor model, on-chip inductors, RF integrated circuits (ICs).

I. INTRODUCTION O N-CHIP inductors in Si CMOS integrated circuits (ICs) have received great attention because of the potential of achieving compact and cheap system-on-chip (SoC) systems. However, a main problem with on-chip inductors is the low-

factor arising from losses in the metal segments and the Si substrate. Losses in the substrate are due to induced eddy currents and displacement currents caused by the magnetic and electric ﬁelds from the metal segments, respectively [1], [2]. To minimize the substrate loss, the substrate should have high resistivity, or even be completely etched away by micromachining techniques [3], [4]. Besides dc resistance, losses in a metal segment are caused by the proximity effect from the magnetic ﬁelds due to currents in neighboring segments [5]. In distributed analytical models [5], [6], the inductance, resistance, and capacitance associated with all metal segments are included in the equivalent circuit, and each segment is represented by several ﬁlaments in order to analyze the skin and proximity effects. Though distributed models have good accuracies, they are usually complex and time consuming. Lumped analytical and scalable models are still very helpful for fast design and revealing the dependence of the losses on various inductor parameters. There are several analytical models reported on the eddy-current losses in the metal segments [7]–[9], but some issues concerning the width of the eddy current and the inductance effect associated with the eddy current have not been explicitly dealt with. Previous models are also mainly focused on planar inductors [1], [10]–[13], though multilayer inductors are receiving atten-

Manuscript received January 13, 2004; revised April 16, 2004. This work was supported in part by the Research Grants Council of The Hong Kong Special Administrative Region Government under Grant PolyU 5240/03E. The authors are with the Department of Electronic and Information Engineering, The Hong Kong Polytechnic University, Kowloon, Hong Kong (e-mail: enkytong@polyu.edu.hk; 01900859r@polyu.edu.hk). Digital Object Identiﬁer 10.1109/TMTT.2005.845721

Fig. 1. Lumped model of multilayer on-chip inductors.

tion because of much reduction in the chip area. In this paper, we shall present a physical analytical model for multilayer inductors, which includes analysis of the eddy currents in the metal segments and substrate. The modeling of the eddy currents are based on physical principles and supported by numerical simulation and experimental results. A novel approach to model the equivalent capacitances in multilayer structures is also proposed. The model agrees well with experimental and numerical simulation results on multilayer inductors fabricated on conventional CMOS ICs over a wide range of frequencies and metal widths.

II. MODEL DESCRIPTION

Fig. 1 shows the model used in our analytical study for multilayer on-chip inductors.

are the effective inductance and dc plus ac resistance of all the metal segments, respectively.

and

represents the coupling capacitance between the metal segments and

represent the lumped capacitances between the metal segments and Si substrate.

and

are the capacitances and resistances of the Si substrate, respectively. Fig. 1 is basically the same as the lumped model commonly used for planar inductors [1], [11], but as described later, there are a number of differences in the evaluation of the model parameters for multilayer inductors.

A. Eddy-Current Losses in Metal Segments

Consider a multilayer inductor in the form of square spirals. The resistance

th metal segment in the inductor can be expressed as [7], [9]

of the

(1)

In (1),

are the length and width of the segment, respectively, and

is the sheet resistance,

and

is the equivalent

0018-9480/$20.00 © 2005 IEEE

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:43 UTC from IEEE Xplore.  Restrictions apply.

![Lumped model of multilayer on-chip inductors.](./figures/figure_01.png)

---

<!-- Page 2 -->

1144 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 53, NO. 4, APRIL 2005

Fig. 2. Cross section of a metal segment showing the normal magnetic ﬁeld B(x; y), and eddy current with width w

ﬂowing round the edges.

resistance due to the eddy current induced by proximity effects from neighboring current segments. If we can determine the eddy-current loss

is then given in terms of the impressed current

in the metal segment,

by

(2)

Fig. 2 shows the eddy current induced in a metal segment due to magnetic ﬁelds from neighboring current segments where

is the magnetic ﬂux density normal to the metal segment. Electromagnetic (EM) simulations show that the distribution of current induced by an external magnetic ﬁeld occurs along the width of the segment, and not across its thickness [7]. Therefore we assume that the eddy current ﬂows near the edges of the segment only within an effective width of

using a similar approach as in previous papers [7]–[9]. Though

varies within the segment, for the sake of a simple analytical formula, it is reasonable to assume a constant value

, which is approximately the value at the middle of the segment along the center line.

is calculated from the impressed currents in all other

parallel segments in the inductor, which, for the sake of simplicity, are replaced by line currents along the center of the segments. (The contribution of eddy currents in another segment toward

will roughly cancel since they ﬂow in opposite directions at the two edges of a segment.) Assume that there is no phase delay between the impressed currents in different segments, which is acceptable for the inductor size and frequency range studied. Let the distance between the

th segment and another parallel

, and the difference between the heights of the segments above the substrate be

th segment be

. The average magnetic ﬁeld

th segment is then determined by summing up the ﬁelds due to all the

at the

th segments in the inductor

(3)

where

depending on the direction of current in the

equals

or

is a constant used to compensate for the variation of magnetic ﬁeld across the

th segment, and

has a value less than one because the magnetic ﬁeld at the ends of the center line is lower than that at the middle. In multilayer structures, the direction of the magnetic ﬁeld

th segment.

actually may deviate from the normal direction to the metal surface if the difference in levels (above the substrate) between metal layers is taken into account for closely separated segments. The geometric factor

in (3) is included to ﬁnd the component of the normal ﬁeld, and

in (3) is similar to that previously used [7], except for the factor

is given by

. The formula for the magnetic ﬁeld

used to ﬁnd the normal component due to the three-dimensional nature of multilevel inductors. The magnitude of the induced voltage

around the loop due to the magnetic ﬁeld

is given by

(4)

where

is the width of the eddy current at the edges of the segment. In past studies, the current width

is the signal frequency, and

[9]. We ﬁnd in our investigation that a physical representation of

is treated as constant [7], [8] or just set as

is essential in order to produce the proper dependence of the eddy-current loss on frequency. The simulated pattern [7] suggests that the induced current is concentrated near the edges of the metal segment. If we regard the external ﬁeld to be parallel to the vertical sides of the segment, this current distribution is analogous to the skin effect. Thus, we propose that

can be written in a form similar to the skin depth for an inﬁnite plane as

(5)

where

is an approximation, it brings out a dependence on the frequency, whereas

is the metal conductivity. Though (5) for

is regarded as constant in previous works [7]–[9]. To ﬁnd the eddy loss due to the induced voltage

, we must consider the self-inductance of the eddy-current path, as well as the resistance at high frequencies [9]. In a metal segment, the eddy-current path resembles a pair of parallel wires of diameter

so that its self-inductance

separated by a distance

and resistance

can be given by

(6)

(7)

The introduction of

means that the induced voltage in the eddy-current loop is also due to magnetic ﬂux produced by the eddy current, as well as ﬂux produced by currents in other segments. Taking

into consideration, the eddy current would be out-of-phase with the induced voltage. Though the effects of

has not been included in the calculation of the magnitude of the eddy-current

have been discussed before [9], the reactance of

by considering the impedance of the eddy-current path including both the resistance and reactance as

. In our model, we calculate

(8)

Substitution of typical values shows that the reactance of

can be signiﬁcant at frequencies above 2 GHz. Even when there is a phase shift between the impressed current and eddy current, basic circuit theory shows that the power loss due to the eddy current is still equal to

so that the equivalent resistance

of a metal segment is given by

(9)

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:43 UTC from IEEE Xplore.  Restrictions apply.

![Cross section of a metal segment showing the normal magnetic ﬁeld B(x; y), and eddy current with width w](./figures/figure_02.png)

---

<!-- Page 3 -->

TONG AND TSUI: PHYSICAL ANALYTICAL MODEL OF MULTILAYER ON-CHIP INDUCTORS 1145

Therefore, the total resistance

of the inductor including the metal eddy-current loss is found by summing over all the

metal segments in the inductor

(10)

where

is the resistance accounting for the proximity effect.

is the total length of metal segments and

B. Eddy-Current Loss in the Si Substrate

The loss due to eddy current in substrates of low resistivity is more important than the displacement current at high frequencies. Previously there have been very few analytical models for the substrate loss. The magnetic ﬁeld penetrating into the substrate has to be evaluated in order to ﬁnd the eddy-current loss. It is difﬁcult in an analytical model to include the exact variation of the ﬁeld across the surface of the substrate. However, in inductors with a high ratio of center hole to total area (as in our case), it is reasonable that the loss can be based on the magnetic ﬁeld

can be evaluated using a similar formula as in (3) by summing up the contributions from all metal segments. Due to the cylindrical nature of the magnetic ﬂux from a current ﬁlament, the magnetic ﬁeld can penetrate into the substrate for a short depth. The direction of the magnetic ﬁeld in the substrate actually varies with the depth. In order to obtain a simple analytical formula, we consider that the eddy-current loss is represented by that in an Si substrate with an equivalent depth

at the center of the inductor.

assuming a uniform and normal magnetic ﬁeld with a value of

. Based on standard analysis of the eddy-current loss in a material, the power loss

in the substrate can be given by

(11)

where

is the area of the inductor. As shown in Section II-C, this simple model can predict quite well the substrate eddy-current loss over a range of frequencies and inductor area, where

is the resistivity of the substrate and

is used as a ﬁtting parameter. The power loss in the substrate

can be represented by a reﬂected equivalent resistance

in the metal, where

(12)

The total resistance of the metal segments

after including both eddy-current losses in the metal and substrate is then rewritten as

(13)

C. Self-Resonant Frequency

(at which the input reactance of the inductor is zero) is very important because it limits the operation frequency of the inductor. In the lumped model of the inductor (Fig. 1), the

The determination of the self-resonant frequency

capacitor

represents the equivalent coupling capacitance between the metal segments. In multilayer inductors, the value of

is much higher than that in planar inductors because of the large parallel-plate capacitances between stacked metal segments in adjacent layers. In our model,

is found from the evaluation of the stored capacitive energy since, for an applied voltage

across the inductor, the stored capacitive energy

should be equal to the sum of the energies stored in the distributed capacitances between the metal segments. In past models used to determine the self-resonant frequency in multilayer inductors, it is always assumed that the voltage drop per unit length across the metal segments is constant, and the voltage, therefore, varies linearly along the length of the inductor [14], [15]. In order to check the validity of this assumption, we have calculated the voltage drop across the segments based on the self-inductance and mutual inductance. The voltage across the

th segment is equal to

(14)

where

is the mutual inductance between the

is the self-inductance of the

th segment,

th and

th segments, and

equals

1 or

1 depending on current directions.

and

are calculated using the Grover’s method [16]. The summation of

th segments in (14) includes other parallel segments in the same metal layer as the

th segment, and also for stacked segments in other layers. However, we would like to point out a de- ﬁciency of Grover’s method in the calculation of

. We ﬁnd that, for two stacked segments in adjacent layers,

can sometimes exceed

, which violates the requirement of

from energy consideration. This is because Grover’s method of calculating mutual inductance based on geometric mean distance is an approximation of the Neumann integral [7], [17]. In such cases, we would set

, i.e., the coefﬁcient of coupling is unity. Our calculations agree with the predictions of the “linear voltage” model for inductors with smaller total length of metal segments (in inductors of 5-

to be equal

m metal width and 113-

m side length). However, there is 10% difference in the values of

between our calculations and the “linear voltage” model for inductors with larger total length of segments (with 20-

m side length). Therefore, we use our calculated results of

m metal width and 191-

to evaluate the coupling capacitance

. After determining the voltages across all the segments, the voltages at all the nodes in the inductor can be established. The total stored energy

in the capacitors between the segments can be evaluated by considering all the parallel-plate capacitances (including area and fringing components) between stacked segments in adjacent metal layers. For an applied voltage

across the inductor, the equivalent coupling capacitance

is then given by

(15)

In the lump model of multilayer inductors (Fig. 1), care must be taken to determine the capacitance

and

between

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:43 UTC from IEEE Xplore.  Restrictions apply.

---

<!-- Page 4 -->

1146 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 53, NO. 4, APRIL 2005

Fig. 3. Structure of multilayer inductor studied.

the inductor and substrate. Its value would be quite different from that used conventionally in planar inductors. In planar inductors, we can just assume that the total capacitance

between the metal segments and substrate is equally distributed among

. However, in multilayer inductors, the capacitance

and

is only effectively connected across the portion of the inductor in the bottom metal layer. However, in the lumped model (Fig. 1),

are connected across the whole inductor. Therefore, if we want the resonance frequency formed by

and

and

to be the same as that formed by

and

is the effective inductance of the segments on the bottom metal layer), a scaling factor of

(where

would have to be included in the determination of

and

, which are then given by

(16)

where

is the total effective inductance of all segments. The value of

would be signiﬁcantly overestimated if the approach for planar inductors is applied. As shown in Section III, our method of determination of

and

and

gives excellent agreement with numerical simulation and experimental results.

III. RESULTS AND DISCUSSIONS

The on-chip inductors studied consist of three metal layers fabricated using AMS 0.6-

m standard CMOS technology with an epitaxial substrate. Since an epitaxial substrate results in more substantial substrate loss, our choice thus provides a vehicle for studying the accuracy of our model on substrate losses. The structure of the inductor is shown in Fig. 3, where a single-turn stacked inductor from

combines with another single-turn stacked inductor from

to

to form a two-turn three-dimensional inductor. Our inductor (Fig. 3) has a structure similar to that reported by Tang et al. [15], which has been demonstrated to possess higher self-resonant frequency than a conventional stacked structure because of lower equivalent capacitance. The metal width was varied from 5 to 20

to

m in different inductors to study the effect of the metal

TABLE I DIMENSIONS OF INDUCTORS

width on the inductor characteristics. The spacing between two adjacent metal segments is kept at 2

m. The inductance at low frequencies is designed to be 5 nH for all samples by properly adjusting the lengths of the metal segments. The details of the dimensions of the inductors are shown in Table I. The

-parameters of the inductor were measured via network analyzer 8720ES with coplanar probes. Open pad structures were also fabricated to measure the pad impedance. After deembedding the pad impedance from the

-parameters, the branch impedances in the lumped equivalent circuit (Fig. 1) of the inductor are then derived. The

factor of the inductor is evaluated assuming single-ended operation using the commonly used deﬁnition

(17)

where

is the input admittance in the single-ended operation mode with port 2 short circuited. Numerical simulation was also performed using MicroWave Ofﬁce to obtain the

-parameters of inductors with the Si substrate removed by etching. This procedure was used to test the accuracy of our model concerning the eddy-current loss in the metal, which is the only loss in back-etched inductors. In order to extract the resistance

-parameter measurements, the value of the self-resonant frequency

from the

of the inductor must be ﬁrst determined. With port 2 short circuited,

depends essentially on

since, for values in our inductors,

and

and

(18)

versus frequency from the interception point at which

can be easily determined from the graph of

is zero. For backetched inductors,

is increased. In order to conﬁrm the accuracies of

is equal to zero in (18), and

in our model (14)–(16), we have determined the values of the self-resonant frequency for various metal widths in our inductors from our calculated values of

and

. In Fig. 4, it can be seen that the agreement is excellent for normal samples with substrates when compared with the self-resonant frequencies deduced from measured

and

factors versus frequency. The agreement is also excellent for back-etched inductors (where

is determined by

alone), as shown in Fig. 4, which compares values of

, as calculated from our model and deduced from simulated

factors versus frequency.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:43 UTC from IEEE Xplore.  Restrictions apply.

![Structure of multilayer inductor studied.](./figures/figure_03.png)

---

<!-- Page 5 -->

TONG AND TSUI: PHYSICAL ANALYTICAL MODEL OF MULTILAYER ON-CHIP INDUCTORS 1147

Fig. 4. Comparison of self-resonant frequencies of inductors with different metal widths: normal samples (O: model, : experiment), and back-etched samples (

: model, r: simulation).

Through basic circuit analysis of the lumped model in Fig. 1, the metal resistance

can be related to the measured input resistance

with port 2 short circuited as

(19)

where

since the effect of

is the parallel combination of

and

can be neglected. Within our frequency range studied (up to 5 GHz),

, therefore, resulting in the following expression for

:

(20)

Since experimental characterization of the fabricated inductors would include both the losses in the metal and Si substrate, we have made use of the numerical EM simulator MicroWave Of- ﬁce to ﬁrst derive the metal loss in a back-etched inductor with the substrate removed. The simulation result is then used to con- ﬁrm the validity of our model on the eddy currents in the metal segments. From the

-parameters obtained by simulation, the metal resistance

is derived according to (20), and the effective resistance

representing the eddy-current losses in the metal due to proximity effect is then obtained from (10). Fig. 5 shows the effective resistance

as a function of frequency for different metal widths. It can be seen that there is quite good agreement between our model and the numerical simulation results with a value of the constant

in (3) equal to 0.83. It is worth mentioning that

if we assume that the eddy-current width is constant and the reactance of the eddy-current path is neglected as in past works. However, our simulation results show that

should be proportional to

increases less rapidly with frequency than the expected

variation. In fact, our model after including the frequency dependence of

and the reactance of the eddy-current path can correctly explain the

Fig. 5. Comparison of metal resistance due to proximity effect (R

) in inductors with different metal widths between our model (solid line) and numerical simulation (

: 15 m, : 10 m, : 5 m).

: 20 m,

Fig. 6. Comparison of resistance due to substrate eddy-current loss (R

) in inductors with different metal widths between our model (solid line) and experiment (

: 15 m, : 10 m, : 5 m).

: 20 m,

variation of

with frequency. It should be noted that this frequency dependence is conﬁrmed in our model without the need of involving the value of the constant

. The

-parameters of the inductor samples were measured and used to derive the resistance

with a similar procedure. Since the equivalent resistance for the metal loss

has been found as described above, the equivalent resistance for the substrate loss

readily follows from (13). Fig. 6 shows the variation of

as a function of frequency for different metal widths. Good agreement can be obtained between experimental results and our model for a value of

m. Inductors with wider metal segments have greater substrate loss because of the increase of area. Due to the heavy substrate doping in the epitaxial CMOS wafers used (0.015

cm), the substrate loss due to eddy current is much greater than that due to the current in

.

is also a few times the metal loss due to

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:43 UTC from IEEE Xplore.  Restrictions apply.

![Comparison of self-resonant frequencies of inductors with different metal widths: normal samples (O: model, : experiment), and back-etched samples (](./figures/figure_04.png)

![Comparison of metal resistance due to proximity effect (R](./figures/figure_05.png)

![Comparison of resistance due to substrate eddy-current loss (R](./figures/figure_06.png)

---

<!-- Page 6 -->

1148 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 53, NO. 4, APRIL 2005

Fig. 7. Comparison of Q factors of inductors with different metal widths: our model (solid line) and experiment (

: 15 m, : 10 m, : 5 m).

: 20 m,

Fig. 8. Comparison of Q factors of inductors with different metal widths after etching the substrate: our model (solid line) and numerical simulation (

: 20 m,

: 15 m, : 10 m, : 5 m).

the proximity effect. However, since

is inversely proportional to

would be signiﬁcantly reduced in wafers with high-resistance substrates. Finally, the

factors of inductors with various metal widths from 5 m to 20

m have been calculated using our model for different frequencies up to 5 GHz for both normal samples and samples with the Si substrate etched. Good agreement is obtained between the

factors from our model and experiments for normal samples (Fig. 7) and

factors from our model and numerical simulation for back-etched samples (Fig. 8).

IV. CONCLUSION

We have developed a physical analytical model of multilayer on-chip inductors based on physical principles. The model includes the total resistance due to eddy-current losses in the metal

and Si substrate. A novel approach is also applied to evaluate the coupling capacitance between metal segments, and the capacitance between the segments and substrate in the lumped model. The model has been conﬁrmed by comparison with experimental results to be applicable over a wide range of frequencies (up to 5 GHz) and metal widths (5–20

m) at a constant spacing between the segments. Our model is particularly useful in the design process where we want to know the metal width required to produce the highest

factor at a particular frequency. It is seen from Figs. 7 and 8 that, at low frequencies, wider metal width results in higher

, but at higher frequencies, narrower metal width can have even higher

because of the reduction in eddy-current losses in the metal and substrate due to smaller areas. Therefore, at each chosen operation frequency, the metal width must be optimized in order to have the highest

.

REFERENCES

[1] S. P. Yue and S. S. Wong, “Physical modeling of spiral inductors on silicon,” IEEE Trans. Electron Devices, vol. 47, no. 3, pp. 560–568, Mar. 2000. [2] A. M. Niknejad and R. G. Meyer, “Analysis of eddy-current losses over conductive substrates with applications to monolithic inductors and transformers,” IEEE Trans. Microw. Theory Tech., vol. 49, no. 1, pp. 166–176, Jan. 2001. [3] B. A. Floyd, C. M. Hung, and K. K. O, “The effects of substrate resistivity on RF component and circuit performance,” in Proc. Int. Interconnect Technology Conf., 2000, pp. 164–166. [4] M. Ozgur, M. E. Zaghloul, and M. Gaitan, “Optimization of backside micromachined CMOS inductors for RF applications,” in Proc. IEEE Int. Circuits Systems Symp., vol. 5, May 2000, pp. 185–188. [5] A. M. Niknejad and R. G. Meyer, “Analysis, design and optimization of spiral inductors and transformers for Si RF ICs,” IEEE J. Solid-State Circuits, vol. 33, no. 10, pp. 1470–1481, Oct. 1998. [6] G. Grau, U. Langmann, W. Winkler, D. Knoll, and K. Pressel, “A 5.8 GHz Si/SiGe VCO with amplitude control for wireless LAN applications,” IEICE Trans. Electron., vol. E84-C, pp. 1437–1441, Oct. 2001. [7] J. Sieiro, J. M. Lopez-Villegas, J. Cabanillas, J. A. Osoriao, and J. Samitier, “A physical frequency-dependent compact model for RF integrated inductors,” IEEE Trans. Microw. Theory Tech., vol. 50, no. 1, pp. 384–392, Jan. 2002. [8] J. M. Lopez-Villegas, J. Samitier, C. Cane, and P. Losantos, “Improvement of the quality factor of RF integrated inductors by layout optimization,” IEEE Trans. Microw. Theory Tech., vol. 48, no. 1, pp. 76–83, Jan. 2000. [9] W. B. Kuhn and N. M. Ibrahium, “Analysis of current crowding effects in multiturn spiral inductors,” IEEE Trans. Microw. Theory Tech., vol. 49, no. 1, pp. 166–176, Jan. 2001. [10] S. S. Mohan, M. M. Hershenson, S. P. Boyd, and T. H. Lee, “Simple accurate expressions for planar spiral inductors,” IEEE J. Solid-State Circuits, vol. 32, no. 3, pp. 357–369, Mar. 1997. [11] J. R. Long and M. A. Copeland, “The modeling, characterization and design of monolithic inductors for silicon RF ICs,” IEEE J. Solid-State Circuits, vol. 32, no. 3, pp. 357–369, Mar. 1997. [12] W. C. Wu, Y. J. Chan, and C. K. Wang, “An enhanced model for planar inductors in CMOS technology,” in Int. VLSI Technology, Systems, Applications Symp., 1999, pp. 143–146. [13] J. R. Long and M. Danesh, “A uniform compact model for planar RF/MMIC interconnect, inductors and transformers,” in Proc. Bipolar/BiCMOS Circuits Technology Meeting, Oct. 2001, pp. 167–170. [14] A. Zolfaghari, A. Chan, and B. Razavi, “Stacked inductors and transformers in CMOS technology,” IEEE J. Solid-State Circuits, vol. 36, no. 4, pp. 620–627, Apr. 2001. [15] C. C. Tang, C. H. Wu, and S. I. Liu, “Miniature 3-D inductors in standard CMOS process,” IEEE J. Solid-State Circuits, vol. 37, no. 4, pp. 471–479, Apr. 2002. [16] F. W. Grover, Inductance Calculations. New York: Dover, 1962. [17] E. Pettenpaul, H. Kapusta, A. Weisgerber, H. Mampe, J. Luginsland, and I. Wolff, “CAD models of lumped elements on GaAs up to 18 GHz,” IEEE Trans. Microw. Theory Tech., vol. 36, no. 2, pp. 294–304, Feb. 1988.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:43 UTC from IEEE Xplore.  Restrictions apply.

![Comparison of Q factors of inductors with different metal widths: our model (solid line) and experiment (](./figures/figure_07.png)

![Comparison of Q factors of inductors with different metal widths after etching the substrate: our model (solid line) and numerical simulation (](./figures/figure_08.png)

---

<!-- Page 7 -->

TONG AND TSUI: PHYSICAL ANALYTICAL MODEL OF MULTILAYER ON-CHIP INDUCTORS 1149

K. Y. Tong was born in Hong Kong, in 1951. He received the B.Sc. (Eng.) degree in electrical engineering from Hong Kong University, Pokfulam, Hong Kong, in 1971, and the M.Sc. degree in electronics from the Chinese University of Hong Kong, Shatin, Hong Kong, in 1974. He was a Senior Engineer with the NCR prior to joining The Hong Kong Polytechnic University, Kowloon, Hong Kong, in 1977. He is currently an Associate Professor with the Department of Electronic and Information Engineering, The Hong Kong Polytechnic University. He has authored or coauthored over 50 journal papers. His research interests include MOS devices and circuits, silicon thin-ﬁlm devices, and ferroelectric thin ﬁlms.

C. Tsui, photograph and biography not available at time of publication.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:43 UTC from IEEE Xplore.  Restrictions apply.
