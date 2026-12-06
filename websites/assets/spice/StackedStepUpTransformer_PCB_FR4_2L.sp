* Sizing-aware lumped SPICE subcircuit for StackedStepUpTransformer_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StackedStepUpTransformer_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0031*scale_r}
L_pri _pri_dc P1_N {9.721n*scale_l}
R_sec_dc P2_P _sec_dc {8.4757*scale_r}
L_sec _sec_dc P2_N {13.8245n*scale_l}
K_pri_sec L_pri L_sec 0.55
Cp1 P1_P P1_N {212.64f*scale_c}
Cp2 P2_P P2_N {517.79f*scale_c}
Ciw_p P1_P P2_P {1f*scale_c}
Ciw_n P1_N P2_N {1f*scale_c}
C_p1a_ox P1_P _p1a_sub {1f*scale_c}
R_p1a_sub _p1a_sub GND {1.9*scale_r}
C_p1b_ox P1_N _p1b_sub {1f*scale_c}
R_p1b_sub _p1b_sub GND {1.9*scale_r}
C_p2a_ox P2_P _p2a_sub {1.01f*scale_c}
R_p2a_sub _p2a_sub GND {1.9*scale_r}
C_p2b_ox P2_N _p2b_sub {1.01f*scale_c}
R_p2b_sub _p2b_sub GND {1.9*scale_r}
.ends StackedStepUpTransformer_PCB_FR4_2L
