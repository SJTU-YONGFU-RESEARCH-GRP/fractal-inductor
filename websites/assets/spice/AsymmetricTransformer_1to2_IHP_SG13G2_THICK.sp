* Sizing-aware lumped SPICE subcircuit for AsymmetricTransformer_1to2_octagonal (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt AsymmetricTransformer_1to2_IHP_SG13G2_THICK P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {2.1203*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.7789*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0713n*scale_l}
L_pri _pri_sk1 P1_N {2.2582n*scale_l}
R_sec_dc P2_P _sec_dc {20*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.7789*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.1539n*scale_l}
L_sec _sec_sk1 P2_N {3.9096n*scale_l}
K_pri_sec L_pri L_sec 0.522
Cp2 P2_P P2_N {284.44f*scale_c}
Ciw_p P1_P P2_P {123.11f*scale_c}
Ciw_n P1_N P2_N {123.11f*scale_c}
C_p1a_ox P1_P GND {89.42f*scale_c}
C_p1b_ox P1_N GND {89.42f*scale_c}
C_p2a_ox P2_P GND {217.23f*scale_c}
C_p2b_ox P2_N GND {217.23f*scale_c}
.ends AsymmetricTransformer_1to2_IHP_SG13G2_THICK
