* Sizing-aware lumped SPICE subcircuit for Broadside2TurnTransformer_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BroadsideTransformer_2T_GENERIC_2L_10U_1U P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.8068*scale_r}
L_pri _pri_dc P1_N {0.0699n*scale_l}
R_sec_dc P2_P _sec_dc {1.2108*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {499.983*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0206n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {7.9571*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.6621n*scale_l}
L_sec _sec_sk2 P2_N {0.0954n*scale_l}
K_pri_sec L_pri L_sec 0.49
Cp1 P1_P P1_N {335.28f*scale_c}
Cp2 P2_P P2_N {875.32f*scale_c}
Ciw_p P1_P P2_P {0.05f*scale_c}
Ciw_n P1_N P2_N {0.05f*scale_c}
C_p1a_ox P1_P _p1a_sub {20110.8f*scale_c}
R_p1a_sub _p1a_sub GND {17659.9*scale_r}
C_p1b_ox P1_N _p1b_sub {20110.8f*scale_c}
R_p1b_sub _p1b_sub GND {17659.9*scale_r}
C_p2a_ox P2_P _p2a_sub {19450.9f*scale_c}
R_p2a_sub _p2a_sub GND {17659.9*scale_r}
C_p2b_ox P2_N _p2b_sub {19450.9f*scale_c}
R_p2b_sub _p2b_sub GND {17659.9*scale_r}
.ends BroadsideTransformer_2T_GENERIC_2L_10U_1U
