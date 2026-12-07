* Sizing-aware lumped SPICE subcircuit for BroadsideMeanderXfmr_octagonal (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BroadsideMeanderXfmr_IHP_SG13G2_THICK P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {13.012*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {182.066*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {96.6379n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {321.251*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {94.7154n*scale_l}
L_pri _pri_sk2 P1_N {69.2081n*scale_l}
R_sec_dc P2_P _sec_dc {1.0382*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {1.3894*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {1.555n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {36.9178*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.1475n*scale_l}
L_sec _sec_sk2 P2_N {10.3953n*scale_l}
K_pri_sec L_pri L_sec 0.441
Cp1 P1_P P1_N {24.82f*scale_c}
Cp2 P2_P P2_N {834.58f*scale_c}
Ciw_p P1_P P2_P {92.62f*scale_c}
Ciw_n P1_N P2_N {92.62f*scale_c}
C_p1a_ox P1_P _p1a_sub {342.41f*scale_c}
R_p1a_sub _p1a_sub GND {9601.3*scale_r}
C_p1b_ox P1_N _p1b_sub {342.41f*scale_c}
R_p1b_sub _p1b_sub GND {9601.3*scale_r}
C_p2a_ox P2_P _p2a_sub {368.96f*scale_c}
R_p2a_sub _p2a_sub GND {9601.3*scale_r}
C_p2b_ox P2_N _p2b_sub {368.96f*scale_c}
R_p2b_sub _p2b_sub GND {9601.3*scale_r}
.ends BroadsideMeanderXfmr_IHP_SG13G2_THICK
