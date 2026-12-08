<!-- Page 1 -->

# MODELING OF SPIRAL INDUCTORS ON LOSSY SUBSTRATES FOR RFIC APPLICATIONS

R. D. Lutz, Y. Hahm, A. Weisshaar, 17. K. Tripathi Electrical and Computer Engineering Department Oregon State University Corvallis, Oregon 97331

A. Grzegorek, W. McFarland, HP Labs, Palo Alto, CA 94304 J. Meyer, HP EEsof, Santa Rosa, CA 95403

and

Abstract-A modeling technique for planar microstrip spiral inductors in the presence of lossy media, such as in CMOS and bipolar technologies, is presented. The new model for spiral inductors incorporates the frequency dependent substrate effects via analysis of the the 'skineffect' mode of the microstrip structure.

I. Introduction

FIC designs in lossy media incorporating pas- It sive structures such as microstrip spiral inductors require modeling techniques which properly address the loss mechanisms involved, particularly those losses due to semiconducting substrate effects. Spirals fabricated in Si-based circuits often yield poor quality factors due to highresistivity metallization and lossy substrates. In addition, substrate current s can adversely affect the inductance of a spiral for certain frequencies arid substrate conductivities. Numerous design techniques for spiral inductors attempting to improve performance have been proposed and tested, including the use of multiple metallization layers in parallel [l], high resistivity substrates [2], as well as air suspended spirals [3]. While the properties of microstrip lines above lossy media have been studied extensively, [4],[5]: current modeling techniques for spirals fabricated on lossy substrates do not properly incorporate all substrate effects. particularly substrate currents, which can have a dominating effect for certain frequencies. substrate conductivities, and geometries. Hence. a general analysis of the sub-

313

0-7803-4439-1/98/$10.00 0 1998 IEEE

Si02- "11

## Si

Fig. 1. Example of a Si-SiOz-based spiral structure

strate effects and development of a modeling technique is necessary for both simple single-level spirals (SLS) as well as more complex structures such as the designs described in [1]-[3]. This paper presents a new modeling technique for spirals mounted over moderately conductive substrates (e.g. a = lo4 S/m)? such as those used in CMOS RFICs. The analysis and simulations are performed for cases of SLS's in oxide over bulk Si substrates. An example structure is shown in Fig. 1.

11. General Modeling Techniques

For a general spiral structure above a low-loss substrate, the modeling methodologies are well known and generally consist of lumped element

1998 IEEE Radio Frequency Integrated Circuits Symposium

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:10 UTC from IEEE Xplore.  Restrictions apply.

![Example of a Si-SiOz-based spiral structure](./figures/figure_01.png)

---

<!-- Page 2 -->

equivalent circuits [6]. Partial inductances and capacitances may be determined from closed form equations [7],[8] and, when included with the strip resistance, form the basis of an equivalent circuit representation for a low-loss structure. Additional losses due to conductor metallization skin depth and imperfect dielectrics may also be easily incorporated. Likewise, equivalent circuit models for spirals based in Si-Si02 systems have been developed for ‘high’-resistivity substrates (e.g. 10 S/m) [1],[9]. Typically, the substrate losses are addressed via inclusion of shunt conductances to represent the Silicon substrate and associated transverse (shunt) currents. This proves to be sufficient for conductivities on the order of 10 S/m or less, and frequencies in the low Gigahertz range. However, when the product of conductivity and frequency (aw) becomes significantly large, the skin depth, S = l / d s ,  of the semiconducting substrate is small, and the existing equivalent circuit spiral models are not adequate. Thus. additional effects must also be addressed and included in an accurate model for these spiral inductors with higher conductivity substrates and frequencies of operation.

111. Microstrip in Si-Si02

First, we consider propagation characteristics of an Si-SiO2 microstrip configuration as a basic element of the planar spiral inductor. The planar conductor is above a double layer substrate consisting of oxide over bulk Silicon. As described in the literature [4], three fundamental modes; namely, slow-wave, skin-effect . and quasi-TEM, will propagate in such a system, each having a certain frequency range for a given set of material paramet,ers. Of particular interest for the case of the microstrip spirals in CMOS technology investigated in this paper is the skin-effect mode. as this is the propagating mode near the first resonance. The skin-effect mode begins to propagate when the skin depth 6 is on the same order as or less than the Silicon substrate height. In other words. with increasing frequency. the semiconducting substrate begins to behave as a lossy con-

// /i-;T’”

Si%

‘2.4? Si

I -

Fig. 2. Equivalent circuit for Si-Si02 microstrip coupled lines in skin effect mode

ductor wall and the longitudinal currents, which lower inductance per unit length, are closer to the Silicon/oxide interface. Application of Wheeler’s method (incremental inductance rule) [lo] to this case yields an inductance and associated loss that are both frequency dependent. An equivalent circuit model for a Si-Si02 coupled microstrip line codguration is shown in Fig. 2. The capacitances and shunt conductances are determined via a quasi-static Spectral Domain Analysis (SDA) [113 with complex dielectric constants. Distributed inductances and resistances are calculated using a modified Partial Element Equivalent Circuit (PEEC) [8] methodology including a frequency dependence to account for the skin effect mode. The frequency dependent series resistances incorporate t,he effects of finite skin depth in the metallization as well as loss in the semiconducting substrate.

IV. Spiral Model for High asi

The coupled line model described in the previous section forms the basis for an equivalent circuit model for a complete spiral. Such a distributed model is constructed by subdividing the structure and computing an equivalent circuit for each straight section (or leg) and including all capacitive and inductive coupling terms. This distributed model may become unnecessarily complex for a large number of discretizations, hence, it is desirable to have a means for model reduction. This may be accomplished via construction of an n-section ladder network, as shown in Fig. 3, where n is the number of turns. The reduced model gives virtually the same performance in the frequency range of interest, which is usually from dc to the first resonance. The order, n, of this par-

314

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:10 UTC from IEEE Xplore.  Restrictions apply.

![Equivalent circuit for Si-Si02 microstrip cou- pled lines in skin effect mode](./figures/figure_02.png)

---

<!-- Page 3 -->

Cm’ Cm’

Fig. 3. Synthesis of a ladder network from the distributed model for turns of a spiral inductor

ticular circuit is, in general, high enough to sufficiently approximate the response of the original distributed model.

V. Simulation/Measurement Results

As an example of a structure with relatively low substrate conductivity, a 5 nH spiral from [9] with asi = 10 S/m is simulated using a model which does not, address the skin effect mode. The results are adequate for this particular structure, as can be observed in Fig. 4. Next, we consider a 10 nH spiral fabricated in CMOS t.echnology with asi = lo4 S/m. Fig. 5 shows a comparison of three models with measured data. The proposed distributed model and corresponding ladder network (Fig. 3) properly account for the skin effect mode, in contrast to the model that only incIudes shunt conductances to represent, the substrate losses. It is clear that the

3 15

‘b 1 2 3 Frequency (GHz) 4

(b) Fig. 4. Comparison of (a) inductance and (b) quality factor for simulations without Si substrate effects (-) versus measured data (0) [9] for a 5 nH spiral with asi = 10 S/m

inclusion of the substrate skin effect is necessary for accurate modeling of the structure. In addition, it is observed that the ladder network approximation yields a response virtually identical to the distributed model for frequencies from dc to near the first resonance.

VI. Conclusion

The frequency dependent behavior of microstrip in lossy media, such as in Si-SiOz-based struc-

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:10 UTC from IEEE Xplore.  Restrictions apply.

![Synthesis of a ladder network from the dis- tributed model for turns of a spiral inductor](./figures/figure_03.png)

![Comparison of (a) inductance and (b) quality factor for simulations without Si substrate effects (-) versus measured data (◊) [9] for a 5 nH spiral with σ_Si = 10 S/m](./figures/figure_04.png)

---

<!-- Page 4 -->

40c

I 1- I .I. . . , . ..I.. .. . . . I I : I I : I

-

v T25

I

2.5

4 2

1.5

1

0.5

0 0 0.5 1 1.5 2 2.5 3 3.5 Frequency (GHz)

(b)

Fig. 5. Comparison of (a) inductance and (b) quality factor for simulations with (-. distributed, .. ladder) and without (- -) Si substra.te effects, versus measured data (-)

tures, necessitates a model which can accurately account for all dominant substrate effects. The proposed model for spiral inductors on lossy substrates are in better agreement with measured data for higher conductivity-frequency products (crw’s) than previous models which only address transverse currents. as demonstrated in the preceding section. In conclusion, it is seen that the skin-effect mode must be considered for accurate analysis and modeling of spiral inductors fabricated on lossy substrates as in CMOS technology.

Acknowledgement

This work was supported in part by HP EEsof, Santa Rosa, CA.

References

[l] J. N. Burghartz, M. Soyuer, and K. A. Jenkins, “Microwave Inductors and Capacitors in Standard Multilevel Interconnect Silicon Technology,” IEEE Trans. Microwave Theory Tech., Vol. MTT-44, pp. 100-104, Jan. 1996. [2] J. Lin et al., “Accurate Design of Inductors on Multi-Chip Module using High-Resistivity Silicon Substrate,” Proc. IEEE 1996 Mtg. EPEP, pp. 187189, October 1996. J. Y.-C. Chang, A. Abidi, and M. Gaitan, “Large Suspended Inductors on Silicon and Their Use in a 2-pm CMOS RF Amplifier,” IEEE Electron Device Letters, Vol. 14, No. 5, pp. 246-248, May 1993. H. Hasegawa, et al., “Properties of Microstrip Line on Si-Si02 System,” IEEE Trans. Microwave Theory Tech., Vol. MTT-19, pp. 869-881, Nov. 1971. J. P. K. Gilb and C. A. Balanis, “MIS Slow-Wave Structures Over a Wide Range of Parameters,” IEEE Trans. Microwave Theory Tech.. pp. 21482154, Vol. MTT-40, No. 12, Dec. 1992. E. Pettenpaul et al., “CAD Models of Lumped Elements on GaAs up to 18 GHz,” IEEE Trans. Microwave Theory Tech., pp. 294-304, Vol. MTT36, Feb. 1988. H. M. Greenhouse, “Design of Planar Rectangular Microelectronic Inductors,” IEEE Trans. Parts, Hybrids, and Packaging, vol. PHP-10, pp. 101109, June 1974. [8] A. E. Ruehli, “Equivalent Circuit Models for Three-Dimensional Multiconductor Systems” IEEE Trans. Microwave Theory Tech., Vol. MTT22, pp. 216-221, Mar. 1974. J. R. Long and M. A. Copeland, “The Modeling, Characterization, and Design of Monolithic Inductors for Silicon RF IC’s.’’ IEEE J. Solid State Circuits, Vol. 32, No. 3, pp. 357-369, Mar. 1997. [lo] H. A. Wheeler, “Formulas for the skin effect,” Proc. IRE, vol. 30, Sept. 1942, pp. 412-424. [ll] R. T. Kollipara and V. K. Tripathi, “Spectral Domain Analysis of Multiconductor Structures with Rectangular and Trapezoidal Cross Sections,” Microwave and Optics Letters, John Wiley, Jan. 1990.

[3]

[4]

[5]

[6]

[7]

[9]

316

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:10 UTC from IEEE Xplore.  Restrictions apply.

![Comparison of (a) inductance and (b) quality factor for simulations with (-. distributed, .. lad- der) and without (- -) Si substra.te effects, versus measured data (-)](./figures/figure_05.png)
