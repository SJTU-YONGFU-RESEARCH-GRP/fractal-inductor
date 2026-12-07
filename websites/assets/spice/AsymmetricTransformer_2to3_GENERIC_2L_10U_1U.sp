* Sizing-aware lumped SPICE subcircuit for AsymmetricTransformer_2to3_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt AsymmetricTransformer_2to3_GENERIC_2L_10U_1U P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {1.5096*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.5478*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.1174n*scale_l}
L_pri _pri_sk1 P1_N {2.6234n*scale_l}
R_sec_dc P2_P _sec_dc {1.6433*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.5478*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.9903n*scale_l}
L_sec _sec_sk1 P2_N {20.0813n*scale_l}
K_pri_sec L_pri L_sec 0.823
Ciw_p P1_P P2_P {113.64f*scale_c}
Ciw_n P1_N P2_N {113.64f*scale_c}
C_p1a_ox P1_P GND {476.54f*scale_c}
C_p1b_ox P1_N GND {476.54f*scale_c}
C_p2a_ox P2_P GND {354.86f*scale_c}
C_p2b_ox P2_N GND {354.86f*scale_c}
.ends AsymmetricTransformer_2to3_GENERIC_2L_10U_1U
