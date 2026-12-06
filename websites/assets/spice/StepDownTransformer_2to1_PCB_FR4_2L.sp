* Sizing-aware lumped SPICE subcircuit for StepDownTransformer_2to1_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StepDownTransformer_2to1_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0506*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {338.036*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.1454n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {882.281*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.3801n*scale_l}
L_pri _pri_sk2 P1_N {7.4692n*scale_l}
R_sec_dc P2_P _sec_dc {0.0261*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {65.6935*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {5.4643n*scale_l}
L_sec _sec_sk1 P2_N {1.4537n*scale_l}
K_pri_sec L_pri L_sec 0.67
Cp1 P1_P P1_N {186.07f*scale_c}
Cp2 P2_P P2_N {130.88f*scale_c}
Ciw_p P1_P P2_P {0.05f*scale_c}
Ciw_n P1_N P2_N {0.05f*scale_c}
C_p1a_ox P1_P _p1a_sub {0.05f*scale_c}
R_p1a_sub _p1a_sub GND {50.2*scale_r}
C_p1b_ox P1_N _p1b_sub {0.05f*scale_c}
R_p1b_sub _p1b_sub GND {50.2*scale_r}
C_p2a_ox P2_P _p2a_sub {0.05f*scale_c}
R_p2a_sub _p2a_sub GND {50.2*scale_r}
C_p2b_ox P2_N _p2b_sub {0.05f*scale_c}
R_p2b_sub _p2b_sub GND {50.2*scale_r}
.ends StepDownTransformer_2to1_PCB_FR4_2L
