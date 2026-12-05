* Sizing-aware lumped SPICE subcircuit for Abutted_3x1_CoupledLine (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 300.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_3x1_CoupledLine_GENERIC_2L_10U_1U P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {0.3*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.05*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.002n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.108*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0011n*scale_l}
L_pri _pri_sk2 P3 {0.2585n*scale_l}
R_sec_dc P2 _sec_dc {0.45*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.05*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.002n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.162*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0016n*scale_l}
L_sec _sec_sk2 P4 {0.2629n*scale_l}
K_pri_sec L_pri L_sec 0.95
Cp1 P1 P3 {2.21f*scale_c}
Cp2 P2 P4 {3.32f*scale_c}
Ciw_p P1 P2 {18.59f*scale_c}
Ciw_n P3 P4 {18.59f*scale_c}
C_p1a_ox P1 _p1a_sub {8.85f*scale_c}
R_p1a_sub _p1a_sub GND {250*scale_r}
C_p1b_ox P3 _p1b_sub {8.85f*scale_c}
R_p1b_sub _p1b_sub GND {250*scale_r}
C_p2a_ox P2 _p2a_sub {13.28f*scale_c}
R_p2a_sub _p2a_sub GND {250*scale_r}
C_p2b_ox P4 _p2b_sub {13.28f*scale_c}
R_p2b_sub _p2b_sub GND {250*scale_r}
.ends Abutted_3x1_CoupledLine_GENERIC_2L_10U_1U
