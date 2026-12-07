* Sizing-aware lumped SPICE subcircuit for StepDownTransformer_2to1_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StepDownTransformer_2to1_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.1054*scale_r}
L_pri _pri_dc P1_N {226.794n*scale_l}
R_sec_dc P2_P _sec_dc {0.0106*scale_r}
L_sec _sec_dc P2_N {80.6446n*scale_l}
K_pri_sec L_pri L_sec 0.449
Ciw_p P1_P P2_P {13445.6f*scale_c}
Ciw_n P1_N P2_N {13445.6f*scale_c}
C_p1a_ox P1_P _p1a_sub {6361.77f*scale_c}
R_p1a_sub _p1a_sub GND {58.8*scale_r}
C_p1b_ox P1_N _p1b_sub {6361.77f*scale_c}
R_p1b_sub _p1b_sub GND {58.8*scale_r}
C_p2a_ox P2_P _p2a_sub {1f*scale_c}
R_p2a_sub _p2a_sub GND {58.8*scale_r}
C_p2b_ox P2_N _p2b_sub {1f*scale_c}
R_p2b_sub _p2b_sub GND {58.8*scale_r}
.ends StepDownTransformer_2to1_PCB_FR4_2L
