<!-- Page 1 -->

IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 65, NO. 2, FEBRUARY 2017 423

# Optimized Toroidal Inductors Versus Planar Spiral Inductors in Multilayered Technologies

J. M. Lopez-Villegas, Senior Member, IEEE, N. Vidal, and Jesús A. del Alamo, Fellow, IEEE

Abstract—This paper is aimed to compare the performance of toroidal inductors and planar spiral inductors in multilayered technologies, in terms of achievable inductance density. The optimization of planar toroidal inductors in multilayered substrates is investigated theoretically, and closed formulae are derived for their inductances as a function of geometrical parameters. The obtained model is validated by experimental results and electromagnetic simulation. From the comparison of the inductance of toroidal inductors and compact spiral inductors, a selection rule is proposed to choose the most suitable topology that leads to the most compact design.

Index Terms—Inductance calculation, inductor design, inductor selection rules, magnetic passive components, toroidal inductor, toroidal inductor optimization.

I. INTRODUCTION T OROIDAL inductors and transformers in discrete form are widely used in low frequency power electronics applications. One prime example of such applications is power conversion. The increase in switching frequency allows greater compactness and better performance of power converters [1], [2]. Increasing the switching frequency means less demand for energy storage and consequently smaller values of passive components. However, it is not clear how the sizes of passive components scale down with increasing frequency, without degrading their overall performances. This fact is particularly important in the case of magnetic components, such as toroidal inductors and transformers, because of their relatively big sizes, far larger than the other parts in the converter system. In the RF band of the electromagnetic (EM) spectrum, planar spiral inductors have been widely used in the design of radio frequency integrated circuits, intended to work in the GHz range and beyond [3], [4]. The main concern when using these passive components is area consumption. Scaling-down frequency from the GHz range means the need for higher

Manuscript received July 21, 2016; revised November 22, 2016; accepted December 17, 2016. Date of publication January 16, 2017; date of current version February 8, 2017. This work was supported in part by the Spanish Secretary of State for Research, Development and Innovation under Project TEC2013-40430-R and in part by the Spanish Secretary of State for Education, Professional Training and Universities under Project PRX12/00169. This paper is an expanded version from the IEEE RFIC Symposium, San Francisco, CA, USA, May 22–24, 2016. J. M. Lopez-Villegas and N. Vidal are with the RF Group, Department of Electronics, University of Barcelona, E-08028 Barcelona, Spain (e-mail: jmlopez@el.ub.edu; nvidal@ub.edu). J. A. del Alamo is with the Microsystem Technology Laboratories, Massachusetts Institute of Technology, Cambridge, MA 02139 USA (e-mail: alamo@mit.edu). Color versions of one or more of the ﬁgures in this paper are available online at http://ieeexplore.ieee.org. Digital Object Identiﬁer 10.1109/TMTT.2016.2645571

values of inductance that can only be achieved by increasing the number of turns of the coils. This leads to an increase in losses and integration area, which makes their use less attractive. According to this, at intermediate frequencies that are likely to become relevant for future power switching applications based on novel GaN power transistors, it is not clear which of these inductor designs, toroidal or planar spiral, is preferable. These intermediate frequencies would roughly correspond to very high frequency band, from tens of MHz to a few hundreds of MHz. However, there are not yet clear criteria on what inductor topology to choose for a given application. Contributing to the establishment of such criteria is one of the main objectives of this paper. When comparing toroidal inductors with planar spiral inductors, we have to be sure that the best candidates for both the topologies are selected. For instance, square, hexagonal, octagonal, and circular planar spiral geometries have been studied in terms of related inductance [5]. Hollow inductor geometry [6] and tapered inductor geometry [7] have also been considered. If we focus on achieving the highest possible inductance density (i.e., achievable inductance over the volume required to implement the component), the compact planar spiral inductor would be the best candidate of its kind. However, it is not clear which would be one of the toroidal inductors. The optimization of the design of toroidal inductors has been considered previously [8]. In this seminal paper, the problem of achieving the highest inductance with the shorter length of wire is addressed. In this paper we deal with planar toroidal inductors fabricated using multilayered technologies. Wire length is no longer a concern. Now, metal strip, width and pitch, number or turns, and distance between via holes are the key geometrical parameters. Determining the optimum toroidal inductor geometry to achieve the highest possible inductance density is also a main objective of this paper. This paper is an expanded version of [9]. A more in-depth analysis of the toroidal geometry as well as new experimental and simulation results are presented to reinforce the soundness and accuracy of this paper. This paper is divided as follows. In Section II, the model of toroidal inductors in multilayered technologies is presented. Closed formulae for the inductance of the component as a function of geometrical parameters are derived from a theoretical analysis. As a result, an optimum inductor geometry is proposed to maximize the achievable inductance density. Section III of this paper brieﬂy considers the comparison between toroidal and planar spiral inductor modeling. As a result, inductor selection rules as a function of geometrical

0018-9480 © 2017 IEEE. Personal use is permitted, but republication/redistribution requires IEEE permission. See http://www.ieee.org/publications_standards/publications/rights/index.html for more information.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:38 UTC from IEEE Xplore.  Restrictions apply.

---

<!-- Page 2 -->

424 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 65, NO. 2, FEBRUARY 2017

Fig. 1. Top: schematic of a toroidal inductor in multilayer technology. Bottom: relationship between main geometrical parameters.

parameters are derived and discussed. Section IV presents experimental data and EM simulation results for both inductor topologies. The obtained results validate the proposed toroidal inductor model, as well as the proposed inductors selection rules. In Section V, the application of selection rules to ﬁnd optimum inductor designs for different standard multilayered technologies is discussed. Finally, Section VI concludes this paper.

II. MULTILAYER TOROIDAL INDUCTOR MODELING

Fig. 1 shows an example of a toroidal inductor constructed using strips on the top and bottom surfaces of a multilayer substrate. Via holes through the substrate are used to close each turn. On the left-hand side, a via hole is removed to provide a feed point for current injection. Provided the number of turns is high enough (i.e., N >> 1), the inductance of this toroid is given as [10], [11]

2π ln b

 + Lo (1)

L = μ N2h

a

where μ is the substrate permeability, N is the number of turns, h is the substrate thickness, a and b are the inner and outer radii, respectively, and Lo, is the inductance of the spur-shaped loop that remains when the substrate thickness h collapses to zero. To calculate Lo, the usual approximation consists in assuming that the spur-shaped loop behaves like an average circular loop [12]. Under this assumption, the

inductance Lo is given as

 ln  8b + a

 −2  . (2)

Lo = μb + a

b −a

2

The contribution of Lo to the overall inductance used to be small in comparison with the ﬁrst term in (1) and usually can be neglected in a ﬁrst approach. Expression (1) can be rewritten in a more convenient way if we perform an in-depth analysis of the toroid geometry shown in Fig. 1. The most important parameter is the minimum distance between via holes d. For instance, given a number of turns N and the inner radius a of the toroid, it holds that

a = d

2 sin  π

N  (3)

which can be approximated by

a ≈Nd

2π . (4)

The error of the value given by (4) with respect to the exact value given by (3) is less than 5% when N ≥6. According to (4), the inner radius a increases as N. Taking into account that the upper limit of the inner radius a is the outer radius b, then the maximum number of turns of the toroid, Nmax can also be related to the design parameter d according to the following expression:

b ≈Nmaxd

2π . (5)

In (5), we also assume Nmax ≥6. Combining (4) and (5) the relationship between a, b, N, and Nmax can be found as

R = a

b ≈ N

Nmax . (6)

Therefore R is either the ratio between the number of turns and the maximum number of turns, or the ratio between the inner and outer radii of the toroid. Replacing (4), (5), and (6) into (1) we ﬁnally obtain the following expression for the inductance:

d2 R2 ln  1

 +Lo (7)

L = μ V

R2

where V is the total volume occupied by the toroid, which is equal to

V = πb2h. (8)

If we neglect the effect of Lo the inductance given by (7) shows a maximum value Lmax given as

Lmax = μ V

d2e (9)

where e is Euler’s number. The inductance maximum is achieved for an optimum value of the ratio R given as

Ropt = 1

√

e = 0.6065 . . .. (10)

Fig. 2 shows the inductance according to (7) normalized to its maximum Lmax as a function of R. The inﬂuence of Lo is removed. The insets in the plot are schematic views of the inductor geometries corresponding to different values of R.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:38 UTC from IEEE Xplore.  Restrictions apply.

![Top: schematic of a toroidal inductor in multilayer technology. Bottom: relationship between main geometrical parameters.](./figures/figure_01.png)

---

<!-- Page 3 -->

LOPEZ-VILLEGAS et al.: OPTIMIZED TOROIDAL INDUCTORS VERSUS PLANAR SPIRAL INDUCTORS 425

Fig. 2. Normalized inductance plot of a toroidal inductor as a function of the geometrical ratio R. Insets: layout views of the inductors for different values of R.

Note that values of R > Rmax lead to inductor geometries with a big empty area in the center. On the contrary, values of R < Rmax lead to inductor geometries with empty space in the periphery. In both the cases, the consequence is a decrease of the inductance with respect to the maximum. According to this, for a given size (i.e., volume) of the toroidal inductor, the equivalent inductance achieves its maximum value when the inner radius a is about 60%–61% of the external radius b, regardless of the number of turns or metal strip width.

III. TOROIDAL VERSUS PLANAR SPIRAL MODELING

To point out the advantages or disadvantages of using multilayer toroidal inductors, it is mandatory to compare their performances with those of planar spiral inductors. Planar spiral inductors of different shapes (i.e., circular, octagonal, or square) have been used for decades in integrated and/or multilayer technologies [3]–[6]. There is a vast literature available concerning the modeling of planar spiral inductors, including measurement ﬁtting modeling, numerical simulations, and closed analytical formulae [13]. For the comparison we are going to use a proposed closed formula for planar spiral inductors that has shown to be rather accurate [5]. According to this paper, the inductance of planar spirals can be written as

 ln c2

 +c3ρ + c4ρ2  . (11)

L = μ N2davgc1

ρ

2

This formula can be applied to different spiral shapes, as long as the correct set of parameters c1, c2, c3, and c4, is selected. For comparison sake we will focus on the circular spiral case, which corresponds to c1 = 1, c2 = 2.46, c3 = 0, and c4 = 0.2. The schematic view of a circular planar spiral is depicted in Fig. 3. The rest of the parameters in (11), N, davg, and, ρ are also related to the inductor geometry. N identiﬁes the number of turns of the spiral, and parameters davg and ρ are dependent on the inner di and outer do dimensions of the spiral, as follows:

davg = do + di

2 (12)

Fig. 3. Schematic of a circular planar spiral inductor.

and

ρ = do −di

do + di . (13)

In [5], the parameter ρ is called the “ﬁll factor” because it quantiﬁes the coverage of the allowed area by the spiral. For instance, a compact spiral covering the whole allowed area would correspond to the case ρ = 1 or di = 0. From all circular spirals, the compact geometry has the highest inductance. For this inductor (11) can be rewritten as

Lmax = kμN2 do

2 (14)

where k = 0.55. Comparing Figs. 1 and 3, we can establish the following correspondences: ⎧ ⎪⎪⎪⎨

do = 2b di = 2a w + s = d Nd ≈b −a.

(15)

⎪⎪⎪⎩

For comparison purposes, replacing (15) into (14) in the compact case (i.e., di = 0, or, a = 0) leads to a more convenient expression of the inductance

Lmax = kμ Sb

πd2 . (16)

The parameter S is the total area occupied by the spiral, which is given as

S = πb2. (17)

Let us now compare the inductance of the compact spiral, given by (16) and (17), with the maximum inductance of a toroid, given by (8) and (9). There is a different behavior of the inductances with respect to the external radius b. In the case of the spiral, the inductance is proportional to b3. On the contrary, for the toroid the inductance is proportional to b2. Accordingly,

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:38 UTC from IEEE Xplore.  Restrictions apply.

![Normalized inductance plot of a toroidal inductor as a function of the geometrical ratio R. Insets: layout views of the inductors for different values of R.](./figures/figure_02.png)

![Schematic of a circular planar spiral inductor.](./figures/figure_03.png)

---

<!-- Page 4 -->

426 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 65, NO. 2, FEBRUARY 2017

Fig. 4. Top: prototype examples of PCB spiral. Bottom: optimum toroidal inductors.

for small values of b, a higher inductance density is expected for the toroidal topology than for the spiral topology, and vice versa. To determining the crossing point between these two behaviors we have calculated the ratio between both the inductances. It is easy to ﬁnd that

Lmax−spiral

Lmax−toroidal = k e

π b

h (18)

where b/h is the aspect ratio of the inductors cross section. The crossing point at an inductance ratio equal to unity determines a threshold for the aspect ratio, which is equal to

th = eπ

Lmax−spiral

Lmax−toroidal = 1 ⇒b

k = 2.1. (19)

h

Consequently, when b/h < 2.1, then the toroid outperforms the circular planar spiral in terms of achievable inductance. On the contrary, when b/h > 2.1, then the circular planar spiral outperforms toroid. This result stablishes a general selection rule that must be validated experimentally.

IV. EXPERIMENTAL AND EM SIMULATION RESULTS

The set of samples studied in this paper consist of toroidal and planar spiral inductors fabricated using the standard FR4 printed circuit board (PCB) technology and low temperature coﬁred ceramic (LTCC) technology. A design of experiments, varying geometrical parameters, has been performed to obtain all the required inductors prototypes to validate all aspects of the previous theoretical study.

A. Sample Preparation

Fig. 4 shows examples of the obtained PCB inductors. Fig. 5 shows inductor prototypes fabricated using two LTCC technologies, from Themex Ceramix (white) and Heraeus (blue). In the case of toroidal inductors, the most important design parameter is the minimum distance between adjacent via holes d, which is equal to 600 μm for PCB inductors and 500 μm for LTCC inductors. The width of the metal traces w is equal to 450 and 300 μm, respectively. The minimum metalto-metal spacing s is equal to 150 μm using PCB and 200 μm

Fig. 5. Example of LTCC inductor prototypes. Left (ﬁrst column): using Themex ceramics technology. Right (two next columns): using Heraeus technology.

Fig. 6. PCB single-winding toroidal inductor. Left: using a substrate thickness h = 1.57 mm. Right: same inductor corresponding to the limit h ≈0.

using LTCC. In the case of spiral inductors, the most important design parameter is the pitch, which is equal to p = w + s. For comparison purposes, w and s are kept constant all over the spiral, and equal to their minimum values, so that p = d. The via hole diameter is equal to 300 μm, using PCB technology, and 150 μm, using LTCC technology. To study the effect of the substrate thickness h, three equal sets of PCB toroidal inductors have been fabricated. The ﬁrst one corresponds to a substrate thickness h = 1.57 mm and the second to h = 0.83 mm. To account for the case corresponding to h ≈0, the third set of samples has been obtained by merging the top and bottom layers of the toroid on the top surface of the PCB. This design is depicted in Fig. 6. On the left-hand side of the ﬁgure, there is a toroid performed using a 1.57 mm thick PCB substrate. On the right-hand side we can see the same inductor when the substrate thickness is h ≈0. The result is a spurshaped loop that will also contribute to the overall inductance. Only one via hole is kept to connect the right extreme of the loop with the ground line on the bottom layer.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:38 UTC from IEEE Xplore.  Restrictions apply.

![Top: prototype examples of PCB spiral. Bottom: optimum toroidal inductors.](./figures/figure_04.png)

![Example of LTCC inductor prototypes. Left (ﬁrst column): using Themex ceramics technology. Right (two next columns): using Heraeus technology.](./figures/figure_05.png)

![PCB single-winding toroidal inductor. Left: using a substrate thickness h = 1.57 mm. Right: same inductor corresponding to the limit h ≈0.](./figures/figure_06.png)

---

<!-- Page 5 -->

LOPEZ-VILLEGAS et al.: OPTIMIZED TOROIDAL INDUCTORS VERSUS PLANAR SPIRAL INDUCTORS 427

Fig. 7. PCB custom calibration kit for de-embedding SMA connector and pad effects from the inductor measurements. Clockwise from top-left: open, short, broadband load, and thru.

Fig. 7 shows one of the custom calibration kits that have been fabricated to de-embed the effects of the SMA connector and pads from the inductor measurements. Clockwise from the top-left corner of the ﬁgure, the custom kit consists of open, short, broadband load, and thru. Short and load standards have been fabricated by connecting a surface mount device (SMD) resistor on the edge of the PCB board. A 0  resistor is used for the short, and a 51  resistor for the broadband load. SMD 0603 and SMD 0402 resistors have been used with the 1.57 mm thick and the 0.83 mm thick PCB substrates, respectively.

B. Measurement and Simulation Setups

S parameters have been measured for the whole set of PCB and LTCC inductors and for the custom calibration kits using E5071B Vector Network Analyzer (VNA) from Keysight Technologies (formerly Agilent Technologies). Prior to the measurements the VNA is precalibrated using an N4431-60003 electronic calibration module, also from Keysight Technologies. Then the S parameters of the inductor samples and the standards of the custom calibration kit are measured from 300 kHz to 1 GHz. The de-embedding of the SMA connector and pads is performed using Advanced Design System from Keysight Technologies. This design environment is also used for further analysis of the data. Fig. 8 shows an example of inductor measurements. In the ﬁgure the equivalent inductance and the quality factor of a 24 turns LTCC toroidal inductor are plotted as a function of frequency. Raw data before de-embedding of SMA connector and pads (thin red line) and data after de-embedding (thick black line) are shown together on the same graph. The inset of the ﬁgure depicts the footprint view photograph of the inductor. The SMA connector and pads introduce a parasitic series inductance and parallel capacitance. The removal of the parasitic series inductance after de-embedding is responsible for a decrease L, of the equivalent inductance of about 7 nH. The removal of the parasitic parallel capacitance leads to an

Fig. 8. Equivalent inductance and quality factor as a function of frequency for an LTCC toroidal inductor. Thin red line: raw data before de-embedding of SMA connector and pad effects from the measurements. Thick black line: data after de-embedding.

Fig. 9. Equivalent inductance and quality factor as a function of frequency for an LTCC toroidal inductor. Thick black line: data after de-embedding of SMA connector and pad effects from the measurements. Thin red line: momentum simulation.

increase SRF, of the self-resonant frequency (SRF) of about 300 MHz. The maximum quality factor also increases, from about 22–30, but this is just a consequence of the increase in SRF. EMs have been performed using momentum planar solver from Keysight Technologies. To account for magnetically induced losses on the metal traces [7] and other parasitic effects, thick metal and edge mesh option has been used in all the simulations. Fig. 9 shows an example of the obtained results for the same LTCC inductor in Fig. 8. The equivalent inductance and quality factor are plotted as a function of frequency. The thick black line corresponds to experimental data after de-embedding of SMA connector and pads effects. The thin red line corresponds to the EM simulation results obtained using momentum planar solver. Note the good agreement between experiment and simulation, particularly at low frequency.

C. Toroidal Inductor Results

Fig. 10 shows the quasi-static inductance as a function of the number of turns N for a subset of PCB toroidal inductors studied in this paper. The external radius is b = 4.7 mm in all the cases. The internal radius a is given by (3).

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:38 UTC from IEEE Xplore.  Restrictions apply.

![Equivalent inductance and quality factor as a function of frequency for an LTCC toroidal inductor. Thin red line: raw data before de-embedding of SMA connector and pad effects from the measurements. Thick black line: data after de-embedding.](./figures/figure_08.png)

![PCB custom calibration kit for de-embedding SMA connector and pad effects from the inductor measurements. Clockwise from top-left: open, short, broadband load, and thru.](./figures/figure_07.png)

![Equivalent inductance and quality factor as a function of frequency for an LTCC toroidal inductor. Thick black line: data after de-embedding of SMA connector and pad effects from the measurements. Thin red line: momentum simulation.](./figures/figure_09.png)

---

<!-- Page 6 -->

428 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 65, NO. 2, FEBRUARY 2017

Fig. 10. Plots of the quasi-static inductance of PCB toroidal inductors as a function of the number of turns N. Solid symbols: experimental measurements. Outlined symbols: simulation results. Circles: results for substrate thickness h = 1.57 mm. Triangles: h = 0.83 mm. Squares: h ≈0.

Fig. 11. Corrected values of the quasi-static inductance of PCB toroidal inductors after removal of the spur-shaped loop inductance Lo. Solid symbols: experimental measurements. Outlined symbols: simulation results. Circles and triangles: results for substrate thicknesses h = 1.57 mm and h = 0.83 mm, respectively. Dashed lines: theoretical curves given by (7) without considering the effect of Lo.

The number of turns is N = 12, 18, 24, 30, 32, 36, and 40. The experimental and simulation results for three substrate thicknesses h are plotted together in the same ﬁgure. Data obtained from experimental measurements are plotted using solid symbols. Outlined symbols are used for plotting data obtained from simulation. In order to compare these results with the previous theoretical study carried out in Section II, we need to remove from the quasi-static inductance values the effect of Lo. This can be done by subtracting the quasi-static inductance values corresponding to h ≈0 from the values corresponding to h = 1.57 mm and h = 0.83 mm. Fig. 11. shows the result. The experimental and EM simulation corrected data are plotted together with the theoretical curves given by (7) without considering the effect of Lo. It is important to remark the

Fig. 12. Inductance Lo as a function of the number of turns of PCB toroidal inductors. Solid squares: experimental measurements. Outlined squares: simulation results. Dashed curve: values derived from the average circular loop model. Continuous line: values derived from the proposed corrected model.

good agreement between data and theory, particularly since there are no ﬁtting parameters. The expected values of Lo derived from (2) are plotted in Fig. 12 (dashed curve), together with experimental and simulated data (square symbols). It is clear from the ﬁgure that (2) underestimates the quasi-static loop inductance for all the values of the number of turns we have considered. According to this, the assumption that the spur-shaped loop behaves like an average circular loop is not valid, it is just a ﬁrst approximation. Additional corrections are required to improve the accuracy of the model. To do so, we have to keep in mind that the main difference between the spurshaped loop and the average circular loop is an extra length of the metal trace. Taking this into account, we propose a correction directly proportional to the extra length of the loop with respect to the average circle. It is important to note that the perimeter of the spur-shaped loop is not a linear function of the number of turns N. For a given value of the external radius b, the perimeter P of the loop is given as

(b −a)2 + d

2 . (20)

P= 2N

2

Note that internal radius a is also a function of N, according to (3) or (4). The perimeter of the average circular loop Po is simple given as

Po = π(a + b). (21)

The perimeter given by (20) is plotted together with the perimeter of the average circular loop given by (21) in Fig. 13. There is a big difference in perimeter P = P −Po, for most values of the number of turns N. It initially increases as N increases, then it reaches a maximum, and ﬁnally it decreases as N continues to increase. Eventually, P goes to zero for a maximum number of turns. To explain this behavior, we have to consider the ratio between radii a and b. For small values of N (i.e., a << b), any additional turn adds a spike to the

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:38 UTC from IEEE Xplore.  Restrictions apply.

![Inductance Lo as a function of the number of turns of PCB toroidal inductors. Solid squares: experimental measurements. Outlined squares: simulation results. Dashed curve: values derived from the average circular loop model. Continuous line: values derived from the proposed corrected model.](./figures/figure_12.png)

![Plots of the quasi-static inductance of PCB toroidal inductors as a function of the number of turns N. Solid symbols: experimental measurements. Outlined symbols: simulation results. Circles: results for substrate thickness h = 1.57 mm. Triangles: h = 0.83 mm. Squares: h ≈0.](./figures/figure_10.png)

![Corrected values of the quasi-static inductance of PCB toroidal inductors after removal of the spur-shaped loop inductance Lo. Solid symbols: experimental measurements. Outlined symbols: simulation results. Circles and triangles: results for substrate thicknesses h = 1.57 mm and h = 0.83 mm, respectively. Dashed lines: theoretical curves given by (7) without considering the effect of Lo.](./figures/figure_11.png)

---

<!-- Page 7 -->

LOPEZ-VILLEGAS et al.: OPTIMIZED TOROIDAL INDUCTORS VERSUS PLANAR SPIRAL INDUCTORS 429

Fig. 13. Continuous line and dashed line: perimeters of the spur-shaped loop and average circular loop, respectively, as functions of the number of turns N. External radius b = 4.7 mm. Insets: schematic footprints of the loops for different values of N.

spur-shaped loop. The total increase in perimeter is about 2b. On the contrary, the perimeter of the average circular loop weakly increases. For big values of N (i.e., a ≈b), any additional turn rounds the spur-shaped loop, decreasing its perimeter. At the end the spur-shaped loop becomes a circular loop of radius b, which is equal to the average circular loop. According to the discussion above, we propose the introduction of a correction term to calculate Lo directly proportional to P as

 ln  8b + a

 −2  + lP (22)

Lo = μb + a

b −a

2

where the ﬁtting parameter l is an inductance per unit length. The results given by (22) are shown as a continuous line in Fig. 12. A good ﬁt of both the experimental and simulated results is observed using l = 105 pH/mm.

D. Toroidal Versus Spiral Results

Two sets of compact spiral inductors of different sizes have been designed and fabricated using PCB and LTCC technologies. These sets have been compared with two other sets of toroidal inductors having similar sizes and the optimum ratio Ropt, so that the dc equivalent inductance reaches its maximum. Some of the fabricated devices are shown in Figs. 4 (PCB) and 5 (LTCC, Heraeus samples in the middle and right columns). In Fig. 14, an example of the quasistatic inductance of PCB devices is plotted against the external radius b. Solid symbols correspond to experimental measurements. Outlined symbols correspond to simulation results. Squares correspond to optimum toroidal inductor results corrected from Lo and triangles correspond to spiral inductor results. The dashed curve is the theoretical dependence given by (8) and (9), which varies as b2. The continuous curve corresponds to the closed formula for circular spiral inductors

Fig. 14. Quasi-static inductance of PCB inductors as a function of the external radius b. Solid symbols: experimental measurements. Outlined symbols: simulation results. Squares: optimum toroidal inductor results corrected from Lo. Triangles: spiral inductor results. Dashed line: theoretical dependence given by (8) and (9). Continuous line: closed formula for circular spiral inductors given by (16) and (17) and derived from [5].

Fig. 15. Quasi-static inductance ratio of spiral and toroidal inductors as a function of the inductor aspect ratio b/h. Squares: data for PCB inductors. Circles: LTCC inductors. Continuous line: lineal behavior given by (18). Arrow: threshold value of 2.1 derived from theoretical analysis.

given by (16) and (17) and derived from [5], which is dependent on b3. Good agreement is observed between experiments, simulations, and theory. As expected, we can clearly see a different behavior for both the inductor topologies. In this case, we can observe a cross point for an external radius b ≈3.3 mm. Below this value, the equivalent inductance of a toroidal inductor is bigger than that of a compact spiral of the same size, and vice versa. Finally, Fig. 15. shows the ratio between the quasi-static inductance of spiral and optimum toroidal inductors as a function of the inductor aspect ratio b/h for both the PCB and LTCC technologies. To obtain the quasi-inductance ratios at the same value of b/h, data corresponding to the spiral inductors have been ﬁt with a third-order polynomial of b,

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:38 UTC from IEEE Xplore.  Restrictions apply.

![Quasi-static inductance of PCB inductors as a function of the external radius b. Solid symbols: experimental measurements. Outlined symbols: simulation results. Squares: optimum toroidal inductor results corrected from Lo. Triangles: spiral inductor results. Dashed line: theoretical dependence given by (8) and (9). Continuous line: closed formula for circular spiral inductors given by (16) and (17) and derived from [5].](./figures/figure_14.png)

![Continuous line and dashed line: perimeters of the spur-shaped loop and average circular loop, respectively, as functions of the number of turns N. External radius b = 4.7 mm. Insets: schematic footprints of the loops for different values of N.](./figures/figure_13.png)

![Quasi-static inductance ratio of spiral and toroidal inductors as a function of the inductor aspect ratio b/h. Squares: data for PCB inductors. Circles: LTCC inductors. Continuous line: lineal behavior given by (18). Arrow: threshold value of 2.1 derived from theoretical analysis.](./figures/figure_15.png)

---

<!-- Page 8 -->

430 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 65, NO. 2, FEBRUARY 2017

and then interpolated. In the same ﬁgure the theoretical linear dependence given by (18) is also shown. Once again, good agreement is observed between measurements, simulations, and theory. As expected, below the threshold value of the ratio b/h = 2.1, the inductor topology of choice to achieve the highest inductance density is the toroid. Conversely, above the threshold spirals outperform toroidal counterparts.

V. TECHNOLOGY EFFECTS ON INDUCTOR SELECTION RULES

The comparison in terms of achievable inductance of both the inductor designs (i.e., planar spiral inductor and toroidal inductor) reveals that the key parameter is the aspect ratio b/h. The outer radius b is a design parameter. It can be selected by the designer in order to scale the inductor geometry. On the contrary the substrate thickness h is a technological parameter. Usually, it is not accessible by the designer. According to this, from the point of view of inductor design, the different technologies should be classiﬁed by the substrate thickness. For instance, if we consider an integration technology consisting of a semiconductor bulk with thin intermetal dielectric layers on it, the aspect ratio for most components will be very large, and the natural choice for implementing inductors would be a planar spiral geometry. On the contrary, when using thick intermetal dielectrics or multilayered technologies like LTCC or even PCB the choice is not so clear. It is in this case that depending on the required inductance value the application of the selection rules reported in this paper will give us the optimum inductor design.

VI. CONCLUSION

In this paper a model of embedded toroidal inductors in multilayered technologies is proposed and validated by experimental data and simulation results. The model predicts the whole quasi-static inductance of the component. In addition to the inductance of the toroidal geometry, the proposed model also includes a new approach for modeling of the inductance of the spur-shaped loop, resulting when the substrate thickness trends to zero. We can extract some general conclusion from our theoretical analysis and experimental and simulation results. The ﬁrst is that it is possible to optimize the geometry of toroidal inductors to improve the maximum achievable inductance. The second is that the key parameter to decide whether to use a planar spiral inductor or a toroidal inductor is the aspect ratio b/h. Inductor selection rules have been derived and experimentally validated to obtain the optimum designs that maximize the inductance density. The application of the selection rules using different multilayered technologies has also been discussed. As far as we know, this is the ﬁrst proposed procedure to decide whether to use planar spiral or toroidal inductor geometry, for a given requirement of inductance value and fabrication technology. Further work is under progress to compare other characteristic parameters of these structures, particularly the quality factor and the SRF, to establish additional selection rules.

ACKNOWLEDGMENT

The authors would like to thank Dr. F. M. Ramos from Francisco Albero Electronica, S.A., for the fabrication of the LTCC samples.

REFERENCES

[1] D. J. Perreault et al., “Opportunities and challenges in very high frequency power conversion,” in Proc. IEEE Appl. Power Electron. Conf. Expo., Feb. 2009, pp. 1–14. [2] M. Araghchini et al., “A technology overview of the powerchip development program,” IEEE Trans. Power Electron., vol. 28, no. 9, pp. 4182–4201, Sep. 2013. [3] J. N. Burghartz, “On the design of RF spiral inductors on silicon,” IEEE Trans. Electron Devices, vol. 50, no. 3, pp. 718–729, Mar. 2003. [4] J. N. Burghartz, D. C. Edelstein, M. Soyuer, H. A. Ainspan, and K. A. Jenkins, “RF circuit design aspects of spiral inductors on silicon,” IEEE J. Solid-State Circuits, vol. 33, no. 12, pp. 2028–2034, Dec. 1998. [5] S. S. Mohan, M. del Mar Hershenson, S. P. Boyd, and T. H. Lee, “Simple accurate expressions for planar spiral inductances,” IEEE J. Solid-State Circuits, vol. 34, no. 10, pp. 1419–1425, Oct. 1999. [6] J. Craninckx and S. J. Steyaert, “A 1.8-GHz low-phase-noise CMOS VCO using optimized hollow spiral inductors,” IEEE J. Solid-State Circuits, vol. 32, no. 5, pp. 736–744, May 1997. [7] J. M. Lopez-Villegas, J. Samitier, C. Cane, P. Losantos, and J. Bausells, “Improvement of the quality factor of RF integrated inductors by layout optimization,” IEEE Trans. Microw. Theory Techn., vol. 48, no. 1, pp. 76–83, Jan. 2000. [8] P. N. Murgatroyd, “Optimal design for multilayer air-cored toroidal inductors with circular windows,” Proc. Inst. Electr. Eng.—Electr. Power Appl., vol. 135, no. 5, pp. 202–209, Sep. 1988. [9] J. M. Lopez-Villegas, N. Vidal, and J. A. del Alamo, “Toroidal versus spiral inductors in multilayered technologies,” in Proc. IEEE Radio Freq. Integr. Circuit Symp. (RFIC), May 2016, pp. 55–58. [10] E. B. Rosa, “The self-inductance of a toroidal coil of rectangular section,” Bull. Bureau Standards, vol. 4, no. 1, pp. 141–148, 1907. [11] J. Pejtersen and, A. Knott, “Design and measurement of planar toroidal transformers for very high frequency power applications,” in Proc. IEEE 7th Int. Power Electron. Motion Control Conf., 2012, pp. 688–692. [12] R. C. Sullivan, W. Li, S. Prabhakaran, and S. Lu, “Design and fabrication of low-loss toroidal air-core inductors,” in Proc. IEEE Power Electron. Motion Control Conf. (ECCE), Jun. 2007, pp. 1754–1759. [13] J. Sieiro, J. M. López-Villegas, J. Cabanillas, J. A. Osorio, and J. Samitier, “A physical frequency-dependent compact model for RF integrated inductors,” IEEE Trans. Microw. Theory Techn., vol. 50, no. 1, pp. 384–392, Jan. 2002.

J. M. Lopez-Villegas (M’93–SM’03) received the Ph.D. degree in physics from the University of Barcelona, Barcelona, Spain, in 1990. He is currently the Director with the Group of Excellence for Radio Frequency Components and Systems, University of Barcelona, where he is also a Full Professor with the Electronics Engineering Department. His current research interests include the design, optimization, and test of RF components, circuits and systems performed using silicon and multilayered technologies, such as multichip modules and low-temperature co-ﬁred ceramics, with a particular interest in the modeling and optimization of integrated inductors and transformers for general RF applications and the development of new homodyne transceiver architectures based on injection-locked oscillators, with a focus on the use of 3-D simulators for electromagnetic analysis of RF components, circuits and systems, the analysis of electromagnetic compatibility and electromagnetic interference problems, and the interaction of electromagnetic energy with biological tissues.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:38 UTC from IEEE Xplore.  Restrictions apply.

---

<!-- Page 9 -->

LOPEZ-VILLEGAS et al.: OPTIMIZED TOROIDAL INDUCTORS VERSUS PLANAR SPIRAL INDUCTORS 431

N. Vidal received the Ph.D. degree in physics from the University of Barcelona, Barcelona, Spain, in 1995. She is currently an Associate Professor with the University of Barcelona, where she is also a member of the Group of Excellence for Radio Frequency Components and Systems. Her current research interests include antenna design for biomedical applications and electromagnetic propagation-related issues.

Jesús A. del Alamo (S’79–M’85–SM’92–F’06) received the Telecommunications Engineering Degree from the Polytechnic University of Madrid, Madrid, Spain, in 1980, and the M.S. and Ph.D. degrees in electrical engineering from Stanford University, Stanford, CA, USA, in 1983 and 1985, respectively. From 1985 to 1988, he was with the NTT LSI Laboratories, Atsugi, Japan. Since 1988, he has been with the Department of Electrical Engineering and Computer Science, Massachusetts Institute of Technology, Cambridge, MA, USA, where he is currently a Donner Professor and the Director of the Microsystems Technology Laboratories. His current research interests include microelectronics technologies for communications and logic processing. Prof. del Alamo was an NSF Presidential Young Investigator. He is a member of the Royal Spanish Academy of Engineering and the American Physical Society. He was a recipient of the Intel Outstanding Researcher Award in Emerging Research Devices, the Semiconductor Research Corporation Technical Excellence Award, and the IEEE EDS Education Award. He is a former Editor of the IEEE ELECTRON DEVICE LETTERS.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:38 UTC from IEEE Xplore.  Restrictions apply.
