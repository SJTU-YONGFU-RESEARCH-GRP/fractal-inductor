* Sizing-aware lumped SPICE subcircuit for Trifilar3WindingTransformer_octagonal (GENERIC_2L_10U_1U)
* Topology kind: n-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Trifilar3WindingTransformer_GENERIC_2L_10U_1U P1_P P1_N P2_P P2_N P3_P P3_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_l0_dc P1_P _l0_dc {0.387733*scale_r}
R_l0_sk1 _l0_dc _l0_sk1 {0.0372333*scale_r}
L_l0_sk1 _l0_dc _l0_sk1 {0.00146667n*scale_l}
R_l0_sk2 _l0_sk1 _l0_sk2 {0.1396*scale_r}
L_l0_sk2 _l0_sk1 _l0_sk2 {0.0014n*scale_l}
L_l0 _l0_sk2 P1_N {0.8598n*scale_l}
Cp_0 P1_P P1_N {17.87f*scale_c}
C_p0a_ox P1_P _p0a_sub {71.4867f*scale_c}
R_p0a_sub _p0a_sub GND {250*scale_r}
C_p0b_ox P1_N _p0b_sub {71.4867f*scale_c}
R_p0b_sub _p0b_sub GND {250*scale_r}
R_l1_dc P2_P _l1_dc {0.387733*scale_r}
R_l1_sk1 _l1_dc _l1_sk1 {0.0372333*scale_r}
L_l1_sk1 _l1_dc _l1_sk1 {0.00146667n*scale_l}
R_l1_sk2 _l1_sk1 _l1_sk2 {0.1396*scale_r}
L_l1_sk2 _l1_sk1 _l1_sk2 {0.0014n*scale_l}
L_l1 _l1_sk2 P2_N {0.8598n*scale_l}
Cp_1 P2_P P2_N {17.87f*scale_c}
C_p1a_ox P2_P _p1a_sub {71.4867f*scale_c}
R_p1a_sub _p1a_sub GND {250*scale_r}
C_p1b_ox P2_N _p1b_sub {71.4867f*scale_c}
R_p1b_sub _p1b_sub GND {250*scale_r}
R_l2_dc P3_P _l2_dc {0.387733*scale_r}
R_l2_sk1 _l2_dc _l2_sk1 {0.0372333*scale_r}
L_l2_sk1 _l2_dc _l2_sk1 {0.00146667n*scale_l}
R_l2_sk2 _l2_sk1 _l2_sk2 {0.1396*scale_r}
L_l2_sk2 _l2_sk1 _l2_sk2 {0.0014n*scale_l}
L_l2 _l2_sk2 P3_N {0.8598n*scale_l}
Cp_2 P3_P P3_N {17.87f*scale_c}
C_p2a_ox P3_P _p2a_sub {71.4867f*scale_c}
R_p2a_sub _p2a_sub GND {250*scale_r}
C_p2b_ox P3_N _p2b_sub {71.4867f*scale_c}
R_p2b_sub _p2b_sub GND {250*scale_r}
K_0_1 L_l0 L_l1 0.592
Ciw_0_1a P1_P P2_P {3.574f*scale_c}
Ciw_0_1b P1_N P2_N {3.574f*scale_c}
K_1_2 L_l1 L_l2 0.592
Ciw_1_2a P2_P P3_P {3.574f*scale_c}
Ciw_1_2b P2_N P3_N {3.574f*scale_c}
.ends Trifilar3WindingTransformer_GENERIC_2L_10U_1U
