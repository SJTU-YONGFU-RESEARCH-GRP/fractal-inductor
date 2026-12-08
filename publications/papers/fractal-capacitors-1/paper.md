<!-- Page 1 -->

IEEE JOURNAL OF SOLID-STATE CIRCUITS, VOL. 33, NO. 12, DECEMBER 1998 2035

# Fractal Capacitors

Hirad Samavati, Student Member, IEEE, Ali Hajimiri, Arvin R. Shahani, Gitty N. Nasserbakht, and Thomas H. Lee, Member, IEEE

Abstract—A linear capacitor structure using fractal geometries is described. This capacitor exploits both lateral and vertical electric ﬁelds to increase the capacitance per unit area. Compared to standard parallel-plate capacitors, the parasitic bottomplate capacitance is reduced. Unlike conventional metal-to-metal capacitors, the capacitance density increases with technology scaling. A classic fractal structure is implemented with 0.6-m metal spacing, and a factor of 2.3 increase in the capacitance per unit area is observed. It is shown that capacitance boost factors in excess of ten may be possible as technology continues to scale. A computer-aided-design tool to automatically generate and analyze custom fractal layouts has been developed.

I. INTRODUCTION C APACITORS are one of the crucial elements in integrated circuits and are used extensively in many IC applications such as data converters, sample and holds, switchedcapacitor circuits, radio-frequency (RF) oscillators, and mixers. Capacitors can occupy considerable area; therefore, an area-efﬁcient capacitor is highly desirable. The problem is more pronounced in modern process technologies where the vertical spacing of the metal layers does not scale much, if at all. Four types of capacitors have been commonly used in IC design: gate capacitors, junction capacitors, conventional metal-to-metal/poly capacitors, and thin-insulator capacitors. Gate capacitors have high density (high capacitance per unit area) but are nonlinear and require a dc bias voltage to operate. Due to the thin gate oxide, gate capacitors have a low breakdown voltage. They also have a medium quality factor

. Junction capacitors suffer from some of the above problems as well. They are highly nonlinear, and they also need a dc bias voltage. In addition, their sensitivity to process variations, poor quality factor, and large temperature coef- ﬁcient limit their use in many applications. Metal-to-metal and metal-to-poly capacitors, on the other hand, are linear and have high

. They also exhibit very small temperature variations. Unfortunately, the density of a traditional metalto-metal capacitor is very low due to the relatively thick interlevel oxide layers. The problem becomes more severe with scaled technologies since the vertical spacing of the metal layers stays relatively constant. As a result, standard parallelplate capacitors consume a larger percentage of the die area

Manuscript received April 10, 1998; revised July 15, 1998. H. Samavati, A. R. Shahani, and T. H. Lee are with Stanford University, Stanford, CA 94305-4070 USA. A. Hajimiri was with Stanford University, Stanford, CA 94305-4070 USA. He is now with the California Institute of Technology, Pasadena, CA 91125 USA. G. N. Nasserbakht was with Texas Instruments, Dallas, TX 75265 USA. She is now with Proxim, Mountain View, CA 94043 USA. Publisher Item Identiﬁer S 0018-9200(98)08864-7.

as technology scales. There has been a recent growth in the use of thin-insulator capacitors in IC applications. Double-poly capacitors and metal-insulator-metal (MIM) capacitors use a thin oxide to achieve high density [1]. The capacitance density is much higher than the density of a standard metal-to-metal capacitor, but it is lower than the density of a gate capacitor built in the same technology. The need for additional masks and process steps makes these capacitors more expensive compared to other types of capacitors. Double-poly capacitors and MIM capacitors are highly linear and have high quality factors, but due to the cost overhead, they are generally not available in standard digital processes. This paper introduces a high-density capacitor structure using fractal geometries that can be built in standard digital processes. The linearity of this structure is similar to the conventional parallel-plate metal-to-metal capacitor. The bottomplate parasitic capacitance of the proposed structure is small, which makes it appealing for many circuit applications such as switched-capacitor systems. Unlike conventional metal-tometal capacitors, the density of a fractal capacitor increases with scaling. Section II compares lateral and vertical ﬂux capacitors and investigates the effect of scaling. Section III reviews the concept of fractals. The application of fractal geometries to capacitor structures is presented in Section IV, and some of the advantages of this new approach are discussed. A computer-aided-design (CAD) tool developed to automate the process of generating customized fractal layouts is discussed in Section V. The measurement results of a prototype fractal capacitor are the subject of Section VI.

II. LATERAL FLUX CAPACITORS

Fig. 1(a) shows a lateral ﬂux capacitor. In this capacitor, the two terminals of the device are built using a single layer of metal, unlike a vertical ﬂux capacitor, where two different metal layers must be used. As process technologies continue to scale, lateral fringing becomes more important. The lateral spacing of the metal layers

shrinks with scaling, yet the thickness of the metal layers

and the vertical spacing of the metal layers

stay relatively constant. This means that structures utilizing lateral ﬂux enjoy a signiﬁcant improvement with process scaling, unlike conventional structures that depend on vertical ﬂux. Fig. 1(b) shows a scaled lateral ﬂux capacitor. It is obvious that the capacitor in Fig. 1(b) is larger than the one in Fig. 1(a). Lateral ﬂux can be used to increase the total capacitance obtained in a given area. Fig. 2(a) is a standard parallelplate capacitor. In Fig. 2(b), the plates are broken into crossconnected sections [2]. As can be seen, a higher capacitance

0018–9200/98$10.00 1998 IEEE

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:11:02 UTC from IEEE Xplore.  Restrictions apply.

---

<!-- Page 2 -->

2036 IEEE JOURNAL OF SOLID-STATE CIRCUITS, VOL. 33, NO. 12, DECEMBER 1998

(a)

(b)

Fig. 1. Effect of scaling on lateral ﬂux capacitors (a) before scaling and (b) after scaling.

(a)

(b)

Fig. 2. Vertical ﬂux versus lateral ﬂux. (a) A standard parallel-plate structure and (b) cross-connected metal layers.

density can be achieved by using lateral ﬂux as well as vertical ﬂux. To emphasize that the metal layers are cross connected, the two terminals of the capacitors in Fig. 2(b) are identiﬁed with two different shades. The idea can be extended to multiple metal layers as well. Fig. 3 shows the ratio of metal thickness to minimum lateral spacing

versus channel length for various technologies [3]–[5]. The trend suggests that lateral ﬂux will have a crucial role in the design of capacitors in future technologies. The increase in capacitance due to fringing is proportional to the periphery of the structure. Therefore, structures with large periphery per unit area are desirable. Methods for increasing this periphery are the subject of the following sections.

III. FRACTALS

A fractal is a mathematical abstract [6]. Some fractals are visualizations of mathematical formulas while others are the result of the repeated application of an algorithm, or a rule, to a seed. Many natural phenomena can best be described with

Fig. 3. Ratio of metal thickness to horizontal metal spacing versus technology (channel length).

(a) (b) (c)

Fig. 4. Construction of a Koch curve. (a) An initiator, (b) a generator, and (c) the ﬁrst step of the process.

the help of fractals. Examples include the shape of mountain ranges, clouds, coastlines, etc. Some ideal fractals have a ﬁnite area but an inﬁnite perimeter. The concept can be better understood with the help of an example. Koch islands are family of fractals ﬁrst introduced as a crude model for the shape of a coastline. The construction of a Koch curve begins with an initiator, as shown in the example of Fig. 4(a). A square is a simple initiator with

sides. The construction continues by replacing each segment of the initiator with a curve called a generator, an example of which is shown in Fig. 4(b) that has

segments. The size of each segment of the generator is

of the initiator. By recursively replacing each segment of the resulting curve with the generator, a fractal border is formed. The ﬁrst step of this process is depicted in Fig. 4(c). The total area occupied remains constant throughout the succession of stages because of the particular shape of the generator. A more complicated Koch island can be seen in Fig. 5. The associated initiator of this fractal has four sides, and its generator has 32 segments. It can be noted that the curve is self-similar, i.e., each section of it looks like the entire fractal. As we zoom in in Fig. 5, more detail becomes visible, and this is the essence of a fractal. Fractal dimension

is a mathematical concept that is a measure of the complexity of a fractal. The dimension of a ﬂat curve is a number between one and two, which is given by

(1)

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:11:02 UTC from IEEE Xplore.  Restrictions apply.

![Ratio of metal thickness to horizontal metal spacing versus technol- ogy (channel length).](./figures/figure_03.png)

![Effect of scaling on lateral ﬂux capacitors (a) before scaling and (b) after scaling.](./figures/figure_01.png)

![Construction of a Koch curve. (a) An initiator, (b) a generator, and (c) the ﬁrst step of the process.](./figures/figure_04.png)

![Vertical ﬂux versus lateral ﬂux. (a) A standard parallel-plate structure and (b) cross-connected metal layers.](./figures/figure_02.png)

---

<!-- Page 3 -->

SAMAVATI et al.: FRACTAL CAPACITORS 2037

Fig. 5. A Koch island with M = 4; N = 32; and r = 1=8.

where

is the number of segments of the generator and

is the ratio of the generator segment size to the initiator segment size. The dimension of a fractal curve is a fraction. In particular, it exceeds one, which is the intuitive dimension of curves. A curve that has a high degree of complexity, or

, ﬁlls out a two-dimensional ﬂat surface more efﬁciently. The fractal in Fig. 4(c) has a dimension of 1.5, whereas for the border line of Fig. 5,

. For the general case where the initiator has

sides, the periphery of the initiator is proportional to the square root of the area

(2)

where

is a proportionality constant that depends on the geometry of the initiator. For example, for a square initiator,

. After

equals four, and for an equilateral triangle,

successive applications of the generation rule, the total periphery is

(3)

and the minimum feature size (the resolution) is

(4)

Eliminating

from (3) and (4) and combining the result with (1), we have

(5)

Equation (5) demonstrates the dependence of the periphery on parameters such as the area and the resolution of the fractal border. It can be seen from (5) that as

tends toward zero, the periphery goes to inﬁnity; therefore, it is possible to generate fractal structures with very large perimeters in any given area. However, the total periphery of a fractal curve is limited by the attainable resolution in practical realizations.

Fig. 6. Three-dimensional representation of a fractal capacitor using a single metal layer.

IV. FRACTAL CAPACITOR STRUCTURES

In Section II, we suggested that it is possible to increase the capacitance density of parallel-plate capacitors by exploiting lateral fringing ﬁelds in cross-connected metal layers. In Section III, we introduced fractals as geometrical structures with large perimeters. These suggest that fractals are good candidates for use in lateral ﬂux capacitors. Although lithography limitations prevent fabrication of a real fractal, one can use quasi-fractal geometries with feature sizes limited by lithography. The ﬁnal shape of a fractal can be tailored to almost any form. The ﬂexibility arises from the fact that there are a wide variety of geometries that can be used as the initiator and as the generator. It is also possible to use different generators during each step. This is an advantage for integrated circuits, where ﬂexibility in the shape of the layout is desired. Fig. 6 is a three-dimensional representation of a fractal capacitor. This capacitor uses only one metal layer with a fractal border. For a better visualization of the overall picture, the terminals of this square-shaped capacitor have been identiﬁed using two different colors. As was discussed before, multiple cross-connected metal layers may be used to improve capacitance density further. One advantage of using lateral ﬂux capacitors in general, and fractal capacitors in particular, is the reduction of the bottom-plate capacitance. This reduction is due to two reasons. First, the higher density of the fractal capacitor (compared to a standard parallel-plate structure) results in a smaller area. Second, some of the ﬁeld lines originating from one of the bottom plates terminate on the adjacent plate instead of the substrate, which further reduces the bottom-plate capacitance, as shown in Fig. 7. Because of this property, some portion of the parasitic bottom-plate capacitor is converted into the more useful plate-to-plate capacitance. The capacitance per unit area of a fractal structure depends on the dimension of the fractal. To improve the density of the layout, fractals with large dimensions should be used. The concept of fractal dimension is demonstrated in Fig. 8. The structure in Fig. 8(a) has a lower dimension compared to the one in Fig. 8(b), so the density (capacitance per unit area) of the latter is higher.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:11:02 UTC from IEEE Xplore.  Restrictions apply.

![Three-dimensional representation of a fractal capacitor using a single metal layer.](./figures/figure_06.png)

![A Koch island with M = 4; N = 32; and r = 1=8.](./figures/figure_05.png)

---

<!-- Page 4 -->

2038 IEEE JOURNAL OF SOLID-STATE CIRCUITS, VOL. 33, NO. 12, DECEMBER 1998

Fig. 7. Reduction of the bottom-plate parasitic capacitance.

(a)

(b)

Fig. 8. Fractal dimension of (a) is smaller than that of (b).

To demonstrate the dependence of capacitance density on dimension and lateral spacing of the metal layers, a ﬁrst-order electromagnetic simulation was performed on two families of fractal structures. In Fig. 9, the boost factor is plotted versus horizontal spacing of the metal layers. The boost factor is deﬁned as the ratio of the total capacitance of the fractal structure to the capacitance of a standard parallel-plate structure with the same area. The solid line corresponds to a family of fractals with a moderate fractal dimension of 1.63, while the dashed line represents another family of fractals with

, which is a relatively large value for the dimension. In this ﬁrst-order simulation, it is assumed that the vertical spacing and the thickness of the metal layers are kept constant at a 0.8-

m level. As can be seen in Fig. 9, the amount of boost is a strong function of the fractal dimension as well as scaling. The degradation of the quality factor,

is modest because the fractal structure automatically limits the length of the thin metal sections to a few micrometers, keeping the series resistance reasonably small. For applications that require low series

Fig. 9. Boost factor versus lateral spacing.

resistance, lower dimension fractals may be used. Fractals add one more degree of freedom to the design of capacitors, allowing the capacitance density to be traded for a lower series resistance. In current IC technologies, there is usually tighter control over the lateral spacing of metal layers compared to the vertical thickness of the oxide layers, from wafer to wafer and across the same wafer. Lateral ﬂux capacitors shift the burden of matching away from oxide thickness to lithography. In other words, by using lateral ﬂux, matching characteristics can improve. Furthermore, the pseudorandom nature of the structure can also compensate, to some extent, for the effects of nonuniformity of the etching process. To achieve accurate ratio matching, multiple copies of a unit cell should be used. Another simple way of increasing capacitance density is to use an interdigitated capacitor depicted in Fig. 10 [2], [7]. One disadvantage of such a structure compared to fractals is its inherent parasitic inductance. Most of the fractal geometries randomize the direction of the current ﬂow and thus reduce the effective series inductance, whereas for interdigitated capacitors, the current ﬂow is in the same direction for all the parallel stubs. In addition, fractals usually have lots of rough edges that accumulate electrostatic energy more efﬁciently compared to interdigitated capacitors. To demonstrate this, an interdigitated capacitor as well as a fractal structure were simulated. The fractal under consideration had a moderate dimension of 1.63. The interdigitated capacitor and the fractal structure had the exact same area and perimeter, yet the capacitance of the interdigitated capacitor was 15% smaller. Furthermore, interdigitated structures are more vulnerable to nonuniformity of the etching process. However, the relative simplicity of the interdigitated capacitor does make it useful in some applications. The woven structure shown in Fig. 11 may also be used to achieve high capacitance density. The vertical lines are in metal-2 and horizontal lines are in metal-1. The two terminals of the capacitor are identiﬁed using different shades. Compared to an interdigitated capacitor, a woven structure has much less inherent series inductance. The current ﬂowing in different directions results in a higher self-resonant frequency. In addition, the series resistance contributed by vias is smaller than

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:11:02 UTC from IEEE Xplore.  Restrictions apply.

![Reduction of the bottom-plate parasitic capacitance.](./figures/figure_07.png)

![Boost factor versus lateral spacing.](./figures/figure_09.png)

![Fractal dimension of (a) is smaller than that of (b).](./figures/figure_08.png)

---

<!-- Page 5 -->

SAMAVATI et al.: FRACTAL CAPACITORS 2039

Fig. 10. An interdigitated capacitor.

Fig. 11. A woven structure.

that of an interdigitated capacitor because cross connecting the metal layers can be done with greater ease. However, the capacitance density of a woven structure is smaller compared to an interdigitated capacitor with the same metal pitch because the capacitance contributed by the vertical ﬁelds is smaller.

V. CAD TOOL

One problem in the use of fractal structures is their generation and predictability. A CAD tool has been developed that automatically generates customized fractal layouts. Layout generator for fractal capacitors (LGFC) is an interactive program that accepts a technology ﬁle as well as a fractal library as inputs. The fractal library contains information about different families of fractals. The library ﬁle has a simple format, and the user can easily modify the existing fractals or add new ones. The technology ﬁle contains information on the characteristics of the process being used, more speciﬁcally, the design rules. The user has to provide some information such as the desired area and the ﬁnal shape of the layout. The program creates the layout, produces a report, and also generates a three-dimensional description of the fractal structure in various ﬁeld-solver formats (e.g., Maxwell [8]). The electromagnetic simulator uses this information to simulate ﬁelds and calculate the value of the capacitor as well as the parasitic resistance and inductance. The operation of the CAD tool is summarized in Fig. 12.

Fig. 12. Overview of LGFC, the layout generator for fractal capacitors.

Fig. 13. Die micrograph of a prototype fractal capacitor.

VI. MEASUREMENTS

To demonstrate the feasibility of fractal capacitors, a prototype structure has been implemented in a ﬁve-metal-layer process. The die micrograph of the capacitor is shown in Fig. 13. The lateral metal spacing is 0.6

m, while the vertical spacing and metal layer thickness are both 0.8

m. The total area of the capacitor is 24 000

. This Koch-island fractal structure is not necessarily the most efﬁcient choice, especially because of the wasted areas on the sides, but was chosen on the basis of aesthetic considerations. Four cross-coupled metal layers are used as the body of the structure, and the ﬁfth metal layer is solely used to make connections to the capacitor terminals. The need for an additional metal layer to make contacts to the capacitor terminals is only a property of this particular fractal and is not an inherent characteristic of fractal structures in general. Fig. 6 is an example of a squareshaped structure that does not have this limitation. In each metal layer, there is an inner and outer conductor and a fractal border. The results of high-frequency two-port network measurements are shown in Fig. 14. The measurement is performed using Cascade probes. The two ports are the two terminals of the capacitor relative to ground, so the admittance of the capacitor under test would appear as

m

. The plot depicts the

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:11:02 UTC from IEEE Xplore.  Restrictions apply.

![Overview of LGFC, the layout generator for fractal capacitors.](./figures/figure_12.png)

![An interdigitated capacitor.](./figures/figure_10.png)

![A woven structure.](./figures/figure_11.png)

![Die micrograph of a prototype fractal capacitor.](./figures/figure_13.png)

---

<!-- Page 6 -->

2040 IEEE JOURNAL OF SOLID-STATE CIRCUITS, VOL. 33, NO. 12, DECEMBER 1998

Fig. 14. Two-port network measurements.

Fig. 15. Best ﬁt parameters.

magnitude of

as a function of frequency. The structure exhibits a self-resonant frequency of 3.7 GHz. The solid curve in the plot is the magnitude of

of the best ﬁt RLC model, which is shown in Fig. 15. Field-solver simulations predict a capacitance of 5.4 pF compared to the mean measured value of 5.5 pF. The series inductance of the lines connecting the pads to the capacitor terminals is simulated to be 0.3 nH, which accounts for 90% of the measured series inductance. This means that the self-resonance frequency of the fractal capacitor without the connecting stubs is much higher than the measured value. The series resistance is 1.3

, resulting in a

of about 23 at 1 GHz. About 80% of the series resistance can be attributed to vias and connecting stubs, so with careful placement of the vias, the

can be signiﬁcantly increased. The parasitic bottom-plate capacitance is measured to be 0.3 pF. This value is calculated by subtracting

. Although this particular fractal has a moderate dimension, the overall capacitance density is 2.3 times larger than a standard parallel-plate capacitor. To investigate the matching properties, the capacitance value is measured for various sites across an 8-in wafer, as shown in Fig. 16. The solid rectangles represent the approximate location of the measured sites. Note that the test sites are far apart from each other, and the minimum spacing between two adjacent test sites is 22 mm. Fig. 17 depicts the distribution of the measured capacitance values. The distribution has a mean value of 5.5 pF and a standard deviation of 83 fF. It is noteworthy that the ﬁve points with the value of 5.4 pF in the histogram correspond to the central sites, which show a much smaller standard deviation of 9.4 fF. These ﬁve sites are

from

Fig. 16. Measurement sites across the wafer.

Fig. 17. Capacitance distribution across the wafer.

spread over an area of 60

, as shown in Fig. 16, yet the standard deviation is less than 0.2%. The capacitance increases with distance from the center of the wafer, and the small mismatch is mostly due to systematic variation in oxide thickness across the wafer.

60 mm

VII. CONCLUSION

In this paper, a linear capacitor structure has been introduced that uses lateral ﬂux as well as vertical ﬂux to achieve high capacitance per unit area. The structure exploits crossconnected metal layers with a fractal border. Aside from the higher density, one advantage of the proposed structure is the reduction of bottom-plate capacitance due to the smaller area. In addition, since some of the ﬁeld lines terminate on the adjacent plate instead of the substrate, the bottomplate capacitance is further reduced. The capacitance density of fractal structures increases with scaling of the process technologies, which makes them more attractive compared to standard parallel-plate capacitors. A CAD tool has been developed to generate customized fractal layouts, in which the ﬁnal shape of a fractal can be tailored to the user’s requirements. A prototype fractal capacitor is implemented with 0.6-

m metal spacing. The overall capacitance density of this structure is measured to be 2.3 times better than a parallelplate capacitor, with much larger boost factors possible as technology scales.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:11:02 UTC from IEEE Xplore.  Restrictions apply.

![Two-port network measurements.](./figures/figure_14.png)

![Measurement sites across the wafer.](./figures/figure_16.png)

![Best ﬁt parameters.](./figures/figure_15.png)

![Capacitance distribution across the wafer.](./figures/figure_17.png)

---

<!-- Page 7 -->

SAMAVATI et al.: FRACTAL CAPACITORS 2041

ACKNOWLEDGMENT

The authors would like to acknowledge D. K. Shaeffer and H. Rategh for helpful discussions.

REFERENCES

[1] J. N. Burghartz, M. Soyeur, K. A. Jenkins, M. Kies, M. Dolan, K. J. Stein, J. Malinowski, and D. L. Harame, “Integrated RF components in a SiGe bipolar technology,” IEEE J. Solid-State Circuits, vol. 32, pp. 1440–1445, Sept. 1997. [2] O. E. Akcasu, “High capacitance structures in a semiconductor device,” U.S. Patent 5 208 725, May 1993. [3] M. Bohr, “Interconnect scaling—The real limiter to high performance ULSI,” in Int. Electron Devices Meeting Tech. Dig., 1995, pp. 241–244. [4] M. Bohr, S. S. Ahmed, S. U. Ahmed, M. Bost, T. Ghani, J. Greason, R. Hainsey, C. Jan, P. Packan, S. Sivakumar, S. Thompson, J. Tsai, and S. Yang, “A high performance 0.25 m logic technology optimized for 1.8 V operation,” in Int. Electron Devices Meeting Tech. Dig., 1996, pp. 847–850. [5] S. Venkatesan, A. V. Gelatos, V. Misra, B. Smith, R. Islam, J. Cope, B. Wilson, D. Tuttle, R. Cardwell, S. Anderson, M. Angyal, R. Bajaj, C. Capasso, P. Crabtree, S. Das, J. Farkas, S. Filipiak, B. Fiordalice, M. Freeman, P. V. Gilbert, M. Herrick, A. Jain, H. Kawasaki, C. King, J. Klein, T. Lii, K. Reid, T. Saaranen, C. Simpson, T. Sparks, P. Tsui, R. Venkatraman, D. Watts, E. J. Witzman, R. Woodruff, I. Yang, N> Bhat, G. Hamilton, and Y. Yu, “A high performance 1.8 V, 0.20 m CMOS technology with copper metallization,” Int. Electron Devices Meeting Tech. Dig., 1997, pp. 769–772. [6] B. B. Mandelbrot, The Fractal Geometry of Nature. New York: Freeman, 1983. [7] E. Pettenpaul, H. Kapusta, A. Weisgerber, H. Mampe, J. Luginsland, and I. Wolff, “Models of lumped elements on GaAs up to 18 GHz,” IEEE Trans. Microwave Theory Tech., vol. 36, pp. 294–304, Feb. 1988. [8] Ansoft Corp., Maxwell 3D Parameter Extractor, 1997.

Hirad Samavati received the B.S. degree in electrical engineering from Sharif University of Technology, Tehran, Iran, in 1994 and the M.S. degree in electrical engineering from Stanford University, Stanford, CA, in 1996. He currently is pursuing the Ph.D. degree at Stanford University. During the summer of 1996, he was with Maxim Integrated Products, where he designed building blocks for a low-power infrared transceiver IC. His research interests include RF circuits and analog and mixed-signal VLSI, particularly integrated transceivers for high-data-rate wireless communications. Mr. Samavati received a departmental fellowship from Stanford University in 1995 and a fellowship from IBM Corp. in 1998.

Ali Hajimiri was born in Mashad, Iran, in 1972. He received the B.S. degree in electronics engineering from Sharif University of Technology, Tehran, Iran, in 1994 and the M.S. and Ph.D. degrees in electrical engineering from Stanford University, Stanford, CA, in 1996 and 1998, respectively. From 1993 to 1994, he was a Design Engineer with Philips, working on a BiCMOS chipset for GSM cellular units. During the summer of 1995, he was with Sun Microsystems, where he worked on the UltraSPARC microprocessor’s cache RAM design methodology. During the summer of 1997, he was with Lucent Technologies (Bell Labs), where he investigated low-phase-noise integrated oscillators. Since 1998, he has been with the Department of Electrical Engineering, California Institute of Technology, Pasadena, where he is an Assistant Professor. Dr. Hajimiri received the Bronze Medal from the 21st International Physics Olympiad, Groningen, The Netherlands.

Arvin R. Shahani received the B.S. and M.S. degrees from Stanford University, Stanford, CA, in 1993 and 1995, respectively, where he currently is pursuing the Ph.D. degree. His research focuses on CMOS receiver blocks. During the summers of 1992 and 1993, he was with Quantum Corp., developing ﬁrmware in the High Capacity Storage Group. During the summer of 1995, he was with the IBM T. J. Watson Research Center designing high-frequency oscillators in IBM’s SiGe process. Mr. Shahani received a graduate fellowship from IBM in 1995.

Gitty N. Nasserbakht received the B.S. degree in electrical engineering, computer sciences, and nuclear engineering from the University of California, Berkeley, and the M.S. and Ph.D. degrees in electrical engineering from Stanford University, Stanford, CA. Her doctoral research was on the design of highperformance optical-receiver front ends. As part of her research, she developed the ﬁrst monolithic GaAs-on-Si bipolar optoelectronic IC. She has previously worked on the design of full-custom microprocessors with Advanced Micro Devices, Sunnyvale, CA. She joined the DSP R&D Center at Texas Instruments, Dallas, TX, in 1993, where her work focused on BiCMOS and CMOS RFIC’s for wireless transceivers. She has been with Proxim, Mountain View, CA, since March 1998 as the Director of RF Communications. She is a member of the Technical Program Committee of the Symposium on VLSI Circuits. Her areas of interest include highspeed analog, digital, and RF IC’s, wireless communication systems, and optoelectronics. Dr. Nasserbakht is a member of Phi Beta Kappa, Tau Beta Pi, and Sigma Xi. She received the 1997 ISSCC Evening Session Award.

Thomas H. Lee (S’87–M’87) received the S.B., S.M., and Sc.D. degrees from the Massachusetts Institute of Technology, Cambridge, in 1983, 1985, and 1990, respectively. He was with Analog Devices Semiconductor, Wilmington, MA, until 1992, where he designed high-speed clock-recovery PLL’s that exhibit zero jitter peaking. He then was with Rambus, Inc., Mountain View, CA, where he designed the phaseand delay-locked loops for 500MB/s DRAM’s. In 1994, he joined the Faculty of Stanford University, Stanford, CA, as an Assistant Professor, where he is primarily engaged in research into microwave applications for silicon IC technology, with a focus on CMOS IC’s for wireless communications. He is the author of The Design of CMOS Radio-Frequency Integrated Circuits (Cambridge: Cambridge Univ. Press, 1998). Dr. Lee has twice received the Best Paper Award from the ISSCC. He received a Packard Fellowship in 1997.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:11:02 UTC from IEEE Xplore.  Restrictions apply.
