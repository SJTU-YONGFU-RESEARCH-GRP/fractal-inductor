<!-- Page 1 -->

IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 51, NO. 6, JUNE 2003 1763

# Parameters Extraction and Modeling for Planar Spiral Inductor on Si–SiO2 Substrates by DDM for Conformal Modules

Ji-Xiang Zhao and Jun-Fa Mao, Senior Member, IEEE

Abstract—In this paper, the domain decomposition method (DDM) for conformal modules is used to get simple analytic expressions for parameters of planar spiral inductors on Si–SiO2 substrates. The conductor and substrate losses are considered in the expressions. The quality factor of the spiral inductor is computed with a transmission-line mode and compared with previously published experimental results, showing that DDM model is accurate and efficient for modeling an on-chip spiral inductor on Si–SiO2 substrates.

of

Index Terms—Conformal module, domain decomposition method (DDM), planar spiral inductors, quality factor.

I. INTRODUCTION M ONOLITHIC inductors, especially in the form of spirals, have gained much application in the design of integrated RF transmitters and receivers. For this reason, the analysis and optimization of such structures have been of great importance. Considerable research work has been done over the past several years [1]–[4]. These methods are based on numerical techniques, empirical formulate, and physical models. However, the electrical parameters of spiral inductors in these methods lack a simple and accurate formula. This is a major impediment in using these methods for quick design and optimization of spiral inductors. In this paper, the domain decomposition method (DDM) for conformal modules is used to get simple analytic expressions for parameters of planar spiral inductors on Si–SiO

substrates. The DDM for conformal modules can avoid complex conformal mapping. It transforms directly a planar spiral to an elongated rectangular strip. As a result, the complex problem of computing the parameters of planar spiral inductors is transformed to computing the parameters of the simple rectangular strip. By using the DDM for conformal modules, the expressions of a quality factor for a plane spiral inductor are obtained. The computed results from the expressions are compared with previously published experimental results and good agreement is achieved.

Manuscript received October 23, 2002; revised January 21, 2003. This work was supported by the National Science Foundation for Outstanding Youth of China under Grant 60025103, by the National High Technology Research and Development Program of China under Grant 2002AA1Z1520, and by the Shanghai AM Foundation under Grant 0110. The authors are with the Department of Electronic Engineering, Shanghai Jiao Tong University, Shanghai 200030, China (e-mail: jixiang_zhao@yahoo.com; jfmao@sjtu.edu.cn). Digital Object Identifier 10.1109/TMTT.2003.812581

0018-9480/03$17.00 © 2003 IEEE

II. IMPEDANCE AND QUALITY FACTOR WITH DDM

The concept of the conformal module of a quadrilateral is introduced first. Let

denote a quadrilateral consisting of a Jordan domain

and four specified points

,

,

, and

on boundary

. The conformal module

denotes a rectangle of the form

is defined as follows. Suppose

, and then

is conformally equivalent to the rectangular quadrilateral

is the unique value of

for which

. By this, we mean that, for

, and for this value only, there exits a unique conformal map

, which takes the four points

, respectively, onto the four vertices 0, 1,

,

,

, and

[5], [6]. Now consider the plane spiral inductors on a lossy Si substrate with a thin SiO

, and

of

dielectric film between the signal conductor and Si substrate, as shown in Fig. 1(a) and (b). Both the SiO

film and Si substrate are uniform and infinite in the horizontal plan. The structure parameters of the spiral inductor are width

. The thickness of SiO

, spacing width

, thickness

, and the total length

, respectively. The signal conductor is considered as a quadrilateral

and Si is

and

and is divided into

, as described in Fig. 1(a) and (b). The crosscuts of subdivisions for the decomposition are chosen such as that in [5]. According to the DDM, the total conformal module of

domains

,

is approximated by

(1)

denote the trapezium and half- circular annulus sub-domain in Fig. 1(a) and (b), respectively (see Fig. 2). The conformal

Let

and

are then expressed as follows [5], [7]:

and

for

(2)

(3)

Subdivisions

in Fig. 1(a) are symmetrical trapeziums, which can be divided into two equal quadrilaterals like

–

in Fig. 2. Thus, by substituting the geometrical size of each subdivision in Fig. 1(a) into (2) and using (1), we get the approximated total module of the square spiral inductor, which is

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:23:57 UTC from IEEE Xplore.  Restrictions apply.

---

<!-- Page 2 -->

1764 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 51, NO. 6, JUNE 2003

(a) (b)

(c)

(a)

(b)

Fig. 2. (a) Trapezium sub-domain. (b) Half-circular annulus sub-domain.

(4)

(5)

Similar for the circular spiral inductor, we have

(6)

is the outer dimension, and

is the turns of the inductor,

where

is the inner dimension. The error of

is [6]

(7)

By the DDM, the spiral inductors in Fig. 1(a) and (b) are now transformed to the microstrip structure in Fig. 1(c). According to the method that conformal mapping extracts parameters [8], we can determine that the stripline length is

and the stripline width is

, and

. In the entire process, the parameters

,

keep constant and we assume

,

, and

, we may consider the microstrip line is infinitely long. From [9], the series impedance per unit length of the microstrip is given by

. Since

(8)

where

is the microstrip conductor conductivity,

,

, and

is the skin depth in the lossy silicon substrate given by

(9)

where

is the conductivity of the silicon substrate. The characteristic impedance

of the equivalent microstrip line can be expressed from [10]

(10)

where

(11)

Fig. 1. On-chip inductor and its transformation by the DDM for conformal modules. (a) Square spiral inductor on Si–SiO

substrate. (b) Circular spiral inductor on Si–SiO

substrate. (c) Microstrip structure obtained from (a) and (b) by DDM for conformal modules.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:23:57 UTC from IEEE Xplore.  Restrictions apply.

![On-chip inductor and its transformation by the DDM for conformal modules. (a) Square spiral inductor on Si–SiO](./figures/figure_01.png)

![(a) Trapezium sub-domain. (b) Half-circular annulus sub-domain.](./figures/figure_02.png)

---

<!-- Page 3 -->

ZHAO AND MAO: PARAMETERS EXTRACTION AND MODELING FOR PLANAR SPIRAL INDUCTOR ON Si–SiO

Fig. 3. Transmission-line model.

where the superscript “

”denotes effective values that take into account fringing and a mixed dielectric as follows:

(12)

(13)

for

(14)

for

is the equivalent width of the metal strip with a finite thickness, whose expression can be obtained from [11], [12] as

for

for

(15)

By using the transmission-line model depicted in Fig. 3, the shunt admittance per unit length can be obtained by

(16)

The admittance matrix of the two-port network in Fig. 3 is

(17)

The quality factor of the spiral inductors is then obtained as follows:

(18)

III. RESULTS AND DISCUSSION

The validity and accuracy of the DDM for parameters extraction of a spiral inductor are evaluated trough two examples by comparison with the experimental results. For a square spiral aluminum inductor with

m, and spacing between spires

turns, width

m, outer dimension

SUBSTRATES 1765

Fig. 4. Quality factor of the square inductor with difference metal thickness versus frequency.

m, the spiral metal of three thickness values

m are fabricated on a silicon substrate with resistivity

m. The thickness of the SiO

cm and thickness

m. The number of sub-domain of decomposition in the DDM is

film is

. The quality factor of the square spiral inductor with the three metal thickness values as a function of frequency is shown in Fig. 4 and compared with the experiment results in [2]. It is observed that there are approximately 10% deviations between the

’s peak value of the DDM model and measurement. The average relative error is 1.9%, 3.4%, and 3.8% for

m, respectively. As a second example, a circular spiral aluminum inductor on an Si–SiO

and

m CMOS three-metal-layer technology is considered. The inductors’ geometrical characteristics are illuminated in the caption of Table I. The resistivity of the substrate is

substrate with a conventional 0.6-

cm. The computed results from (18) are shown in Table I and are compared with the experiment results in [13]. The computed quality factor matches the experimental results with an average relative error of 4%, 2.8%, and 5.1%, respectively. The reason of the error includes: 1) the conformal mapping method is limited merely to quasi-static field analysis; 2) the equivalent transmission line in Fig. 1(c) is treated as of infinite length; and 3) the error of the DDM itself. According to (7), the maximum difference between the accurate total module of the square inductor and that from the DDM is

(19)

which means

, and will leads to a relative error less than 0.01% for the quality factor. This is to say that the DDM contributes very little to the computation error of the quality factor. The main error source should be the quasi-static approximation. It is obvious from (19) that, in order to reduce the error of the DDM, all subdivisions of a domain should be as large as possible as long as the module of each subdivision can be computed easily. For the example, for a square spiral inductor, the

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:23:57 UTC from IEEE Xplore.  Restrictions apply.

![Transmission-line model.](./figures/figure_03.png)

![Quality factor of the square inductor with difference metal thickness versus frequency.](./figures/figure_04.png)

---

<!-- Page 4 -->

1766 IEEE TRANSACTIONS ON MICROWAVE THEORY AND TECHNIQUES, VOL. 51, NO. 6, JUNE 2003

TABLE I MEASURED AND SIMULATED RESULTS FOR THE CIRCULAR INDUCTOR

:

m,

m,

m,

;

:

:

m,

m,

m,

.

decomposition in Fig. 1(a) in which the crosscuts are set at every corner of the spiral is the best one. More subdivisions will have no help for improving the accuracy of the DDM. The situation of the circular spiral inductor is the same.

IV. CONCLUSION

Based on the DDM for computing conformal modules, a novel transmission-line model is derived for spiral inductors on multilayer substrate. The complicated computation of mutual parameters is avoided with the DDM. The model accuracy is analyzed, showing that the error due to the DDM is very little and can be neglected. This model can be extended to an arbitrary spiral inductor as long as one can solve for the conformal module of each subdivision in the decomposition of the inductor. Due to that, closed-form expressions are available for the quality factor, and the transmission-line model is expected to be efficient for analysis and optimization of RF circuits.

REFERENCES

[1] W. C. Tang and Y. L. Chow, “Inductance formula of a square spiral inductor on grounded substrate by duality and synthetic asymptote,” in IEEE MTT-S Int. Microwave Symp. Dig., 2002, pp. 2069–2072. [2] C. P. Yue and S. S. Wong, “Physical modeling of spiral inductors on silicon,” IEEE Trans. Electron Devices, vol. 47, pp. 560–568, Mar. 2000. [3] P. Pieters et al., “Accurate modeling of high-Q spiral inductors in thin film multiplayer technology for wireless telecommunication applications,” IEEE Trans. Microwave Theory Tech., vol. 49, pp. 589–599, Apr. 2001. [4] A. M. Niknejad and R. G. Meyer, “Analysis of eddy-current losses over conductive substrates with applications to monolithic inductors and transformers,” IEEE Trans. Microwave Theory Tech., vol. 49, pp. 166–176, Jan. 2001. [5] N. Papamichael and N. S. Stylianopoulos, “On the theory and application of a domain decomposition method for computing conformal modules,” J. Comput. Appl. Math., vol. 50, pp. 33–50, 1994. [6] , “The asymptotic behavior of conformal modules of quadrilaterals with applications to the estimation of resistance values,” Constr. Approx., vol. 15, pp. 109–134, 1999. [7] F. Bowman, Introduction to Elliptic Functions. London, U.K.: English Univ. Press, 1953. [8] L. H. Howell and L. N. Trefethen, “A modified Schwarz–Christoffel transformation for elongated regions,” SIAM J. Sci. Stat. Comput., vol. 11, no. 5, pp. 928–949, Sept. 1990. [9] H. Ymeri et al., “Accurate analytic expressions for frequency-dependent inductance and resistance of single on-chip interconnects on conductive silicon substrate,” Phys. Lett. A, vol. 293, pp. 195–198, 2002.

m,

m,

m,

;

[10] H. Hasegawa, M. Furukawa, and H. Yanai, “Properties of microstrip line on Si–SiO

system,” IEEE Trans. Microwave Theory Tech., vol. MTT-19, pp. 869–881, Nov. 1971. [11] H. A. Wheeler, “Transmission-line properties of strip on a dielectric sheet on a plane,” IEEE Trans. Microwave Theory Tech., vol. MTT-25, pp. 631–647, Aug. 1977. [12] K. C. Gupta, R. Garg, and I. J. Bahl, Microstrip Lines and Slot-Lines, 2nd ed. Dedham, MA: Artech House, 1996. [13] J. Aguilera, J. de Nó, A. García-Alonso, F. Oehler, H. Hein, and J. Sauerer. A guide for on-chip inductor design in a conventional CMOS process for RF applications. [Online]. Available: http:// www. amwireless. com/archives 2001/v13n10 /v13n10 pg56.pdf

Ji-Xiang Zhao received the B.S. degree in physics from Lan Zhou University, Lanzhou, Gansu, China, in 1988, the M.S. degree in microwave engineering from the University of Electronic Science and Technology of China, Chengdu, Sichuan, China, 1994, and is currently working toward the Ph.D. degree in electronic engineering at the Shanghai Jiao Tong University, Shanghai, China. In 1988, he joined the faculty of Taiyuan University of Technology, Taiyuan, Shanxi, China, where he is currently an Associate Professor. His research is concerned with high-frequency characterization of integrated circuit devices and interconnects.

Jun-Fa Mao (M’92–SM’98) was born in 1965. He received the B.S. degree in nuclear radiation physics from the University of Science and Technology of National Defense, Changsha, China, in 1985, the M.S. degree in experimental nuclear physics from the Shanghai Institute of Nuclear Research, Academic Sinica, Shanghai, China, 1988, and the Ph.D. degree in electronic engineering from Shanghai Jiao Tong University, Shanghai, China, in 1992. Since 1992, he has been a Faculty Member with the Department of Electronic Engineering, Shanghai Jiao Tong University. He is currently a Professor and the Associated Dean of the School of Electronic Information and Electrical Engineering, Shanghai Jiao Tong University. From May 1994 to May 1995, he was a Visiting Scholar with the Chinese University of Hong Kong. From September 1995 to August 1996, he was a Post-Doctoral Researcher with the University of California at Berkeley. His research interests include the signal integrity of high-speed integrated circuits and microwave circuits on silicon substrates. He has authored or coauthored over 60 journal papers and coauthored a book. Dr. Mao is a Cheung Kong Scholar of Ministry of Education.

Authorized licensed use limited to: Shanghai Jiaotong University. Downloaded on December 07,2026 at 05:23:57 UTC from IEEE Xplore.  Restrictions apply.
