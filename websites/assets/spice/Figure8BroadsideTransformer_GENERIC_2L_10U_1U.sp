* Sizing-aware lumped SPICE subcircuit for Figure8BroadsideTransformer_manhattan (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Figure8BroadsideTransformer_GENERIC_2L_10U_1U P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.9701*scale_r}
L_pri _pri_dc P1_N {0.0123n*scale_l}
R_sec_dc P2_P _sec_dc {1.3453*scale_r}
L_sec _sec_dc P2_N {0.0212n*scale_l}
K_pri_sec L_pri L_sec 0.266
Cp1 P1_P P1_N {1744.09f*scale_c}
Cp2 P2_P P2_N {103.77f*scale_c}
Ciw_p P1_P P2_P {931.29f*scale_c}
Ciw_n P1_N P2_N {931.29f*scale_c}
C_p1a_ox P1_P _p1a_sub {25716.9f*scale_c}
R_p1a_sub _p1a_sub GND {6*scale_r}
C_p1b_ox P1_N _p1b_sub {25716.9f*scale_c}
R_p1b_sub _p1b_sub GND {6*scale_r}
C_p2a_ox P2_P _p2a_sub {2687.51f*scale_c}
R_p2a_sub _p2a_sub GND {6*scale_r}
C_p2b_ox P2_N _p2b_sub {2687.51f*scale_c}
R_p2b_sub _p2b_sub GND {6*scale_r}
.ends Figure8BroadsideTransformer_GENERIC_2L_10U_1U
