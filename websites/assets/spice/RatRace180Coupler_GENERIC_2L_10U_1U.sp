* Sizing-aware lumped SPICE subcircuit for RatRace180Coupler_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt RatRace180Coupler_GENERIC_2L_10U_1U P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.1168*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.1145*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0034n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {888.093*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0478n*scale_l}
L_pri _pri_sk2 P1_N {0.0101n*scale_l}
R_sec_dc P2_P _sec_dc {0.1753*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.0166*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {9.8296n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {6.2592*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.172n*scale_l}
L_sec _sec_sk2 P2_N {0.0103n*scale_l}
K_pri_sec L_pri L_sec 0.092
Cp1 P1_P P1_N {0.28f*scale_c}
Cp2 P2_P P2_N {0.28f*scale_c}
Ciw_p P1_P P2_P {3.25f*scale_c}
Ciw_n P1_N P2_N {3.25f*scale_c}
C_p1a_ox P1_P _p1a_sub {4003.44f*scale_c}
R_p1a_sub _p1a_sub GND {1318.9*scale_r}
C_p1b_ox P1_N _p1b_sub {4003.44f*scale_c}
R_p1b_sub _p1b_sub GND {1318.9*scale_r}
C_p2a_ox P2_P _p2a_sub {4005.18f*scale_c}
R_p2a_sub _p2a_sub GND {1318.9*scale_r}
C_p2b_ox P2_N _p2b_sub {4005.18f*scale_c}
R_p2b_sub _p2b_sub GND {1318.9*scale_r}
.ends RatRace180Coupler_GENERIC_2L_10U_1U
