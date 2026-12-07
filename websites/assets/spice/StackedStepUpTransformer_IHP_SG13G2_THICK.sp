* Sizing-aware lumped SPICE subcircuit for StackedStepUpTransformer_octagonal (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StackedStepUpTransformer_IHP_SG13G2_THICK P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.8356*scale_r}
L_pri _pri_dc P1_N {0.1246n*scale_l}
R_sec_dc P2_P _sec_dc {2.1526*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {157.829*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {55.5791n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {2000*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.7435n*scale_l}
L_sec _sec_sk2 P2_N {0.3986n*scale_l}
K_pri_sec L_pri L_sec 0.974
Cp1 P1_P P1_N {0.05f*scale_c}
Cp2 P2_P P2_N {0.06f*scale_c}
Ciw_p P1_P P2_P {127.53f*scale_c}
Ciw_n P1_N P2_N {127.53f*scale_c}
C_p1a_ox P1_P _p1a_sub {50000f*scale_c}
R_p1a_sub _p1a_sub GND {147.1*scale_r}
C_p1b_ox P1_N _p1b_sub {50000f*scale_c}
R_p1b_sub _p1b_sub GND {147.1*scale_r}
C_p2a_ox P2_P _p2a_sub {49920.3f*scale_c}
R_p2a_sub _p2a_sub GND {147.1*scale_r}
C_p2b_ox P2_N _p2b_sub {49920.3f*scale_c}
R_p2b_sub _p2b_sub GND {147.1*scale_r}
.ends StackedStepUpTransformer_IHP_SG13G2_THICK
