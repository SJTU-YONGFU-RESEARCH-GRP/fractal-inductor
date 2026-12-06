* Sizing-aware lumped SPICE subcircuit for TopMetalTransformer_octagonal (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt TopMetalTransformer_IHP_SG13G2_THICK P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.3161*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.5175*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0257n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.9803*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0112n*scale_l}
L_pri _pri_sk2 P1_N {0.1214n*scale_l}
R_sec_dc P2_P _sec_dc {0.3245*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {31.6572*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0001n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {2.8292*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.1753n*scale_l}
L_sec _sec_sk2 P2_N {0.0832n*scale_l}
K_pri_sec L_pri L_sec 0.596
Cp1 P1_P P1_N {8.21f*scale_c}
Cp2 P2_P P2_N {8.23f*scale_c}
Ciw_p P1_P P2_P {0.05f*scale_c}
Ciw_n P1_N P2_N {0.05f*scale_c}
C_p1a_ox P1_P _p1a_sub {0.05f*scale_c}
R_p1a_sub _p1a_sub GND {53.5*scale_r}
C_p1b_ox P1_N _p1b_sub {0.05f*scale_c}
R_p1b_sub _p1b_sub GND {53.5*scale_r}
C_p2a_ox P2_P _p2a_sub {0.05f*scale_c}
R_p2a_sub _p2a_sub GND {53.5*scale_r}
C_p2b_ox P2_N _p2b_sub {0.05f*scale_c}
R_p2b_sub _p2b_sub GND {53.5*scale_r}
.ends TopMetalTransformer_IHP_SG13G2_THICK
