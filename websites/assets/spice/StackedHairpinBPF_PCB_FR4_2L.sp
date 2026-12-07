* Sizing-aware lumped SPICE subcircuit for StackedHairpinBPF_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StackedHairpinBPF_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {3.2077*scale_r}
L_pri _pri_dc P1_N {281.541n*scale_l}
R_sec_dc P2_P _sec_dc {0.0145*scale_r}
L_sec _sec_dc P2_N {120.314n*scale_l}
K_pri_sec L_pri L_sec 0.918
Ciw_p P1_P P2_P {1f*scale_c}
Ciw_n P1_N P2_N {1f*scale_c}
C_p1a_ox P1_P _p1a_sub {5066.63f*scale_c}
R_p1a_sub _p1a_sub GND {5.4*scale_r}
C_p1b_ox P1_N _p1b_sub {5066.63f*scale_c}
R_p1b_sub _p1b_sub GND {5.4*scale_r}
C_p2a_ox P2_P _p2a_sub {13045.2f*scale_c}
R_p2a_sub _p2a_sub GND {5.4*scale_r}
C_p2b_ox P2_N _p2b_sub {13045.2f*scale_c}
R_p2b_sub _p2b_sub GND {5.4*scale_r}
.ends StackedHairpinBPF_PCB_FR4_2L
