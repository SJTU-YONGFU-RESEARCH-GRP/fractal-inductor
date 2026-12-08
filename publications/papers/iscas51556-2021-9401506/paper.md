<!-- Page 1 -->

# A Highly Conﬁgurable and Extensible Spiral

# Capacitor Design for High Density or High

# Precision Applications

Jiajie Huang, Lulu Wang, Yewangqing Lu, Ting Zhou, Zhiwen Gu, Mingyi Chen, Yongfu Li*

Department of Micro-Nano Electronics and MoE Key Lab of Artiﬁcial Intelligence

Shanghai Jiao Tong University, China

*Email: yongfu.li@sjtu.edu.cn

2021 IEEE International Symposium on Circuits and Systems (ISCAS) | 978-1-7281-9201-7/20/$31.00 ©2021 IEEE | DOI: 10.1109/ISCAS51556.2021.9401506

Abstract—A conﬁgurable metal-oxide-metal (MOM) capacitor structure is highly desirable for the diversiﬁed electronics market. Based on the analytical study on different sources of capacitance in MOM capacitors, and understandings of how the lithography process impacts the ﬁnal shape of the capacitors, we proposed a highly conﬁgurable and extensible spiral based capacitor. Several forms of spiral capacitors have been generated and performed lithography simulation to obtain accurate capacitance value. Compared with the single-layer interdigital MOM capacitor, The proposed spiral based capacitors has been conﬁgured to achieve a 1.23× higher capacitance density than a MOM capacitor or the smallest variation among all structures.

Index Terms—Capacitor, metal-oxide-metal capacitor, optical proximity correction, lithography simulation, parasitic capacitance, fractal capacitance

I. INTRODUCTION

Capacitors play a signiﬁcant role in electronic applications [1]–[22]. As CMOS process technology continues to advance, the electronics market has further diversiﬁed and specialized. Standard foundries’ capacitors become no longer “one size ﬁts all”, conﬁgurable and extensible capacitor structure is needed to meet new market demand.

Generally, foundries provide two types of capacitors, metal-insulator-metal (MIM) and metal-oxide-metal (MOM) capacitors. MIM capacitor provides a high quality factor (Q-factor) and low series resistance (ESR) characteristics but it requires an additional insulating dielectric layer, which increases the fabrication cost and fabrication cycle [23]. As shown in Figs. 1 and 2, MOM capacitor is constructed with copper metal interconnect layers and its capacitance is estimated as a sum of area (due to overlap area), fringe (coupling between conductors in different planes), and lateral (coupling between non-overlapping conductors in the same plane) parasitic capacitance. With the downscaling of geometric distance between metal layers in the advanced process, this leads to an increase in the capacitance density [1], [2], [23]. Hence, MOM capacitor has become a better replacement for MIM capacitor.

To achieve a lower ESR and higher Q-factor of MOM capacitor, fractal capacitor has been developed and used in microwave circuits [3], [4], antennas [5], [6], transducers [7], transformers [8], [9], capacitors [10], [11], [22], couplers

978-1-7281-9201-7/21/$31.00 ©2021 IEEE

Top Plate

A

B

Cl

Bottom Plate

A

B

Ca Cf Ca

B A

Area Capacitance

C

D

Cl

Fringe Capacitance

C

D

(c) Cross-Sectional View

Lateral Capacitance

(a) 3D View

(b) Top View

Fig. 1. 3D of a MOM capacitor and sources of its capacitance (a) 3D view, (b) top view, and (c) cross-sectional view.

Top Plate

Ca B

B B A

Bottom Plate

A

B

Area Capacitance

Fringe Capacitance

A

B A A

A

B

Lateral Capacitance

(b) Sandwiched

(a) Parallel-Stacked

(c) Cross-connected

Fig. 2. Two different methods of implementing multi-layer MOM capacitor (a) parallel-stacked capacitor (b) sandwiched capacitor (c) cross-connected capacitor.

[12], transmission lines [13], ﬁlters [14], MEMS [15], analog-to-digital-converter [16], and among others. It uses well known space ﬁlling curve technique to increase the capacitance density by increasing the length of the periphery (number of corners) of capacitor [22]. However, with the increasing number of corners, lithography distortions like corner rounding (short), bridging (short), pinching/necking (open), and line-end pull back (open) will reduce fractal capacitor yield (Fig. 3). It is no longer guaranteed to perform parasitic extraction (PEX) on the physical layout polygons to estimate the capacitance value.

In this work, we analytically study on different sources of capacitance in MOM capacitors, and understand how lithography process impacts on the ﬁnal shape of the capacitors (Section II). With these understandings, we propose a new type of conﬁgurable and extensible spiral capacitor structure, which can be transformed into a high density or high precision capacitor for various electronic applications (Section II-C). To address the aforementioned challenges in designing the new type of MOM capacitor, we have evaluated the various

Authorized licensed use limited to: IEEE Xplore. Downloaded on May 14,2021 at 07:58:42 UTC from IEEE Xplore.  Restrictions apply.

![3D of a MOM capacitor and sources of its capacitance (a) 3D view, (b) top view, and (c) cross-sectional view.](./figures/figure_01.png)

![Two different methods of implementing multi-layer MOM capacitor (a) parallel-stacked capacitor (b) sandwiched capacitor (c) cross-connected capacitor.](./figures/figure_02.png)

---

<!-- Page 2 -->

Short

Bridging

Open

Necking/pinching

Rounding

Missing Island

Open

Line-end Pull Bac

Open

Fig. 3. Different types of lithography classiﬁcation for metal interconnect

TABLE I A LIST OF DESIGN RULES USED IN THE CAPACITOR

Rule Name Descriptions condition value

ME1W Minimum Line width ≤ 100 ME1S Minimum Line spacing ≥ 100 ME2S Minimum Line end spacing ≥ 120

physical layout forms of the extensible spiral capacitor and compared it with the conventional interdigital MOM capacitor (Section III). We performed various physical veriﬁcations, i.e. (a) design rule check (DRC), (b) optical proximity correction (OPC), and (c) parasitic extraction on these original layouts and its simulated post-lithography layouts. Based on the simulated post-lithography layouts, we have achieved a higher capacitance density of 1.23×.

II. ANALYZING OUR PROPOSED CAPACITOR DESIGN

To design the physical layout of a customized MOM capacitor, we need to understand the various sources of its capacitance and identify the lithography weak-points.

A. Sources of Capacitance

As shown in Fig. 1, there are three main type of capacitance within a multi-layer MOM capacitor: (1) area capacitance, (2) fringe capacitance, and (3) lateral capacitance. Area capacitance: An area capacitance, Ca, is formed due to the overlapping of two conductors on different metal interconnect layers and its value is proportional to the area of the overlapped region. Fringe capacitance: A fringe capacitance, Cf, is formed due to the coupling effect with two non-overlapping conductors across different metal interconnect layers. Lateral capacitance: The lateral capacitance, Cl, is formed due to the coupling effect with two side-by-side conductors on the same metal interconnect layer.

The capacitance density can be improved by exploiting both lateral and vertical electric ﬁeld components. As shown in Fig. 2, there are three methods of forming multi-layer MOM capacitor, namely (a) parallel-stacked, (b) sandwiched, and (c) cross-connected capacitors. With the downscaling of physical geometry, high aspect ratio of the metal interconnect

91nm

Corner-to- Corner Spacing

Line-to- Line Spacing

161nm

158nm

93nm

134nm

156nm

91nm

137nm

136nm

134nm

`

Fig. 4. Diagonal Distances between the corners of the spiral capacitor.

and with the use of metal vias, the lateral capacitance, Cl, has signiﬁcantly contributed to the overall capacitance of the MOM capacitor [1]. Therefore, parallel-stacked and cross-connected capacitors are more preferred compared to the sandwiched capacitor. We simplify the study of high-density multi-layer MOM capacitor into a single layer MOM capacitor.

B. Impacts of Lithography

For advanced CMOS process technology, some patterns in the physical design are highly sensitive to lithographic process variations and defects, which may potentially cause capacitance variation and even open or short circuit failures [24]. These patterns are commonly termed as lithographic hotspot (HS). As shown in Fig. 3, corner rounding (short), bridging (short), pinching/necking (open), and line-end pull back (open) are common types of lithographic HS related to the design of a MOM capacitor. Lithography simulation provides an early indication of possible printing problem (HS) during fabrication. Thus, foundry applies optical proximity correction (OPC) to the physical layout to minimize HS. This is followed by lithography simulation to obtain the contours of the physical layout for design rule check (DRC) veriﬁcation. Parasitic extraction (PEX) can be applied to these contours to obtain more realistic capacitance value.

C. Conﬁgurable and Extensible Capacitor Structure

A single orthogonal layout MOM capacitor design can be decomposed into two different structures, (1) straight line segments and (2) 90◦corner segments. We have designed several test structures and performed OPC and lithography simulations to measure the physical dimensions of the structures and its lateral capacitance.

As shown in Fig. 4, we have observed that the straight line spacing (line-to-line spacing) and 90◦corner spacing (corner-to-corner spacing) have changed from 100nm to ∼90nm and from 140nm to 130∼160nm, respectively. The variation in line-to-line spacing is much smaller than corner-to-corner spacing and the most outer corner distance has a larger variation compared to the internal corner distance. Since the number of corners under a given area is ﬁxed, the locations of the corner structures affect the capacitance density

Authorized licensed use limited to: IEEE Xplore. Downloaded on May 14,2021 at 07:58:42 UTC from IEEE Xplore.  Restrictions apply.

![Diagonal Distances between the corners of the spiral capacitor.](./figures/figure_04.png)

![Different types of lithography classiﬁcation for metal interconnect](./figures/figure_03.png)

---

<!-- Page 3 -->

(b) Method #1: Increase Iteration (c) Method #2: Increase Grouping

Fig. 5. Examples of Proposed Extensible Spiral Structure Capacitor: (a) spiral capacitor with an iteration of i1=1 with a group of g=1, (b) method #1 is to increase iteration, i1=2 with group of g=1, and (c) method #2 is to increase the number of grouping, i1=2 with group of g=2.

Top Plate

Lateral Capacitance, CL

Bottom Plate

Extensible Distance

(a) A 1st-iteration Spiral

2 0

## (a) Interdigital (b) Spiral Capacitor (i1=0,g1=1;i2=2,g2=12)

and its variation. For example, the diagonal distance between the corners has decreased from 140nm to ∼134nm along with the increasing number of adjacent corners, increase the total capacitance after lithography simulation.

Based on these studies, we propose a new type of conﬁgurable spiral capacitor, which is conﬁgurable and extensible for high capacitance density or precision. As illustrated in Fig. 5(a), the basic form of the capacitor is a spiral capacitor. The size of the structure can be increased through either (1) increasing the number of turns/iterations (Fig. 5(b)), (2) increasing the number of groups (Fig. 5(c)), and (3) extending the length/width of the structure. Based on the study, the capacitor with the maximum number of turns provides the highest capacitance density due to the decrease of diagonal distance between corners after lithography and the capacitor with the maximum number of groups provides the smallest variations (precision).

1

2345 6789101112

13 1

## (c) Spiral Capacitor (i1=13,g1=1)

104nm

104nm

Fig. 7. Lithography hotspot (marked as ‘Green’ maker) observed at the corner of the MOM capacitor if the line end spacing is 100nm.

III. EVALUATIONS OF PROPOSED CONFIGURABLE AND

EXTENSIBLE SPIRAL CAPACITOR

Fig. 6. Lithography simulation result on a 10µm × 10µm with 100nm line-width and 100nm line-space (a) Conventional Interdigital MOM Capacitor and Proposed Extensible Spiral Capacitor with (b) highly extensible and repeatable form with i1=0, g1=1; i2=2, g2=12, (c) highly spiral form with i1=13,g1=1.

Authorized licensed use limited to: IEEE Xplore. Downloaded on May 14,2021 at 07:58:42 UTC from IEEE Xplore.  Restrictions apply.

![Examples of Proposed Extensible Spiral Structure Capacitor: (a) spiral capacitor with an iteration of i1=1 with a group of g=1, (b) method #1 is to increase iteration, i1=2 with group of g=1, and (c) method #2 is to increase the number of grouping, i1=2 with group of g=2.](./figures/figure_05.png)

![Lithography simulation result on a 10µm × 10µm with 100nm line-width and 100nm line-space (a) Conventional Interdigital MOM Capacitor and Proposed Extensible Spiral Capacitor with (b) highly extensible and repeatable form with i1=0, g1=1; i2=2, g2=12, (c) highly spiral form with i1=13,g1=1.](./figures/figure_06.png)

![Lithography hotspot (marked as ‘Green’ maker) observed at the corner of the MOM capacitor if the line end spacing is 100nm.](./figures/figure_07.png)

---

<!-- Page 4 -->

TABLE II COMPARISONS BETWEEN INTERDIGITAL CAPACITOR AND THE PROPOSED CAPACITOR OF DIFFERENT ITERATIONS

Type Name Number of Iterations Number of Groups Original Capacitance Post-OPC Capacitance Difference i1 i2 g1 g2 fF fF fF %

Interdigital Capacitor Conventional - - - - 43.62 47.42 3.80 8.70

Cap. A 2 1 8 1 45.25 48.54 3.29 7.26 Cap. B 3 0 5 0 45.49 50.84 5.35 11.75 Cap. C 4 2.5 2 1 45.44 49.05 3.61 7.94 Cap. D 5 4 2 1 45.54 51.63 6.09 13.36 Cap. E 6 2 2 1 45.56 55.23 9.67 21.22 Cap. F 7 6.5 1 1 45.65 53.39 7.74 16.96 Cap. G 8 5.5 1 1 45.66 54.21 8.54 18.71 Cap. H 9 4.5 1 1 45.68 53.25 7.57 16.58 Cap. I 10 3.5 1 1 45.66 54.65 8.99 19.69 Cap. J 11 2.5 1 1 45.67 56.35 10.68 23.39 Cap. K 12 1.5 1 1 45.85 56.81 10.96 23.90 Cap. L 13 0 1 0 45.73 58.36 12.63 27.61

Proposed Conﬁgurable and Extensible Spiral Capacitors

In this work, we have implemented several types of extensible spiral capacitors and the dimensions of these capacitors follow the physical design rules of 55nm CMOS technology. A summary of the design rules is listed in Table I. Each capacitor is drawn within a boundary of 100µm by 100µm using minimum line width, line spacing, and line end spacing. To evaluate and demonstrate the advantages of our proposed structure, we have performed (a) lithography simulation to identify the number of possible hotspots (b) parasitic extraction (PEX) of the original physical layout design and the simulated contour of the physical layout design (Post-OPC). Table II details the performance matrices (original capacitance, post-OPC capacitance and its differences) of the interdigital capacitor and the proposed spiral structure with different numbers of iterations and groups.

Lithography Simulations: In this work, we use “LITHO DENSEOPC” and “LITHO OPCVERIFY” functions in the Mentor Graphic nmOPC lithography platform to perform optical proximity correction (OPC) on the physical layout and followed by lithography simulation to obtain the contours of the physical layout for DRC veriﬁcation, respectively. Figs. 6(a)-(c) illustrates the lithography simulation results for all the inter-digital and proposed spiral capacitors. To verify the sensitive of the design rules, we have reduced the line-end spacing from 120nm to 100nm (minimum line spacing rule) and we observed lithography HS at the internal corner of the capacitor (Fig. 7). Therefore, since we did not observe any lithography HS in the inter-digital and our proposed extensible spiral capacitors, we can simply conclude that the capacitors can be safely used for manufacturing in the 55nm CMOS process.

Parasitic Extraction (PEX) Simulations: We have performed PEX simulations on the original layouts and the lithography generated contours (post-OPC) to understand the changes in the capacitance. The experimental result presented in Table II closely correlate with the analytical study of the single layer MOM capacitor (Section II-C). The capacitor, Cap. L, with the maximum number of turns, i1=13, g1=1 (Fig. 5(c)) provides the highest capacitance density and the capacitor, Cap. A,

with the maximum number of groups, i1=2, g1=8; i2=1, g2=1, provides the smallest variations (precision). Compared with the conventional inter-digital capacitor (Fig. 5(a)), Cap. L has achieved a 1.23× higher capacitance density (Post-OPC) and Cap. A has achieved the smallest variation among all structures. Thus, our methodology and proposed architecture allows us to fabricate either a high density or high precision capacitor.

IV. CONCLUSIONS

In this paper, a highly conﬁgurable and extensible spiral based capacitor has been presented. The proposed structure is derived based on the analytical study on different sources of capacitance in MOM capacitors, and understand how lithography process impacts on the ﬁnal shape of the capacitors. To validate the performance of proposed structure, several forms of spiral capacitors have been generated and underwent lithography simulation to obtain accurate capacitance value. Compared with the single layer interdigital MOM capacitor, the proposed spiral based capacitor has achieved a 1.23× higher capacitance density and has achieved the smallest variation among all structures.

V. ACKNOWLEDGEMENTS

This research is supported in part by the National Key Research and Development Program of China under Grant No. 2019YFB2204500 and in part by the Science, Technology and Innovation Action Plan of Shanghai Municipality, China under Grant No. 1914220370.

REFERENCES

[1] R. Aparicio and A. Hajimiri, “Capacity limits and matching properties

of integrated capacitors,” IEEE Journal of Solid-State Circuits, vol. 37, no. 3, pp. 384–393, Mar. 2002. [2] H. Omran, H. Alahmadi, and K. N. Salama, “Matching Properties of

Femtofarad and Sub-Femtofarad MOM Capacitors,” IEEE Transactions on Circuits and Systems I: Regular Papers, vol. 63, no. 6, pp. 763–772, Jun. 2016. [3] C. A. Chang, Chih-Cheng Cheng, and J. A. Yeh, “Analysis and modeling

of liquid-crystal tunable capacitors,” IEEE Transactions on Electron Devices, vol. 53, no. 7, pp. 1675–1682, Jul. 2006.

Authorized licensed use limited to: IEEE Xplore. Downloaded on May 14,2021 at 07:58:42 UTC from IEEE Xplore.  Restrictions apply.

---

<!-- Page 5 -->

[4] J. A. Yeh, C. A. Chang et al., “Microwave characteristics of

liquid-crystal tunable capacitors,” IEEE Electron Device Letters, vol. 26, no. 7, pp. 451–453, Jul. 2005. [5] T. Kikkawa, K. Kimoto, and S. Watanabe, “Ultrawideband characteristics of fractal dipole antennas integrated on Si for ULSI wireless interconnects,” IEEE Electron Device Letters, vol. 26, no. 10, pp. 767–769, Oct. 2005. [6] A. Basim Shaalan, “Design of fractal quadratic Koch antenna,” in

International Multi- Conference on Systems, Signals and Devices, Jun. 2010, pp. 1–4. [7] A. J. Mulholland, J. W. Mackersie et al., “The use of fractal geometry in

the design of piezoelectric ultrasonic transducers,” in IEEE International Ultrasonics Symposium, Oct. 2011, pp. 1559–1562. [8] C. Panchal and J. Lu, “High Frequency Planar Transformer (HFPT) for

Universal Contact-Less Battery Charging Platform,” IEEE Transactions on Magnetics, vol. 47, no. 10, pp. 2764–2767, Oct. 2011. [9] H. Hsu and C. Chien, “Multiple Turn Ratios of On-Chip Transformer

With Four Intertwining Coils,” IEEE Transactions on Electron Devices, vol. 61, no. 1, pp. 44–47, Jan. 2014. [10] T. E. Kolding, “A Study of Layout Strategies for Lowering RF CMOS

Device Tolerances,” in European Microwave Conference, vol. 2, Oct. 1999, pp. 209–212. [11] R. Aparicio and A. Hajimiri, “Capacity limits and matching properties

of lateral ﬂux integrated capacitors,” in IEEE Custom Integrated Circuits Conference (CICC), May 2001, pp. 365–368. [12] N. Jagatheesh, P. Muthukumaran, and S. Navin Andrew Prince, “Design

and implementation of hybrid ring coupler for 800MHz–1200 MHz,” in IEEE International Conference on Advanced Communications, Control and Computing Technologies, May 2014, pp. 60–63. [13] H. Xu, G. Wang, and Q. Peng, “A composite right/left handed

transmission line using fractal-shaped dentiform capacitor and meandered-line short-circuited stub inductor,” in IEEE International Symposium on Microwave, Antenna, Propagation and EMC Technologies for Wireless Communications, Nov. 2011, pp. 278–281. [14] M. Esa, D. Thayaparan et al., “Miniaturized microwave modiﬁed Koch

fractal Hairpin Filter with harmonic suppression,” in IEEE Asia-Paciﬁc Conference on Applied Electromagnetics (APACE), Nov. 2010, pp. 1–4. [15] A. M. Elshurafa, P. H. Ho et al., “Low-voltage puzzle-like fractal

microelectromechanial system variable capacitor suppressing pull-in,” Micro Nano Letters, vol. 7, no. 9, pp. 965–969, Sep. 2012. [16] Z. Lei, Z. Xiaolin, and J. Wenxin, “A lateral ﬁeld non-binary split

weighted capacitor array based on fractal curve for SAR ADC,” IEICE Electronics Express, vol. 17, no. 5, pp. 20 200 034–20 200 034, 2020. [17] Y. Li, Z. Zhang, and Y. Lian, “Energy-efﬁcient charge-recovery

switching scheme for dual-capacitive arrays SAR ADC,” Electronics Letters, vol. 49, no. 5, pp. 330–332, Feb. 2013. [18] Y. Li and Y. Lian, “Improved binary-weighted split-capacitive-array

DAC for high-resolution SAR ADCs,” Electronics Letters, vol. 50, no. 17, pp. 1194–1195, Aug. 2014. [19] W. Mao, Y. Li et al., “Area efﬁcient non-fractional binary-weighted

split-capacitive-array DAC for successive-approximation-register ADC,” Electronics Letters, vol. 53, no. 7, pp. 452–454, Mar. 2017. [20] ——, “A Low Power 12-bit 1-kS/s SAR ADC for Biomedical Signal

Processing,” IEEE Transactions on Circuits and Systems I: Regular Papers, vol. 66, no. 2, pp. 477–488, Feb 2019. [21] Y. Li, Z. Zhang et al., “Placement for Binary-Weighted Capacitive Array

in SAR ADC Using Multiple Weighting Methods,” IEEE Transactions on Computer-Aided Design of Integrated Circuits and Systems, vol. 33, no. 9, pp. 1277–1287, Sep. 2014. [22] H. Samavati, A. Hajimiri et al., “Fractal capacitors,” IEEE Journal of

Solid-State Circuits, vol. 33, no. 12, pp. 2035–2041, Dec. 1998. [23] IEEE. (2020) International roadmap for devices and systems. [Online].

Available: https://irds.ieee.org/editions/2020 [24] D. Z. Pan, B. Yu, and J.-R. Gao, “Design for manufacturing with

emerging nanolithography,” IEEE Transactions on Computer-Aided Design of Integrated Circuits and Systems, vol. 32, no. 10, pp. 1453–1472, Sep. 2013.

Authorized licensed use limited to: IEEE Xplore. Downloaded on May 14,2021 at 07:58:42 UTC from IEEE Xplore.  Restrictions apply.
