* Sizing-aware lumped SPICE subcircuit for BroadsideDiffTransformer_CT_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BroadsideDiffTransformer_CT_GENERIC_2L_10U_1U P1_P P1_N P2_P P2_N CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.7542*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {499.983*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0002n*scale_l}
L_pri _pri_sk1 P1_N {0.0959n*scale_l}
R_sec_dc P2_P _sec_dc {1.1366*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.0086*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {28.5946n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {7.2497*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {25.8566n*scale_l}
L_sec _sec_sk2 P2_N {0.1048n*scale_l}
K_pri_sec L_pri L_sec 0.483
Cp1 P1_P P1_N {277.79f*scale_c}
Cp2 P2_P P2_N {1101.83f*scale_c}
Ciw_p P1_P P2_P {0.06f*scale_c}
Ciw_n P1_N P2_N {0.06f*scale_c}
C_p1a_ox P1_P _p1a_sub {26863.2f*scale_c}
R_p1a_sub _p1a_sub GND {19987.9*scale_r}
C_p1b_ox P1_N _p1b_sub {26863.2f*scale_c}
R_p1b_sub _p1b_sub GND {19987.9*scale_r}
C_p2a_ox P2_P _p2a_sub {26843f*scale_c}
R_p2a_sub _p2a_sub GND {19987.9*scale_r}
C_p2b_ox P2_N _p2b_sub {26843f*scale_c}
R_p2b_sub _p2b_sub GND {19987.9*scale_r}
.ends BroadsideDiffTransformer_CT_GENERIC_2L_10U_1U
