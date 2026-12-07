* Sizing-aware lumped SPICE subcircuit for Ruthroff1to4Balun_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Ruthroff1to4Balun_GENERIC_2L_10U_1U P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {3.334*scale_r}
L_pri _pri_dc P1_N {1.9902n*scale_l}
R_sec_dc P2_P _sec_dc {20*scale_r}
L_sec _sec_dc P2_N {5.9809n*scale_l}
K_pri_sec L_pri L_sec 0.781
Cp2 P2_P P2_N {212.45f*scale_c}
Ciw_p P1_P P2_P {2621.49f*scale_c}
Ciw_n P1_N P2_N {2621.49f*scale_c}
C_p1a_ox P1_P _p1a_sub {166.64f*scale_c}
R_p1a_sub _p1a_sub GND {21.1*scale_r}
C_p1b_ox P1_N _p1b_sub {166.64f*scale_c}
R_p1b_sub _p1b_sub GND {21.1*scale_r}
C_p2a_ox P2_P _p2a_sub {83.74f*scale_c}
R_p2a_sub _p2a_sub GND {21.1*scale_r}
C_p2b_ox P2_N _p2b_sub {83.74f*scale_c}
R_p2b_sub _p2b_sub GND {21.1*scale_r}
.ends Ruthroff1to4Balun_GENERIC_2L_10U_1U
