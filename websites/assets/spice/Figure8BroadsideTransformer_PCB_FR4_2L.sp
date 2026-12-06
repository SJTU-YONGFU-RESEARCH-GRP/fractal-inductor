* Sizing-aware lumped SPICE subcircuit for Figure8BroadsideTransformer_manhattan (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Figure8BroadsideTransformer_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0048*scale_r}
L_pri _pri_dc P1_N {9.2682n*scale_l}
R_sec_dc P2_P _sec_dc {2.6057*scale_r}
L_sec _sec_dc P2_N {7.8457n*scale_l}
K_pri_sec L_pri L_sec 0.2
Cp1 P1_P P1_N {264.63f*scale_c}
Cp2 P2_P P2_N {374.41f*scale_c}
Ciw_p P1_P P2_P {232.06f*scale_c}
Ciw_n P1_N P2_N {232.06f*scale_c}
C_p1a_ox P1_P _p1a_sub {130.93f*scale_c}
R_p1a_sub _p1a_sub GND {213.9*scale_r}
C_p1b_ox P1_N _p1b_sub {130.93f*scale_c}
R_p1b_sub _p1b_sub GND {213.9*scale_r}
C_p2a_ox P2_P _p2a_sub {50000f*scale_c}
R_p2a_sub _p2a_sub GND {213.9*scale_r}
C_p2b_ox P2_N _p2b_sub {50000f*scale_c}
R_p2b_sub _p2b_sub GND {213.9*scale_r}
.ends Figure8BroadsideTransformer_PCB_FR4_2L
