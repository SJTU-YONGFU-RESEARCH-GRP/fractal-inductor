<!-- Page 1 -->

IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 54, NO. 4, APRIL 2006 1325

# A Novel Toroidal Inductor Structure With Through-Hole Vias in Ground Plane

Michael D. Phillips and Raghu Kumar Settaluri, Senior Member, IEEE

Abstract—This paper presents a new toroidal inductor topology that can be realized in microstrip or stripline conﬁguration. The toroidal structure comprises two sets of mutually isolated multiplecoupled lines that are connected by vias through a ground plane. This geometry facilitates a simple equivalent-circuit model for accurate analysis or synthesis of the component. A comparison between the new toroidal structure and the conventional spiral inductor topology shows good improvement in quality factor and a footprint reduction over 300%. The toroidal designs are validated by full-wave electromagnetic simulation, as well as by measurement for a two-turn toroidal inductor in microstrip conﬁguration.

Index Terms—Multiple coupled lines, planar transmission lines, RF/microwave inductors.

I. INTRODUCTION O NE OF the growing trends in wireless electronics is the push to integrate several functionalities into one module. For instance, the integration of a cell phone, personal digital assistant (PDA) and a global positioning system (GPS) into a single handheld device. Increased electrical performance and reduction of the component footprint with easy to implement device modeling are desirable for effective miniaturization of RF modules. An RF/microwave inductor, which is one of the critical components in any wireless system, still presents many challenges to designers in terms of larger sizes and complex analytical models. Size reduction of RF inductors will allow higher levels of integration at the chip level, allowing closer placement of components and a higher yield of devices per unit area. The spiral inductor is widely used throughout industry and several variations from square to circular conﬁgurations have been reported in the literature [1]–[8]. These conﬁgurations offer moderate to good quality (

) factors. However, effective on-chip implementation is still considered a challenge to the designers due to the size considerations. Modeling of square-type spirals is generally carried out by device segmentation and coupled-line analysis [9], while circular type spirals use full-wave electromagnetic (EM) simulations and fabrication for effective characterization [1], [2], [4], [5], [7]. Among

Manuscript received May 13, 2005; revised October 11, 2005. This work was supported by the National Science Foundation under NSF Grant ECS-0401357. M. D. Phillips was with the School of Electrical Engineering and Computer Science, Oregon State University, Corvallis, OR 97331-3211 USA. He is now with the Test Engineering Division, Tektronix, Beaverton, OR 97077 USA (e-mail: michael.d.phillips@exgate.tek.com). R. K. Settaluri is with the School of Electrical Engineering and Computer Science, Oregon State University, Corvallis, OR 97331-3211 USA (e-mail: raghu@eecs.oregonstate.edu). Digital Object Identiﬁer 10.1109/TMTT.2006.871352

other inductor conﬁgurations reported are solenoidal [10], [11] and toroidal inductor [12]–[15] structures, which also rely on either approximate closed-form equations or fabrication/EM modeling. The interstage coupling between various segments, which is a common feature in many of these conﬁgurations, makes it particularly challenging for obtaining accurate analytical models. Newer inductor designs that can offer simpliﬁed design methodology with enhanced performance and compact footprint will be of great interest to the industry as well as to the research community. This paper presents a new toroidal inductor conﬁguration with all the features described above. The proposed conﬁguration can be realized either in stripline or microstrip-line conﬁguration. An embedded ground plane between the dielectric layers enables a simpliﬁed analytical model for accurate design of the inductor. A comparison between the conventional circular spiral inductor and the proposed toroidal conﬁguration will be presented to demonstrate the improvement in electrical performance, as well as in footprint.

II. THEORY

Fig. 1(a) and (b) shows the proposed toriodal inductor geometry in stripline and microstrip-line conﬁgurations. In both cases, top and bottom dielectric layers are isolated by an intermediate ground plane that splits the core in half. The two metallization layers (shown as metal layer 1 and metal layer 2 in Fig. 1) are connected by through-hole vias in the ground plane. Metal layer 1 consists of parallel multiple coupled lines, as shown in Fig. 1(c), which are connected to slanted multiple coupled lines in Fig. 1(d) through the vias. The composite overhead view is given in Fig. 1(e) to show the alignment of metallization layers. An

turn toroidal inductor will have

parallel-coupled lines interconnected to

slant-coupled lines through

vias, as shown in Fig. 1(f). Analysis of the structure can be carried out by considering the overall structure as a cascade of three separate networks, as shown in Fig. 1(f). The presence of an intermediate ground plane enables the coupled line structures above and below the ground plane to be sufﬁciently isolated so that they can be modeled as multiple coupled parallel and slanted lines, respectively, using the available analytical techniques [16]–[20]. The interaction between various lines in a multiple coupled-line structure can be modeled in terms of the normal-mode parameters [17], [18] or via the inductance and capacitance matrices of the coupled-line system. For the special case of coupled lines in a homogeneous medium, such as in a stripline environment, the capacitance matrix and phase velocity completely describe the

0018-9480/$20.00 © 2006 IEEE Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:48 UTC from IEEE Xplore.  Restrictions apply.

---

<!-- Page 2 -->

1326 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 54, NO. 4, APRIL 2006

Fig. 1. Proposed toroidal inductor conﬁguration with intermediate ground plane. (a) Stripline geometry. (b) Microstrip geometry. (c) Top metal layer. (d) Bottom metal layer. (e) Top view of the composite structure. (f) Network model for the toroidal structure.

corresponding

port admittance matrix of the

-port network. The

-coupled line structure can be expressed in terms of the capacitance matrix, as shown in (1), where

is the propagation constant and

is the line length. The slanted coupled lines can also be modeled as parallel coupled lines with a length compensation to take into account the slanting angle

(1)

Similar expressions in terms of the capacitance and inductance matrices can be derived for inhomogeneous media for application to microstrip-like transmission lines. Having determined the admittance matrices for the multiple coupled lines in top and bottom layers, the next step is to obtain a suitable model for the via through a ground plane, which is shown in Fig. 2(a). The via model enables to determine the overall reduced two-port network impedance matrix of the toroidal inductor using the network model given in Fig. 1(f). A lossless model for the through ground via structure was previously reported by Bahl [9], which can be modiﬁed to include the substrate and conductor losses.

Fig. 2. Via through the ground plane. (a) 3-D view. (b) Equivalent circuit.

The resulting pi model for the via through the ground plane is shown in Fig. 2(b), which is suitable for both stripline and microstrip conﬁgurations. The equivalent-circuit parameters of the via model can be extracted from the two-port network parameters of the via structure, which, in turn, can be determined from the full-wave EM simulations. For a given strip width, substrate thickness, and dielectric constant, the extracted model can be used for the realization of a wide range of toroidal inductor con- ﬁgurations. The complete network model of the toroid structure shown in Fig. 1(f) can then be analyzed with metal layer 1 and metal layer 2 interconnected by the through ground via equivalent circuit. The reduced two-port impedance matrix of the toroidal structure can be obtained by using the network analysis procedure similar to that described in [16]. The inductance and

factor of the structure can be determined from the short-circuited impedance

using the expressions given in (2)–(4) as follows:

(2)

(3)

(4)

Since the proposed approach considers multicoupled transmission theory, there is no preset limitation on the modeling methodology in terms of the length of the structure or the number of turns. However, the choice of the physical parameters such as the length of the structure, number of turns, width of the conductor, and the separation between conductors depends on the desired value of inductance and the desired self-resonant frequency.

III. RESULTS

Initially, two- and three-turn toroidal structures shown in Fig. 1(a) and (b) were designed in stripline and microstrip conﬁgurations. The stripline conﬁguration, shown in Fig. 1(a), was realized using four dielectric layers, each with a dielectric constant of 2.2 and thickness of 31 mil. The microstrip conﬁguration shown in Fig. 1(b) was realized using two dielectric layers with the same properties as that of the stripline conﬁguration. The thickness of the core of the toroid in both cases was considered to be 62 mil. For both cases, the strip

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:48 UTC from IEEE Xplore.  Restrictions apply.

![Via through the ground plane. (a) 3-D view. (b) Equivalent circuit.](./figures/figure_02.png)

![Proposed toroidal inductor conﬁguration with intermediate ground plane. (a) Stripline geometry. (b) Microstrip geometry. (c) Top metal layer. (d) Bottom metal layer. (e) Top view of the composite structure. (f) Network model for the toroidal structure.](./figures/figure_01.png)

---

<!-- Page 3 -->

PHILLIPS AND SETTALURI: NOVEL TOROIDAL INDUCTOR STRUCTURE WITH THROUGH-HOLE VIAS IN GROUND PLANE 1327

TABLE I MODEL PARAMETERS FOR STRIPLINE AND MICROSTRIP VIAS

Fig. 3. Frequency response for the stripline toroidal designs. (a) Inductance. (b) Quality factor.

width and spacing between lines were chosen to be 0.1 mm with line lengths of 1 mm and a metal thickness of 17

m. For the two-turn case, the top metal layer has three coupled lines and the bottom metal has two slant coupled lines with four interconnecting vias. In the case of the three-turn toroid, the top metal layer has four coupled lines and the bottom metal layer has three slant coupled lines with six interconnecting vias. The vias were designed with a ground plane through-hole diameter equal to the linewidth and a via diameter equal to half the size of linewidth. The via model was extracted from the scattering parameters obtained from the full-wave EM scattering parameters of the via structure shown in Fig. 2(a). The equivalent circuit parameters

Fig. 4. Frequency response for the microstrip toroidal designs. (a) Inductance. (b) Q factor.

of the via for the stripline, as well as the microstrip-line geometries, were obtained through optimization. The ﬁnal optimized values for the via model for stripline and microstrip geometries are shown in Table I. The extracted via models were then integrated into the network model shown in Fig. 1(f) to determine the overall network parameters of the toroidal structure. The inductance and

factor of the structure were computed using the (2)–(4). Each via was modeled as an independent structure ignoring the interactions with other via structures. Fig. 3 shows the variation of inductance and

factor for the stripline toroidal structure for two- and three-turn cases. The graphs include the theoretical response obtained using the network model approach described above, as well as the response obtained from the 3-D full-wave EM simulation software HFSS from Ansoft, Pittsburgh, PA. The theoretical response shows a good match for the low-frequency inductance with a matching trend in the

in comparison with the full EM simulation. Fig. 4 shows the frequency response for the inductance and

factor for the two- and three-turn toroids in the microstrip conﬁguration. It may be seen that the theoretical response matches reasonably well with that of the full-wave EM simulation. The

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:48 UTC from IEEE Xplore.  Restrictions apply.

![Frequency response for the microstrip toroidal designs. (a) Inductance. (b) Q factor.](./figures/figure_04.png)

![Frequency response for the stripline toroidal designs. (a) Inductance. (b) Quality factor.](./figures/figure_03.png)

---

<!-- Page 4 -->

1328 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 54, NO. 4, APRIL 2006

TABLE II PERFORMANCE COMPARISON FOR VARIOUS INDUCTOR DESIGNS

Fig. 5. Response comparison between a two-turn toroid and a two-turn spiral inductor with same line width and spacing. (a) Inductance. (b) Q factor.

high-frequency discrepancy in both cases may be attributed to the fact that, in the current theory, the proposed three-dimensional (3-D) structure has been modeled as a two-dimensional

Fig. 6. Fabricated microstrip toroidal inductor. (a) Actual device for size comparison. (b) Test structure for two-port measurement.

transmission-line network and inter-via couplings, as well as input–output coupling have not been considered for the sake of simplicity of the model. A complete summary of results for the above designs is shown in the ﬁrst four rows of Table II.

A. Comparison With Spiral Inductor

To demonstrate the improvement in performance and compact footprint, a 11-nH inductor was designed in the conventional circular spiral inductor, as well as in the proposed toroidal inductor conﬁgurations. For a given inductance value, the objective was to compare the

and footprint values. For the spiral, a 31-mil RT duroid substrate with a dielectric constant of 2.2 and a metal thickness of 17

m was considered in microstrip conﬁguration. For the required value of inductance, a two-turn spiral with a linewidth and spacing of 0.5 mm and an inner radius of 0.75 mm turned out to be sufﬁcient. A two-turn toroid was realized with the same linewidth and spacing of 0.5 mm, conductor length of 3 mm on two back-to-back 31-mil substrates. Thus, the core of the toroid was 62-mil thick with both the top and bottom metallization layers symmetrically spaced from the central ground plane, as shown in Fig. 1(b). A comparison for the inductance and

for both structures as a function of frequency is given in Fig. 5(a) and (b). With a slightly higher value of inductance compared to that of the spiral inductor conﬁguration, the toroidal inductor offers higher

for the toroid was observed to be 219 compared to a corresponding maximum for the spiral

factors. The peak value of

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:48 UTC from IEEE Xplore.  Restrictions apply.

![Fabricated microstrip toroidal inductor. (a) Actual device for size com- parison. (b) Test structure for two-port measurement.](./figures/figure_06.png)

![Response comparison between a two-turn toroid and a two-turn spiral inductor with same line width and spacing. (a) Inductance. (b) Q factor.](./figures/figure_05.png)

---

<!-- Page 5 -->

PHILLIPS AND SETTALURI: NOVEL TOROIDAL INDUCTOR STRUCTURE WITH THROUGH-HOLE VIAS IN GROUND PLANE 1329

Fig. 7. Measurement results for the fabricated two-turn toroidal inductor shown in Fig. 6 (a) Inductance. (b) Q factor.

of 139. The spiral consumed an area of 24.63 mm

, while the toroid has a footprint of only 7.5 mm

. A comparison of selected electrical parameters for both structures is shown in the last two rows of Table II.

B. Experiment

The two-turn toroid described in Section III-A was fabricated on two back-to-back layers of Rogers RT Duroid 5880 substrate of 31-mil thickness. For a linewidth and spacing of 0.5 mm and the conductor length of 3 mm, a via diameter of 0.25 mm and a ground plane hole of 0.4-mm diameter were chosen. The structure was fabricated using the in-house milling machine facility. A 30-gauge wire with insulation removed was used to connect the top and bottom metal layers through the vias. A photograph of the fabricated toroidal inductor is shown in Fig. 6(a). The test inductor structure for the two-port measurement is shown in Fig. 6(b). Two-port, as well as short-circuited one-port measurements were carried out using the Hewlett-Packard 8722C network analyzer. A thru-reﬂect line (TRL) calibration was performed and the additional line lengths have been de-embedded from the measured parameters to obtain the network parameters of the device itself. A comparison of the measurement with the full-wave EM simulation is shown in Fig. 7. The slight discrepancies in the measured response may be attributed to the

in-house fabrication and not using plated through holes for the vias.

IV. CONCLUSION

A new simple design methodology for compact toroidal inductor conﬁgurations with an intermediate ground plane has been presented. An equivalent network model consisting of the interconnection of multiple coupled lines and multiple coupled slanted lines using vias through a ground plane has been used to realize the inductor conﬁguration. Equivalent-circuit model parameters for a through-hole via model have been determined through EM-based optimization. Two- and three-turn inductor geometries in stripline and microstrip-line conﬁgurations have been reported. A footprint comparison of the proposed toroidal conﬁguration with the conventional spiral inductor design has been shown to illustrate the compactness of the new geometries. For a similar inductance value, the toroidal inductor gave footprint reduction of over 300% and an improvement of

factor by 150%. The results are validated with the help of full-wave EM simulation for selected design examples. The results show good agreement. A two-turn microstrip toroidal inductor has been fabricated, and the test results show good agreement with the proposed theory. The new toroidal designs exhibit a considerable reduction in the foot print and improvement in the

factor, opening up a variety of possible applications for RF and mixed-signal applications.

REFERENCES

[1] A. Sutono, D. Heo, Y. Chen, and J. Lasker, “High-Q LTCC-based passive library for wireless system-on-package module development,” IEEE Trans. Microw. Theory Tech., vol. 49, no. 10, pp. 1715–1724, Oct. 2001. [2] P. Pieters, K. Vaesen, S. Brebels, S. Mahmoud, W. Raedt, E. Byne, and R. P. Mertens, “Accurate modeling of high-Q spiral inductors in thin-ﬁlm multilayer technology for wireless telecommunication application,” IEEE Trans. Microw. Theory Tech., vol. 49, no. 4, pp. 589–599, Apr. 2001. [3] I. J. Bahl, “Improved quality factor spiral inductors on GaAs substrates,” IEEE Microw. Guided Wave Lett., vol. 9, no. 10, pp. 398–400, Oct. 1999. [4] ——, “High-performance inductors,” IEEE Trans. Microw. Theory Tech., vol. 49, no. 4, pp. 654–664, Apr. 2001. [5] C. P. Yue and S. S. Wong, “Physical modeling of spiral inductors on silicon,” IEEE Trans. Electron Devices, vol. 47, no. 3, pp. 560–568, Mar. 2000. [6] A. Watson, P. Francis, K. Hwang, and A. Weisshaar, “Wide-band distributed modeling of spiral inductors in RFICs,” in IEEE MTT-S Int. Microw. Symp. Dig., Jan. 2003, pp. 1011–1015. [7] A. Watson, D. Melendy, P. Francis, K. Hwang, and A. Weisshaar, “A comprehensive compact-modeling methodology for spiral inductors in silicon-based RFICs,” IEEE Trans. Microw. Theory Tech., vol. 52, no. 3, pp. 849–857, Mar. 2004. [8] N. Talwalkar, C. P. Yue, and S. Wong, “Analysis and synthesis of on-chip spiral inductors,” IEEE Trans. Electron Devices., vol. 52, no. 2, pp. 176–182, Feb. 2005. [9] I. Bahl, Lumped Elements for RF and Microwave Circuits. Norwood, MA: Artech House, 2003, p. 88, 284-286. [10] Y. Kim and M. G. Allen, “Surface micromachined solenoid inductors for high frequency applications,” IEEE Trans. Comp., Packag. Manuf. Technol., vol. 21, no. 1, pp. 26–33, Jan. 1998. [11] S. Lee, J. Choi, and I. Yung, “Modeling and analysis of 3-D solenoid embedded inductors,” IEEE Trans. Electron. Packag. Manuf., vol. 25, no. 1, pp. 34–41, Jan. 2002. [12] V. Ermolov, T. Lindstrom, H. Nieminen, M. Olsson, M. Read, T. Ryhanen, S. Silanto, and S. Uhrberg, “Microreplicated RF toroidal inductors,” IEEE Trans. Microw. Theory Tech., vol. 52, no. 1, pp. 29–37, Jan. 2004.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:48 UTC from IEEE Xplore.  Restrictions apply.

![Measurement results for the fabricated two-turn toroidal inductor shown in Fig. 6 (a) Inductance. (b) Q factor.](./figures/figure_07.png)

---

<!-- Page 6 -->

1330 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 54, NO. 4, APRIL 2006

[13] W. Liu, J. Suryanarayanan, J. Nath, S. Mohammadi, L. P. B. Katehi, and M. B. Steer, “Toroidal inductors for radio frequency integrated circuits,” IEEE Trans. Microw. Theory Tech., vol. 52, no. 2, pp. 646–654, Feb. 2004. [14] P. Murgatroyd, “The optimal form for coreless inductors,” IEEE Trans. Magn., vol. 25, no. 5, pp. 2670–2677, May 1989. [15] M. Phillips and R. K. Settaluri, “New toroidal inductor conﬁgurations for LTCC applications,” in Proc. Ceram. Interconnect Technol.: Next Generation II, Denver, CO, Apr. 26–28, 2004, pp. 100–105. [16] R. K. Settaluri, A. Weisshaar, C. Lim, and V. K. Tripathi, “Design of compact multilevel folded-line RF couplers,” IEEE Trans. Microw. Theory Tech., vol. 47, no. 12, pp. 2331–2339, Dec. 1999. [17] A. Tripathi and V. K. Tripathi, “A conﬁguration oriented SPICE model for multiconductor transmission lines in an inhomogeneous medium,” IEEE Trans. Microw. Theory Tech., vol. 46, no. 12, pp. 1999–2005, Dec. 1998. [18] V. K. Tripathi, “On the analysis of symmetrical three-line microstrip circuits,” IEEE Trans. Microw. Theory Tech., vol. MTT-25, no. 9, pp. 726–729, Sep. 1977. [19] K. D. Marx and R. I. Eastin, “A conﬁguration-oriented SPICE model for multiconductor transmission lines with homogeneous dielectrics,” IEEE Trans. Microw. Theory Tech., vol. 38, no. 8, pp. 1123–1129, Aug. 1990. [20] Z. Chen, “Fast computation of multiport parameters of multiconductor coupled microstrip lines,” IEEE Trans. Microw. Theory Tech., vol. 43, no. 6, pp. 1393–1395, Jun. 1995. [21] D. Pozar, Microwave Engineering, 2nd ed. New York: Wiley, 1998, pp. 217–222. [22] H. Santos, G. Fischer, H. Tilmans, and J. van Beek, “RF MEMS for umbiquitous wireless connectivity part 2—Application,” IEEE Micro, vol. 5, no. 12, pp. 50–65, Dec. 2004.

Michael D. Phillips was born in Portland, OR, in 1973. He received the B.S. degree in electrical engineering and M.S. degree in electrical engineering (in the area of miniaturization of passive inductor design for RF and microwave applications) from Oregon State University, Corvallis, in 2002 and 2005, respectively. From 1991 to 1999, he served in the U.S. Navy as an Electronics Technician within the paciﬁc region. He is currently with the Test Engineering Division, Tektronix, Beaverton, OR.

Raghu Kumar Settaluri (M’98–SM’00) received the B.Tech. degree from the Sri Venkateswara University College of Engineering, Tirupathi, India, in 1983, and the Ph.D. degree from the Indian Institute of Technology, Delhi, India, in 1990. From 1986 to 1990, he was a Senior Scientiﬁc Of- ﬁcer-II with the Center for Applied Research in Electronics, Indian Institute of Technology. From 1991 to 1997, he was with Central Electronics Limited, Sahibabad, India, where he was a Senior Technical Manager and Group Leader in the Microwave Electronics Division. From April 1997 to December 1997, he was a Post-Doctoral Fellow with the National University of Singapore. In 1998, he joined the faculty of the Department of Electrical and Computer Engineering, Oregon State University, Corvallis, where he is currently an Associate Professor. He serves on the review panel for a number of program committees at the National Science Foundation (NSF). He coauthored FINCAD, the ﬁnline analysis and synthesis software (Artech House, 1996). His current areas of research include computer-aided design (CAD) modeling of microwave and millimeter-wave integrated-circuit components, multilayered embedded passives, RF integratedcircuit (RFIC) interconnects, on-chip magnetically tunable components, and package characterization. His biography is listed in Who’s Who in the Science and Engineering and Who’s Who in American Education. Dr. Settaluri is a member of the IEEE Microwave Theory and Techniques Society (IEEE MTT-S), the IEEE Magnetics Society, the IEEE Antenna and Propagation Society (IEEE AP-S), and the IEEE Electron Devices Society. He is on the Editorial Board of the IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES and the IEEE MICROWAVE WIRELESS AND COMPONENTS LETTERS.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:22:48 UTC from IEEE Xplore.  Restrictions apply.
