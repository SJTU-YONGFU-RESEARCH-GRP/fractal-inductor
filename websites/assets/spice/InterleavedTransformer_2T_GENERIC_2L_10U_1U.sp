* Sizing-aware lumped SPICE subcircuit for InterleavedTransformer_2T_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt InterleavedTransformer_2T_GENERIC_2L_10U_1U P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {2.5239*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.1219*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.228n*scale_l}
L_pri _pri_sk1 P1_N {4.8386n*scale_l}
R_sec_dc P2_P _sec_dc {1.0366*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.1219*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.2375n*scale_l}
L_sec _sec_sk1 P2_N {5.0289n*scale_l}
K_pri_sec L_pri L_sec 0.882
Cp1 P1_P P1_N {64.77f*scale_c}
Cp2 P2_P P2_N {154.6f*scale_c}
Ciw_p P1_P P2_P {1f*scale_c}
Ciw_n P1_N P2_N {1f*scale_c}
C_p1a_ox P1_P GND {44.25f*scale_c}
C_p1b_ox P1_N GND {44.25f*scale_c}
C_p2a_ox P2_P GND {39.15f*scale_c}
C_p2b_ox P2_N GND {39.15f*scale_c}
.ends InterleavedTransformer_2T_GENERIC_2L_10U_1U
