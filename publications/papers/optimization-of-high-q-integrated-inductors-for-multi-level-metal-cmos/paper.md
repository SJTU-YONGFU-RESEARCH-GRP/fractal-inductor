<!-- Page 1 -->

# Optimization of High Q Integrated Inductors for Multi-Level Metal CMOS

R. B. Merrill, T. W. Lee, Hong You, R. Rasmussen, L. A. Moberly

National Semiconductor, Santa Clara, Ca.

## Abstract

As the frequency standards for communication and other types of integrated circuits increases into the Gigahertz range, the use of integrated inductors becomes more and more feasible. Unfortunately application of integrated inductors is hampered by a lack of design tools; and also useful models for how inductor properties vary with layout and how the inductor interacts with its environment. In this paper we will discuss these issues and also analyze what we believe to be the optimal inductor layout for an unspecialized multi-layer metal submicron CMOS process. Finally we will conclude with a practical example of a 600 MHz communication circuit that can benefit from availability of a good integrated inductor.

Integrated Inductor Design

Integrated inductors become more practical as frequencies increase for several reasons. First, Q increases with frequency as shown in equation 1 of Table 1. The actual improvement is somewhat less than proportional because of increased radiation loss at high frequencies, as will be discussed later. Inductors implemented with multi-chip modules (MCM) have been used successfully but the associated wiring must be considered in the overall circuit performance. In fact, bond wires have been proposed as stand alone inductor elements [I].

## Table 1. Basic inductor equations

# Q = "ox quality factor of inductor

## L (1)

## (2) L = n: r2 n2 1 inductance of solenoid r = radius, 1 = length, n = loops / length

## skin depth 1 P

Equation 2 in table 1 is the basic equation for inductance of a solenoid, from which some insight can be gained into optimal integrated inductor layout. First, inductance depends strongly on the radius of the inductor, which implies a ring shaped layout would be more efficient than a spiral. However as diameter increases the area of the inductor increases which in turn increases radiative loss to substrate. Equation 2 also implies that inductance depends strongly on the number of turns per unit volume, which is the motivation for considering inductors

0-7803-2700-4 $4.00 01995 IEEE

made up by connecting different layers of interconnect in series, as shown in figure 1. Figure 3 shows a SEM cross section of this type of inductor with the path of current flow indicated. Note that with this type of layout, there are no crossovers so that every available layer of metal contributes as much as possible to mutual inductance. The .65 pm process summarized in table 2 was used to manufacture this and all other inductors in this paper. -

figure 3 cross sectio

150 um cvcle oprol

M: In MYMS nut

Figure 1. Circular M3/M2/M1 series inductor layout

One important design variable in layout of integrated inductors is linewidth. Larger linewidth lowers the DC resistance of the inductor but increases the area and therefore the AC loss, so that there is an optimum value of linewidth for a given siituation which will yield the best possible Q [2].

Table 2. Process parameters

SO1 silicon/oxide thickness : 1 .7 ym / I ym / p- sub epi thickness/surface doping: 5.0 pm / 30 C2 cm metal- 1 to substrate dielectric thickness 1250 nm metal-] thickness 750 nm .055 Wsq Ti/TiN/AlCu/TiN metal-:! to metal- 1 dielectric thickness 940 nm metal-2 thickness 750 nm .055 C2/sq Ti/TiN/AICu/TiN metal-3 to metal-2 dielectric thickness 940 nm metal-3 thickness 950 nm .040 Q/sq Ti/TiN/AlCu/TiN Via-1 resistance .3 ohms Via-2 resistance .2 ohms - - 3%. /.I

IEDM 95-983

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:19:28 UTC from IEEE Xplore.  Restrictions apply.

![Circular M3/M2/M1 series inductor layout](./figures/figure_01.png)

---

<!-- Page 2 -->

Results

Figure 2 shows the absolute value of the impedance vs. frequency for the inductor of figure 1, measured as shown in table 6. Table 6 also shows the assumptions that were made to extract Q, the high and low frequency inductance, the high and low frequency effective loss resistance, and the parasitic capacitance from the self resonant frequency data and low frequency data. The low frequency loss is modeled as a resistor (RLF) reflecting metal line sheet p, and high frequency loss is modeled as a resistor (RAc ) reflecting radiative loss. The parasitic capacitance is modeled as a capacitor (C,) in parallel with the inductance representing the interlayer metal capacitance; and a capacitance to substrate (C,,,).

## Table 3. Comparison of inductor characteristics for different substrates

One of the most important issues with integrated inductors is radiative loss to the substrate. Skin depth as calculated from equation 3 in table 1 is on the order of hundreds of microns for typical cmos substrates, which is most of the thickness of a normal die. Therefore a considerable amount of energy will propagate into the substrate and be dissipated. Table 3 shows the results of an experiment in which inductor properties were investigated as a function of substrate material. The difference between the low frequency loss represented by RLF , and the high frequency loss represented by RR, is a measure of the loss due to radiation.

## Table 4. Comparison of multiple layer inductors

I I inductance (nH) I resistance (Q) I

1 M1 only ] 2.06 I 9.8 I

7.7 1 19.6 16.7 26.2

M 1 ,  M2 series

MI, M2, M3 series

1 MI, M2, M3 parallel I 1.84 I 3.49 I

Note that the high frequency loss due to radiation is lower for epi substrate, and as a result the Q is higher. This is because the low resistivity of the epi substrate reflects some of the energy that would be dissipated in the SO1 and non-epi substrates.

984-IEDM 95

## Table 5. Circular vs square inductor layout.

2.99 15.3 65.4 I .40

square 25.6 15.8 2.04

Table 4 shows how the multiple layer inductor can improve the loss to substrate. The simulation results shown are for 3 turn spirals using one, two, and three layers of metal connected in series; as well as a 3 turn spiral with all layers connected in parallel [3]. Although the ratio of inductance to DC resistance is approximately the same for M 1 / M2 / M3 series spiral as compared to a MI / M2 / M3 parallel coil, the inductance per unit area for the series coil is 9 times high for the series coil. This results in less radiative loss to substrate, and as can be seen in table 3 AC loss is comparable to or larger than DC loss.

Table 5 is another example of how high and low frequency loss can be used to understand and optimize integrated inductor design. In this case the ratio of RREs and RLF shows that circular inductor layout does not offer a significant advantage over rectangular layout, which is fortunate since circulate layout is much more difficult to generate.

Circuit Example

One important component of modern communication ICs is the voltage controlled oscillator (VCO), commonly used in phase locked loops to track the incoming signal or extract information from it. One of the most important issues with VCO design is phase jitter, which often determines the performance of the receiver due to the uncertainty it imposes on timing information available. The most common integrated CMOS VCO design is the ring oscillator, with the frequency controlled by current metering. With this type of design the output frequency of the oscillator is subject to noise from many sources, such as substrate crosstalk, power supply coupling, or transistor noise.

The oscillator stage shown in figure 4 makes use of an LC tank to stabilize the ring frequency. Figure 5 shows the output spectrum of a 3 stage ring oscillator using the cell of figure 4. The phase noise is approximately 20 dB lower than a traditional VCO without an LC tank. The center frequency varied less than 3% over a range of 4: 1 in current bias, meaning that the oscillation frequency is controlled by the LC tank (a normal CMOS ring VCO would have had a variation of up to 10: 1 in frequency with this amount of variation in current bias). Note also in figure 5 that the selectivity of the oscillator is very high, on the order of 10 ppm. This is because the ring will only allow propagation of the frequency consistent with the resonant fre-

## 38.7.2

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:19:28 UTC from IEEE Xplore.  Restrictions apply.

---

<!-- Page 3 -->

quency of the LC tank. The good selectivity and low phase noise of this circuit together show that practical RF circuits can benefit from integrated inductors with relatively low Q.

Another important element of the circuit of figure 4 is the varactor, consisting of diodes dl and d2. These are composed of p+ to NLDD junction capacitors (figure 6), which have a large voltage coefficient of capacitance. Figure 7 shows the tuning characteristic of the LC VCO. Measurements agree with simulation results except for the relatively large temperature dependence of operating frequency, which restricts the useful range of the VCO to the overlap between the high and low temperature ranges. This temperature dependence is thought to be related to the interaction between the inductor and the substrate. As the temperature increases the substrate resistance increases, so the inductance will increase because the substrate looks less like a ground plane, which in close proximity can reduce inductance. An experiment in which a layer of material with a lower temperature coefficient of resistance was inserted between the inductor and the substrate increased the useful VCO range over temperature by 20%.

## Table 6. Calculation of L, R and C

## RLF and LLF extracted from s-parameter measurements at 45 MHz

## At resonance:

## measured a0 Am0 Q = -

S R A C

## 1

## 38.7.3

## Conclusion

In this paper we have demonstrated a series coil / spiral inductor implemented in an unmodified 3 layer metal CMOS process with 9 times the inductance per unit area as a traditional spiral integrated inductor, and a Q of 5. It was also found that epi substrates have higher Q due to RF reflection. As a practical example of integrated inductors we presented results for a 600 MHz VCO design stabilized with an LC tank circuit with 20 dB lower phase jitter than a normal CMOS VCO.

## References

[I] J. Cranincks, M. Steyaert, “A CMOS 1.8 GHz Low Phase Noise Voltage Controlled Oscillator with Prescaler”, ISSCC Digest of ’Technical Papers, pp, 266-267, Feb., 1995.

[2] P. Basedau and Q. Huang, “A I GHz, I .SV monolithic Oscillator in I mm CMOS’, Proceedings of the 1994 European Solid State Circuits Conference, pp. 172.175, Sept. 1994.

[3] M. Soyuer, J. N. Burghartz, K. A. Jenkins, S. Ponnapalli, J. E Ewen, W. E. Pence; “Multilevel Monolithic Inductors in Silicon Technology”, Electranics Letters, Vol. 31 no. 5, March 1995.

[4] N. Nguyen, R. Meyer, “A 1.8 GHz Monolithic LC Voltage-Controlled Oscillator”, IEEE Journal of Solid State Circuits, Vol. 27, no. 3, March 1992.

I 3 , 1

## Figure 2. I ZI vs frequency for 3LW3 turn inductor

IEDM 95-985

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:19:28 UTC from IEEE Xplore.  Restrictions apply.

![I ZI vs frequency for 3LW3 turn inductor](./figures/figure_02.png)

---

<!-- Page 4 -->

## Figure 4. LC ring oscillator stage

## p-substrate

## Figure 6: Varactor cross section

986-IEDM 95

## I , J I I I 1 2 3 4 &ne (volts) Figure 7. VCO tuning characteristic

## 38.7.4

## Figure 3. 3 layer three turn inductor on SO1 substrate showing the sequential path of current

## Figure 5. Spectral output of LCVCO

## cathode anode Q E37 n-well

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:19:28 UTC from IEEE Xplore.  Restrictions apply.

![3 layer three turn inductor on SOI substrate showing the sequential path of current](./figures/figure_03.png)

![LC ring oscillator stage](./figures/figure_04.png)

![Spectral output of LCVCO](./figures/figure_05.png)

![Varactor cross section](./figures/figure_06.png)

![VCO tuning characteristic](./figures/figure_07.png)
