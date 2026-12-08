<!-- Page 1 -->

# 1268 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 38, NO. 9, SEPTEMBER 1990 The Current Distribution and AC Resistance of a Microstrip Structure

Abstract-This paper presents an analysis of the ac resistance in a microstrip structure for any metallization thickness by deriving the current distribution over the strip cross section. The analysis uses the separation of variables technique and the Green’s function method. It shows that the skin current of the strip is concentrated toward the ground plane in a microstrip structure. In the extreme case, the ac resistance of the strip can be twice as high as the ac resistance of the same strip isolated. The imperfect ground plane also adds to the total conductor loss of a microstrip line. For a wide strip over a lossy ground plane at high frequency, the ground plane surface current distribution is concentrated directly under the strip, and the ground plane ac resistance can be as large as the strip ac resistance. Therefore, the total ac resistance of the microstrip line can be four times as high as that of an isolated strip conductor.

I. INTRODUCTION URING THE last few years, applications of planar D microwave integrated circuits with large integrations at higher frequencies have pushed these circuits toward very miniaturized structures built of thin narrow microstrip lines with inherently high conductor loss. It has also been understood that among the three major sources of loss, i.e., conductor loss, dielectric loss, and radiation loss, conductor loss is the most significant in a microstrip line [l]. The 1 to 3 dB insertion loss, which is usual in a practical circuit, points out the importance of the conductor loss. Thus, with the improved accuracy of recent CAD programs for MMIC’s, for example [2] and [31, a better characterization of the conductor loss is a necessity. The total conductor loss in a microstrip line (Fig. 1) is composed of two parts, that is, the loss of rectangular strip and the ground plane loss. One of the widely used techniques in conductor loss calculations, especially in microstrip lines, is the incremental inductance rule, introduced by Wheeler [4]. This method is based on the fact that the series skin impedance per unit length,

Z = R - I ; j X = R + j w L ,

has equal real and imaginary parts at high frequencies;

Manuscript received July 11, 1989; revised April 24, 1990. This work was supported by the Iranian Ministry of Culture and Higher Education (through a graduate scholarship), by the Canadian National Science and Engineering Research Council under Operating Grant A3804, and by the Communication Research Centre, Canada, under Contract 36001-9-

3581/01-SS.

The authors are with the Electrical Engineering Department, Univer-

sity of Waterloo, Waterloo, Ontario, Canada N2L 3G1.

IEEE Log Number 9036771.

Fig. 1. A typical microstrip line.

therefore, a knowledge of one, the imaginary part in this case, leads to the value of the other. In this technique, the internal inductance, Li, is computed by the value of the change in external inductance caused by an incremental recession of all metallic walls carrying a skin current. Based on this method, the conductor loss of microstrip lines was first analyzed by Puce1 et al. [5] and then by Wheeler [6]. The requirement for Wheeler’s incremental rule to be acceptable is that the cross-sectional dimensions of the conductor be large compared with the skin depth, say four times the skin depth. This theory no longer holds when the skin depth is of the order of the metallization thickness; therefore, in recent years, as a direct result of the demands on modern integrated circuits, there has been an increasing effort to develop better analysis techniques to cover the entire frequency range. Nevertheless, despite the many papers dealing with the subject, even Haefner’s experimental results in 1937 [71 on a single isolated strip, a theoretical verification has not been presented until recently 181, [91. The major problem of existing analyses is that none of the papers gives a current distribution over the cross section of the conductor. Such analysis will provide insight into the loss mechanism of a microstrip structure. Only for the ideal case of lines made of perfect conductor do there exist analyses for the surface current distribution, e.g., [lo] and [ll]. The detailed current distribution and ac resistance of an isolated strip conductor were recently treated by the authors [12]. In this paper, we will compare the ac resistance of the strip in a microstrip structure with that of an isolated strip for better understanding of the conductor loss mechanism.

0018-9480/90/0900-1268$01.00 01990 IEEE

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:38 UTC from IEEE Xplore.  Restrictions apply.

![A typical microstrip line.](./figures/figure_01.png)

---

<!-- Page 2 -->

FARAJI-DANA AND CHOW: CURRENT DISTRIBUTION AND AC RESISTANCE 1269

11. BASIC ASSUMPTIONS We assume an external axial excitation field uniformly distributed around the strip conductor. Obviously it is a reasonable assumption as long as the examined cross section of the microstrip structure is far enough from the excitation point. Since the magnitudes of the transverse components of the current have negligible values compared with the longitudinal components [13] for the normal size of a strip in a microstrip line ( w e  AJ, it is assumed that the current distribution inside the conductor has only a z component. We also assume no variations with the z direction, which implies no charge accumulation on the surface of the conductor and consequently no contribution from the surface charge to the E, field in a real microstrip line. It may, however, seem unreasonable to ignore the z variation, since an e-jp’ dependence is the very first property of the field components in any transmission line. However the above assumption has been accepted in the literature [8], [9], [14] wherever a model for the conductor loss calculations is considered. In particular, Djordjevic et al. [141 give a discussion of how one can include the effect of the surface charge in the uniformly impressed field and thus ignore the z variation of the fields. This assumption is also supported by Wheeler’s familiar incremental inductance rule [4], where the magnetic field generated by the axial current flow is used to find the strip loss. According to Wheeler [6], “the magnetic loss factor from the skin depth can be evaluated from knowledge of the inductance of the line, which is independent of the dielectric.” This means that since a knowledge of the inductance alone can give rise to the calculation of the ac resistance, there exists no contribution from the accumulated surface charge; thus not only the z variations but also the presence of the dielectric substrate can be ignored. It is also mentioned by Mittra and Itoh [151 that Wheeler’s method of computing the conductor loss by using the stored magnetic energy has been verified experimentally. The z variation is presently being investigated and will be submitted for publication [16]. In this paper, however, we follow the fashion of the literature, and our simplified model of a microstrip line for conductor loss calculations is a 2-0 model composed of a strip conductor over a lossy infinite ground plane. We first find the axial current distribution across the strip cross section, from which the strip ac resistance is computed. We then use this current distribution to find the surface current distribution, J,(x), on the infinite ground plane, from which we find its ac resistance.

111. FORMULATION OF THE PROBLEM A. The Current Distribution and ac Resistance of the Strip Fig. 2 shows the cross section of the strip conductor (with a width of w and a thickness of t). Let the internal axial electric field distribution be denoted by Ef(x, y). To

Fig. 2. The strip conductor with its unknown boundary conditions.

find the axial current distribution,

J’( x 9 Y 1 = aEf( x 9 Y 1

we consider the solutions for the E, field in the interior and exterior regions. These two regions are separated by the boundary line of the strip. The continuity of these solutions at the boundary is used to find the unknown Et. For the interior region, it is understood that for a good conductor (ox e a), Ef(x, y )  is governed by [17]

V 2 ~ f ( x ,  y )  = jwpaEf( x ,  y ) (1)

where the unknown boundary conditions are written as

W W ( E ; ( x ) y = o ,  - - < x < + - 2 2

W W (E,b(X) y = t ,  - - < x < + - . 2 2

The unknown E,“ field on the boundary, calculated from the exterior region solution, is the sum of the external excitation field EFt and the electric field generated by the current distribution J,, i.e.,

E,”(x, y )  =EF‘+jWI2 /‘aE;( x r , y f ) g ( x ,  y;x’,y’) dy’,‘ - w / 2  0 (3)

where g ( x ,  y ;  x’, y’) is the appropriate Green’s function (see Appendix 11). Equations (1) and (3) form a set of equations for the unknowns E: and E,“ which can be solved for a given external excitation field E:*. The solution is given below. Equations (1) and (2) for the Ef field at the interior points of the strip have a solution in orthogonal function series with the function coefficients related to E,” values at different points around the boundary. Appendix I gives the analytical solution of the equations in the matrix form

( E : )  = [LI(E,”) ( 4)

where ( E f )  is a column matrix of N elements, (E,”) is a column matrix of Ns elements, and [ L ]  is a rectangular matrix of N X Ns elements. Appendix I1 derives the following matrix equation for the exterior field solution given by (3):

(E,”) = (E:*) + [GI(Ef) (5)

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:38 UTC from IEEE Xplore.  Restrictions apply.

![The strip conductor with its unknown boundary conditions.](./figures/figure_02.png)

---

<!-- Page 3 -->

1270 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 38, NO. 9, SEPTEMBER 1990

where (E:) and (E:) have the same dimensions as in (41, (E:') is a column matrix of Ns elements, and [GI is a matrix of Ns x N elements. Substituting (4) into (5) forms a set of linear equations for the unknown (E:) with respect to the given external excitation field (E,""'). That is,

([ZI-[GI[LI)(E,b) =(E?') (6)

where [I] is an Ns X Ns identity matrix. With (E:) solved by (6), the interior electric field (E:) is obtained from (4) and the ac resistance of the strip, R,, is given by

B. The Current Distribution and ac Resistance of the Ground Plane

given by The surface current distribution, denoted by J,(x), is

where Hx(x, - h )  is the surface magnetic field, given by

ff,(x,y) / f J , ( x ' , y ' ) ~ H ( x , y ; x ' , y ' ) dy'dx'. ( 9 ) - w / 2  0

Appendix I1 gives the expression of the Green's function g, for the lossy ground plane and appropriate approximations used in its computation.

Upper Edge

5

The ground plane loss can therefore be computed by the following equation 1181:

This gives

where R, is the ac resistance of the ground plane carrying the total current of Z,, and Rm is the surface resistance of the ground plane, defined by 1 as R =-

where 6 and a are the skin depth and conductivity of the ground plane, respectively. By combining (10) and (S), and in view of the symmetry, we have

IV. CURRENT DISTRIBUTION OVER THE STRIP CROSS SECTION

Equation (6) was used to find the axial E, field distribution on the boundary of a strip conductor with the aspect ratio w / t  = 5 in a microstrip line structure. The structure has a width to height ratio w / h  = 0.1 and the ground plane is in gold (a = 4.1 x lo7 [S/m]). The operating frequency, f, has been given in terms of a more useful parameter:

Fig. 3. Normalized )E,/Ey'1 field distribution on the boundary of a strip over an infinite ground plane in gold at different normalized frequencies P = 42afA: w / f  = 5 and w / h  = 0.1.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:38 UTC from IEEE Xplore.  Restrictions apply.

![Normalized )E,/Ey'1 field distribution on the boundary of a strip over an infinite ground plane in gold at different normalized frequencies P = 42afA: w / f = 5 and w / h = 0.1.](./figures/figure_03.png)

---

<!-- Page 4 -->

FARMI-DANA AND CHOW: CURRENT DISTRIBUTION AND AC RESISTANCE 1271

(w/h)=O.l 1-

Lower Edge 0.80

known as the normalized frequency in the literature [81, where p and A are the permeability and cross-sectional area of the conductor respectively. The use of this parameter allows one to compare the ac resistance and field distribution of strips with the same aspect ratio over a certain ground plane, as is required by the principle of similitude [191. According to this principle the field distribution and the ac resistance of the strip can be characterized by three parameters only, i.e., w / t ,  w / h ,  and P . Different normalized frequencies P were examined and the computed field distributions are plotted in Fig. 3. The small value of w / h  = 0.1 indicates that the strip is far enough away from the ground plane to have a symmetric field distribution like an isolated conductor. Nevertheless, a relative concentration of 3% to 7% can still be observed at the center point of the lower side of the strip compared with its upper side, depending on the value of P. The E, field distribution shows a sharper edge behavior as P assumes larger values. Moreover, the E, field distribution approaches zero at higher normalized frequencies. This is an indication of the tangential E-field boundary condition as the perfect conductor state is reached. Convergence of the above computations and other remarks on the numerical calculations are given in Appendix I. We also computed the transverse magnetic field at an observation point while its distance to the edge of the strip, r, approaches zero. It is found that Meixner's edge condition still holds for a lossy edge; i.e., the transverse field components do not grow faster than r-'I3 as r + 0 [20], [21]. However, as has been found for an isolated strip conductor [121, the field distribution flattens out at the

Upper Edge

3

edge. That is, the current density J, is not singular at an edge with finite conductivity. Very wide strips, with w / h = 5 and 10, were examined with the same aspect ratio of w / t  = 5 at P = 3. As the plotted results in Fig. 4 show, for w / h  = 5 and 10 the relative concentrations of the E, field at the center point of the lower side are approximately 40% and 50%, respectively, more than that of the upper side, while for w / h  = 0.1 this number is only about 5%. Fig. 5 gives a comprehensive view of the field concentration at the lower portion of the strip by comparing the 3-D plots of the E, field distribution over the cross section of the strip for w / h  = 0.1 and 5.

v. DISTRIBUTION OF THE GROUND PLANE SURFACE CURRENT DENSITY J&x) Fig. 6 plots the ground plane current distribution IJ,(x)l in A/m normalized to the averaged current density Z, / w on the strip. The normalization factor has been chosen in such a way that when the strip is very wide, i.e. ( w / h )  -+ w, as shown in Fig. 10, all the ground plane current is seen to be directly under the strip. In this case the current distribution curve will approach a pulse with unit height in the ordinate and unit width in the abscissa. The w / h = 10 curve in Fig. 6 shows this pulse shape current distribution clearly. For more moderate strip width, e.g. w / h  = 5, the height of the maximum current density decreases and the current spreads out beyond w / 2 ,  the edge of the strip. For narrow strip width, e.g. w / h  = 0.2, Fig. 6 shows that the ground plane current may spread out so widely from the edge of the strip that its contribution to the total ac resistance of the microstrip line is negligible.

Fig. 4. Normalized IE,/E:X'I field distribution on the boundaly of a strip over an infinite ground plane in gold with different w / h  ratios: w / t  = 5 and P = 3.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:38 UTC from IEEE Xplore.  Restrictions apply.

![Normalized IE,/E:X'I field distribution on the boundaly of a strip over an infinite ground plane in gold with different w / h ratios: w / t = 5 and P = 3.](./figures/figure_04.png)

---

<!-- Page 5 -->

1272 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 38, NO. 9, SEPTEMBER 1990

kJ (b) Fig. 5. 3-D plot of the normalized IE,/E,eX'( field distribution over the strip cross section for w/f = 5 and P = 9 when (a) w / h  = 0.1 and (b) w / h  = 5.

The normalization used for J,(x) has made the plotted curves less sensitive to the frequency, as they proved to remain unchanged for the frequency range of 1 to 20 GHz and 10 to 50 GHz for the strips with thicknesses of 4 pm and 2 pm respectively.

0.80

- 3 0.60

2! \

\0.40

0.0 2.0 4.0 6.0 8.0 1C 0

Fig. 6. Normalized surface current density distribution on the ground plane for different w / h  ratios.

-w/2 R . d  WIZ * x

## 4y ty

(4 (b)

Fig. 7. Effective cross section of current at high frequency where (a) w / h  + 0 and (b) w / h  +m.

VI. VARIATIONS OF THE STRIP AC RESISTANCE

Based on the argument of Section IV, for small values of w / h  ( w / h  --j 0) the field distribution over the conductor cross section is very similar to that of the isolated strip conductor; i.e., it is symmetric with respect to the x = O and y = t /2 lines with the previously described Meixner edge behavior. Fig. 7(a) shows a model of the effective current cross section for this asymptotic case by the hatched area. On the other hand, when w / h  assumes larger values, there will be a higher concentration of the current density distribution on the lower side of the cross section. Ideally when w / h  -+m the effective cross section of the current path can be modeled as a layer of current flowing on the lower side of the strip while the upper side carries no current. This asymptotic situation, shown in Fig. 7(b), implies that the ac resistance of the strip, R , ,  at high frequency can be twice as high as that of an isolated strip (denoted by RaJ. Therefore

lim R , = R a , lim R , =  2R,,. (13)

w / h + O w / h  +m

Fig. 8 compares the variations of R a , / R d c  for strips with different aspect ratios, w/ t, versus normalized frequency P for the asymptotic case of w / h - + 0 ;  i.e., the strip is very far from the ground plane (isolated strip). The results have been compared with the numerical results of two recently published papers [81, [9]. Excellent agreement can be seen between the results.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:38 UTC from IEEE Xplore.  Restrictions apply.

![Normalized surface current density distribution on the ground plane for different w / h ratios.](./figures/figure_06.png)

![Effective cross section of current at high frequency where (a) w / h + 0 and (b) w / h +m.](./figures/figure_07.png)

---

<!-- Page 6 -->

FARAJI-DANA AND CHOW: CURRENT DISTRIBUTION AND AC RESISTANCE 1273

1 .oo 1

3.00 /w/t=5

\2.00

Waldow and Wolff [e]:

~ , I 0.00 1 I I I I I I I I I ~ I I , , , , , , , ) , , , , , , , , , ~ , , , , , , , I , I , I  I , , , , , , I , , ,  ! ! , I 0.00 2.00 4.00 6.00 8.00 10.00 12.00 P = (2p~afA)‘’~

Fig. 8. Comparison of the computed R,, / R d c  values (solid lines) with 181 and 191 for w / h  - 0 (isolated strip).

2.00 :I 1 .oo

2 3.00 T e

-1 I 1 I

Fig. 9. Variations of I?,/&, with P = , / w  for different w / h ratios; the ground plane is in gold and w / t  = 5.

Fig. 9 represents the variations of R, / Rdc versus P for a strip of a microstrip line with w / t = 5 ,  where w / h  is variable. The w / h  = 0.1 curve shows almost the same variations as an isolated conductor with the same aspect ratio [U]. It should be noted that the infinity limit of the w / h ratio has been generated numerically by assuming a relatively wide strip conductor located as close as numerically possible to the ground plane; therefore, it is not true infinity. It is, however, clear from extrapolation in Fig. 9 that R, at infinite w / h  ratio can asymptotically have a value twice as high as R,,, the ac resistance of the same strip isolated (i.e., w / h  = 0).

VII. AC RESISTANCE OF THE GROUND PLANE

Fig. 10 illustrates the ac resistance of the ground plane for a very wide strip at high frequency. Based on the results of the last section, we know that at high frequency and for a very wide strip ((w J h )  + CQ), the current distribution in the strip is mainly concentrated on the lower

t‘

Fig. 10. The effective cross section of the current in the strip and the ground plane.

1 .oo

I

Fig. 11. Variations of the ground plane ac resistance normalized to the strip ac resistance, R , / R , ,  with w / h .

side of the stripline close to the ground plane. On the other hand, under the same condition, the ground plane surface current will also be concentrated directly under the strip. Therefore, for a very wide strip at high frequency, as the cross section areas of the currents in Fig. 10 show, the ac resistance of the ground plane, R,, can be as high as the ac resistance of the strip, R,, alone, that is,

lim R, = R,. (14) w / h  + m

In summary, one may expect the range of R,/R, to be from zero (when the strip is narrow) to 1 (when the strip is very wide and at a relatively high frequency). To investigate the validity of the above argument, the ground plane ac resistance has been calculated for some typical dimensions of the strip, i.e., w, t, and h, at different frequencies. Fig. 11 illustrates variations of R, / R ,  with w / h  for different values of f and t. It shows that R J R ,  indeed ranges from zero to 0.84 and may reach 1, as predicted by the above argument. One can find the following curve-fitted approximation formula for the ground plane ac resistance based on its asymptotic behavior:

where W’ = w / h. The solid line in Fig. 12 compares the approximation formula with the exact calculated points. Excellent agree-

0.00 4 1 0.00 2.00 4.00 6.00 8.00 10.00 P = (2pafA)‘”

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:38 UTC from IEEE Xplore.  Restrictions apply.

![The effective cross section of the current in the strip and the ground plane.](./figures/figure_10.png)

![Comparison of the computed R,, / R d c values (solid lines) with 181 and 191 for w / h - 0 (isolated strip).](./figures/figure_08.png)

![Variations of the ground plane ac resistance normalized to the strip ac resistance, R , / R , , with w / h .](./figures/figure_11.png)

![Variations of I?,/&, with P = , / w for different w / h ratios; the ground plane is in gold and w / t = 5.](./figures/figure_09.png)

---

<!-- Page 7 -->

1274 IEEE T R A N S A ~ I O N S  ON MICROWAVE THEORY AND TECHNIQUES, VOL. 38, NO. 9, SEPTEMBER 1990

o'60 I

Fig. 12. Comparison of the approximation formula of the normalized Fig. 13. Total ac resistance of a microstrip line for different w / h ground plane ac resistance (eq. (14)) with the calculated values. ratios versus P for w / t  = 5.

L0.40 4 p'

L

0.00 0.00 2.00 4.00

ment between the compared values suggests that the approximation formula should also work well for values of t and f different from the ones examined here. Converting (15a) into a function of the normalized frequency P (given by (1211, one gets

KK

(R,/R,,) = 0.55 - - (1 - e-w'/1.2T) P. (15b)

It is seen that for a given aspect ratio of the strip and a given value of w', the ground plane loss is a linear function of P (or square root of actual frequency f). This is expected because of the skin depth on the infinite ground plane.

VIII. TOTAL AC RESISTANCE OF A MICROSTRIP: R, Since the results of our analysis are intended to be applied in the CAD programs where the ac resistance value is used directly (for example [2]), we have not converted our results to the conductor loss attenuation constant, i.e., CY,. For a microstrip line with a characteristic impedance Z,, CY, can be found by [18]

R,

CY, = -

22,

when R, is the total ac resistance of the microstrip line, that is,

R, = R,+ R,. (17)

Fig. 13 shows the variations of R,/R,, computed by (17) versus P for a microstrip line with different w / h ratios. R, /Rdc in (17) is computed by the approximation equation (15). The dashed lines represent the highfrequency asymptotic lines of the ac resistance computed by Puce1 et al. [5] and Wheeler [6] using Wheeler's incremental inductance rule. As can be seen at high values of P ,  say P > 8 - 10, the computed curves approach the asymptotic lines computed by Wheeler's incremental inductance rule. This result has also been reported by Waldow and Wolff [8]. However,

8.00 ,

Present Method Pucel's Results .w/h=ll Wheeler's Results , . . . . . . . .

6.00 -

-.\ 2

\4.00 : e L 2.00 :

0.00 1 I I I I I I , , , ~ , , I , I I , , I ~ , , , , , , , , , , , ~ 1 , , I , , , , , , , , , ,  1 ,,,,,,,,,,, 0.00 2.00 4.00 6.00 8.00 10.00 12 P = (ZpuCTfA)''" IO

since Wheeler's formula predicts a linear dependence of ac resistance on the normalized frequency P (or square root of f), it cannot express the low and intermediate frequency variations of the ac resistance. It is also clear that for large values of w / h ,  say greater than 5, Pucel's results overestimate the ac resistance of the examined microstrip line while Wheeler's results agree very well with our computed results. The reason for this, as mentioned by Denlinger [22], is that Wheeler uses a more accurate correction for strip thickness than is used in Pucel's calculations.

IX. CONCLUSIONS To calculate the strip loss in a microstrip line structure, a complicated hybrid field configuration should in principle be analyzed. However, it is possible to simplify the problem by assuming an equivalent 2-D model of the structure with no z-direction variations where the dielectric substrate is replaced by free space and the TM fields are considered in the structure only. Using this model one can conclude that:

i) The axial electric field distribution and the normalized ac resistance of the strip over a certain ground plane, R, / R d c ,  can be determined by three parameters, i.e., w / t ,  w / h ,  and P. ii) Meixner's edge condition can be verified for the transverse components of the magnetic field [12]. iii) As w / h  increases there exists a higher concentration of the current distribution on the lower side of the strip. This phenomenon determines the asymptotic behavior of ac resistance when w / h  varies. iv) This analysis of the ac resistance shows that in a microstrip line with a high value of w / h  the ac resistance of the strip (R,) can be twice as large as the ac resistance of the same strip isolated (R,J

The total resistance of a microstrip line, R,, is the sum of the resistance of the strip, R,, and that of the ground plane, R,. If only the strip resistance R, is assumed, one

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:38 UTC from IEEE Xplore.  Restrictions apply.

![Comparison of the approximation formula of the normalized ground plane ac resistance (eq. (14)) with the calculated values.](./figures/figure_12.png)

---

<!-- Page 8 -->

FARAJI-DANA AND CHOW: CURRENT DISTRIBUTION AND AC RESISTANCE 1275

may encounter an error up to 100% in the total ac resistance (normalized to R,) under a situation of a wide strip and a high operating frequency. Moreover, while R, approaches R,, for the asymptotic case of very wide strip, R, will be twice as high as Rat; therefore, the total ac resistance of the microstrip, R,, can be four times as large as the ac resistance of the same strip isolated.

APPENDIX I SEPARATION OF VARIABLES TECHNIQUE FOR THE INTERIOR REGION SOLUTION

The separation of variables technique can be used to solve (1) for Ef(x, y )  in the interior region in terms of the unknown boundary E; (k = 1,2,3). We shall apply the superposition of the boundary conditions to cast the original problem into a combination of three simpler problems. In each of these subproblems one boundary condition will remain unchanged, while the others are set to be zero. The final solution is given by

n = l

2 nrry cosh(k,,x)

+ -sin -

n = l  t ( cosh(knx:)

nrry’

m 2

Nk

r = l

where the pulse function Pi((), (6 = x or y )  is defined by

(A41 p i ( t )  = { on the ith segment elsewhere.

Nk (k = 1,2,3) are the number of segments on the sides of the strip as shown in Fig. 14. Obviously the total number of segments used in the expansions will be N, = NI + N2 + N,. Applying the point matching technique on N chosen internal points as shown in Fig. 14, one forms a set of N linear equations for (Al), i.e.,

NI E:( xm 9 Y,) = E14L,, ( xm 7 ~m ; X :  7 x:+ 1) , = 1

N2 + C E24L2r(xm, ~ m ; Y:, ~ : + 1 ) 1 = 1

N3 + 1 = 1  C E 3 4 L , r ( ~ r n , ~ r n ; ~ : , ~ : + l )

L,, = sin

n = l

n r y ,  COSh(knxXm)

n = l cosh ( k,,;)

where (x,, y,) (rn = 1,- . ., N) are the midpoints of the N sinh(kny(t - y ) ) internal subdivisions, and the L coefficients are given by sinh (knyt)

. jgf~;( y ’ )  sin ( ciyl L2,= E sin(?)

n = l sinh ( knyt) nry:+ 1 cos (F) -cos ( 7)

W ( n r  /2)

where L,, = sin n = l

f (A6) ( n r  /2) and - w/2 G x G + w/2 and 0 G y G t. Equation (All can be converted to a set of linear equations by expanding the given boundary functions in terms of the pulse basis functions and employing the point matching technique on N selected points over the cross section [23], that is,

Numerical computation of the above series has shown that all of them converge fairly rapidly. The number of required terms, when a tolerance of 10K9 is applied as the convergence criterion, varies from 7 up to 100, depending on the location of boundary point and its corresponding E:(() = E,b,,P,(() (k = 1,2,3) (A3) internal point. However an average number of 30 terms can be accepted as a measure of series convergence.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:38 UTC from IEEE Xplore.  Restrictions apply.

---

<!-- Page 9 -->

1276 IEEE T R A N S A ~ I O N S  ON MICROWAVE THEORY AND TECHNIQUES, VOL. 38, NO. 9, SEPTEMBER 1990

Fig. 14. Boundary segments and internal subdivisions used in the Fig, A line current over an infinite lossy ground ,,lane and its solution. image.

In matrix form, we have

(E:( x m  ym ) N  x 1

( [ = x  or y ) .

It is profitable at this point to mention that the total number of segments on the boundary Ns and the number of internal rectangular subdivisions N are to be adjusted according to the frequency of operation. That is, at low frequencies, when the field distribution is almost uniform inside the conductor, a small number of segments on the boundary and internal region suffice to give a good approximation of the field variations. However, at very high frequency, when a nearly exponential decay of the penetrated field is expected over a small distance 6, very fine segments are required to record this rapid change of the field. As a rule of thumb for a good convergence of the ac resistance with less than 3% error, the size of the segments should be less than the skin depth 6. For example, in a 2 pmX 10 pm strip conductor in gold ((+ = 4.1 x lo7 S/m) at 10 GHz (6 = 0.786 pm), we have used segments with a length of 0.5 pm; that is, Ns = 48 and N = 80 are the total numbers of subdivisions on the boundary and inside the strip, respectively. At very high frequency, when t >> 6, it is more efficient to use a nonuniform segmentation to reduce the size of the matrices. That is, finer subdivisions are used up to a depth of 6 inside the conductor, and more sparse segments are assumed at the central region, where there is almost no current flow. At very low frequency, the above criterion may require only one segment. However, to account for the numerical errors (in evaluating the truncated infinite series of (A6), numerical solution of (6) and (7)), it is recommended that the number of interior segments not be less than 10.

APPENDIX I1 GREEN’S FUNCTION SOLUTION OF THE EXTERIOR PROBLEM

Integral equation (3) can be used to form a matrix equation relating the axial electric field on the boundary to the interior field distribution. The unknown E4 func-

functions defined on the N internal subdivisions shown in

AY

selected boundary points, one can form a set of Ns linear equations, i.e., N

m = l

where i = 1,2; a ,  Ns and ASm is the area of the mth interior subdivision. Therefore,

(E:( xi 9 yi) )Ns x 1

= ( ~ 7 ~ ) + [ G( xi, Y,; x m  3 ym>] Ns x N ( E ~ ( x m ,  ym> ) N  x 1

(A9)

where

G( xi, Yi; x m  , Ym) = (+AS, g( xi, yi; x m ,  ym) * Obviously, for a general microstrip structure, g(xi, y,; xm, ym) is the Green’s function of an infinite line current over a two-layer lossy media. However, in our simplified model, as discussed in Section 11, it will be reduced to the Green’s function of a line current over a lossy ground plane. This problem was initially investigated by Wait [24], [25] for the general case of n-layer stratified media on the basis of Sommerfeld’s so-called problem of radio for the general 3-D case of horizontal and vertical dipoles over a lossy ground [261. According to Sommerfeld, the solution of the E,, field in the 2-D geometry shown in Fig. 15 is the combination of a primary stimulation, E;,, due to the line source plus a secondary component, E:,, due to the presence of the lossy medium, i.e., E,, = Efo + E;,.

(A10)

j w  [ g ( x , y ; x ’ , y ‘ ) = - In 2 7

The final form of Wait’s solution is given by 1261

+ krnf1( A)ePuoY cos A( x - x’) dA (All) 1

when the Hankel function representation of the primary stimulation, Efo, has been replaced by its small argument approximation, and tion can be expanded in terms of the 2-D pulse basis -2e-A~’

f 1 0 )  = ~ (A121 Fig. 14. By using the point matching technique on the Ns U0 + U 2

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:38 UTC from IEEE Xplore.  Restrictions apply.

![Boundary segments and internal subdivisions used in the solution.](./figures/figure_14.png)

---

<!-- Page 10 -->

FARAJI-DANA AND maw: CURRENT DISTRIBUTION AND AC RESISTANCE 1277

where uo = 4 -

u2 = .\/A~ + jopu . (A131 The above Green’s function for E,, can be used to find the Green’s function of Hxo, the x component of the magnetic field in region 0, using

Thus for an observation point located on the interface, i.e., y = 0, we will have

COS A( x - xr) dh . (A15) 1

-Ay‘

Further approximation can be made at this point by noting that the integral part of (A13 represents the fringing field due to the imperfect ground plane, while the first part of the equation gives the image method solution of the Green’s function. A numerical investigation of the problem has shown that the utilization of the complete equation will generate results only slightly more accurate than the image method approximation, say an increase of 4% to 6% in the ground plane ac resistance. As a result we will implement the following approximation in the computation of the surface current density on the ground plane. That is,

## REFERENCES

J. R. James, R. S. Hall, and C. Wood, Microstrip Antenna. London: Peter Peregrinus, 1981, p. 26. M. G. Stubbs, Y. L. Chow, and G. E. Howard, “Use of a spatial field technique for the analysis of active MMICs,” in Proc. 17th European Microwave Conf. (Rome, Italy), 1987. R. H. Jansen, “A novel CAD tool and concept compatible with the requirements of multilayer GaAs MMIC technology,” IEEE MTT-S Int. Microwave Symp. Dig., 1985, pp. 711-714. H. A. Wheeler, “Formulas for the skin effect,” Proc. IRE, vol. 30, pp. 412-424, Sept. 1942. R. A. Pucel, D. J. Masse, and C. P. Hartwig, “Losses in microstrip,” IEEE Trans. Microwave Theory Tech., vol. MTT-16, pp. 342-350, June 1968. H. A. Wheeler, “Transmission-line properties of a strip on a dielectric sheet on a plane,” IEEE Trans. Microwave Theory Tech.,

vol. MTT-25, pp. 631-647, Aug. 1977.

S. J. Haefner, “Alternating current resistance of rectangular conductors,” Proc. IRE, vol. 25, pp. 434-447, Apr. 1937. P. Waldow and I. Wolff, “The skin effect at high frequency,” IEEE Trans. Microwave Theory Tech., vol. MTT-33, pp. 1076-1082,

Oct. 1985.

A. C. Cangellaris, “The importance of skin effect in microstrip lines at high frequencies,” in IEEE MTT-S Int. Microwave Symp. Dig., 1988, vol. 1, pp. 197-198. E. Gaal, “Current distribution on a strip line,” Acta. Tech. (Budapest), vol. 38, pp. 387-397, 1962. W. Wiesbeck, “Berechnung und messung der stromverteilung auf ungeschirmten streifenleitungen,” Nachrichtentech. Z., vol. 25, pp.

1-6, 1972.

R. Faraji-Dana and Y. L. Chow, “The edge condition of the field and ac resistance of a rectangular strip conductor,” hoc. Inst.

Elec. Eng., vol. 137, pt. H, no. 2, pp. 133-140, Apr. 1990. E. J. Denlinger, “A frequency dependent solution for microstrip transmission lines,” IEEE Trans. Microwave Theory Tech., vol.

MTT-19, pp. 30-39, 1971.

A. R. Djordjevic, T. K. Sarkar, and S. M. Rao, “Analysis of finite conductivity cylindrical conductor excited by axially-independent TM electromagnetic field,” IEEE Trans. Microwave Theory Tech.,

vol. MTT-33, pp. 960-966, Oct. 1985.

R. Mittra and T. Itoh, “Analysis of microstrip transmission lines,” in Advances in Microwave, L. Young and H. Sobol, Eds., vol. 8. New York: Academic Press, 1974, pp. 67-141. Y. L. Chow, J. Yang, and R. Faraji-Dana, “A multi-region field formulation and analysis of a thick microstripline with conductor loss,” to be submitted for publication. S. Ramo, J. R. Whinnery, and T. VanDuzer, Fields and Waves in Communication Electronics. New York Wiley, 1984, pp. 147-149. R. E. Collin, Foundations for Microwave Engineering. New York McGraw-Hill, 1966, pp. 80 and 102. H. B. Dwight, “Skin effect in tabular and flat conductor,” AIEE Trans., vol. 37, pp. 1379-1403, June 1918. R. Mittra and S. W. Lee, Analytical Technique in the Theory of Guided Waues. R. E. Collin, Field Theory of Guided Waves. New York McGraw-Hill, 1960, pp. 10, 17-20. E. J. Denlinger, “Losses in microstrip lines,” IEEE Trans. Microwave Theory Tech., vol. MTT-28, pp. 513-522, June 1980. R. F. Harrington, Field Computation by Moment Method. New York McGraw-Hill, 1968, ch. 1. J. R. Wait, Electromagnetic Waves in Stratified Media. Pergamon Press, 1970, p. 21. J. R. Wait, “Characteristic of antenna over lossy earth,” in Antenna Theory, R. E. Collin and F. J. Zuker, Eds., part 2. New York: McGraw-Hill, 1969, p. 482. A. Sommerfeld, Partial Differential Equations in Physics. New York Academic Press, 1949, appendix vi.

New York: Macmillan, 1971, pp. 4-11.

1

Reza Faraji-Dana (S’86) received the B.A.Sc. degree from Tehran University, Tehran, Iran, in 1986 and the M.A,Sc. degree from the University of Waterloo, Waterloo, Canada, in 1989, both in electrical engineering. He is currently pursuing the Ph.D. degree at the University of Waterloo. His present area of interest is computational methods in electromagnetics, specifically the analysis of packaged microwave integrated circuits and MMIC‘s.

1

Y. Leonard Chow (S’60-M65) received the B. Eng. degree in 1960 from McGill University, Montreal, Que., Canada and the M.A.Sc. and Ph.D. degrees in 1961 and 1965 from the University of Toronto, Toronto, Ont., Canada. From 1964 to 1966, he worked for the National Radio Astronomy Observatory, Charlottesville, VA. As a consequence, in 1974 he designed the array configuration for the Very Large Antenna Array, which comprises 27 85-ft parabolic reflectors and is located in Socorro, NM. In 1966 he joined the University of Waterloo, Waterloo, Ontario, Canada, and became a Professor in the Department of Electrical and Computer Engineering. Presently his research deals with the numerical simulation of field effects. The field effects range from high-voltage dc fields to antennas and to fields of microwave integrated circuits, both linear and nonlinear. In the microwave integrated circuit area, he is a consultant to both the Communications Research Centre, Canada, and EEsof Inc. California. He is the principal author of the field-theory-based MIC package EMsim, of EEsof Inc.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:20:38 UTC from IEEE Xplore.  Restrictions apply.
