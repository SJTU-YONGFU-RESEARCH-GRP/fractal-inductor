* Sizing-aware lumped SPICE subcircuit for BroadsideDiffTransformer_CT_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BroadsideDiffTransformer_CT_GENERIC_2L_10U_1U P1_P P1_N P2_P P2_N CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.7578*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {2.9611*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0504n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.3176*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {17.6793n*scale_l}
L_pri _pri_sk2 P1_N {0.0454n*scale_l}
R_sec_dc P2_P _sec_dc {1.1479*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {499.999*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {100n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {1989.98*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {100n*scale_l}
L_sec _sec_sk2 P2_N {0.0516n*scale_l}
K_pri_sec L_pri L_sec 0.995
Cp1 P1_P P1_N {79.59f*scale_c}
Cp2 P2_P P2_N {659.59f*scale_c}
Ciw_p P1_P P2_P {1215.35f*scale_c}
Ciw_n P1_N P2_N {1215.35f*scale_c}
C_p1a_ox P1_P _p1a_sub {44445.8f*scale_c}
R_p1a_sub _p1a_sub GND {13203.2*scale_r}
C_p1b_ox P1_N _p1b_sub {44445.8f*scale_c}
R_p1b_sub _p1b_sub GND {13203.2*scale_r}
C_p2a_ox P2_P _p2a_sub {5195.83f*scale_c}
R_p2a_sub _p2a_sub GND {13203.2*scale_r}
C_p2b_ox P2_N _p2b_sub {5195.83f*scale_c}
R_p2b_sub _p2b_sub GND {13203.2*scale_r}
.ends BroadsideDiffTransformer_CT_GENERIC_2L_10U_1U
