* Sizing-aware lumped SPICE subcircuit for StackedStepUpTransformer_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StackedStepUpTransformer_GENERIC_2L_10U_1U P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.7596*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {392.915*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0001n*scale_l}
L_pri _pri_sk1 P1_N {0.1122n*scale_l}
R_sec_dc P2_P _sec_dc {1.8525*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {32.9379*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {1.2648n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {58.1433*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {40.1931n*scale_l}
L_sec _sec_sk2 P2_N {0.3591n*scale_l}
K_pri_sec L_pri L_sec 0.683
Cp1 P1_P P1_N {0.05f*scale_c}
Cp2 P2_P P2_N {0.05f*scale_c}
Ciw_p P1_P P2_P {91.74f*scale_c}
Ciw_n P1_N P2_N {91.74f*scale_c}
C_p1a_ox P1_P _p1a_sub {31960.9f*scale_c}
R_p1a_sub _p1a_sub GND {90.3*scale_r}
C_p1b_ox P1_N _p1b_sub {31960.9f*scale_c}
R_p1b_sub _p1b_sub GND {90.3*scale_r}
C_p2a_ox P2_P _p2a_sub {31797.2f*scale_c}
R_p2a_sub _p2a_sub GND {90.3*scale_r}
C_p2b_ox P2_N _p2b_sub {31797.2f*scale_c}
R_p2b_sub _p2b_sub GND {90.3*scale_r}
.ends StackedStepUpTransformer_GENERIC_2L_10U_1U
