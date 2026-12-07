* Sizing-aware lumped SPICE subcircuit for Broadside2TurnTransformer_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BroadsideTransformer_2T_GENERIC_2L_10U_1U P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {2.1952*scale_r}
L_pri _pri_dc P1_N {3.1805n*scale_l}
R_sec_dc P2_P _sec_dc {20*scale_r}
L_sec _sec_dc P2_N {3.9864n*scale_l}
K_pri_sec L_pri L_sec 0.885
Cp1 P1_P P1_N {177.58f*scale_c}
Ciw_p P1_P P2_P {9798.8f*scale_c}
Ciw_n P1_N P2_N {9798.8f*scale_c}
C_p1a_ox P1_P GND {1f*scale_c}
C_p1b_ox P1_N GND {1f*scale_c}
C_p2a_ox P2_P GND {1237.53f*scale_c}
C_p2b_ox P2_N GND {1237.53f*scale_c}
.ends BroadsideTransformer_2T_GENERIC_2L_10U_1U
