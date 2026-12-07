* Sizing-aware lumped SPICE subcircuit for InterleavedDiffTransformer_CT_octagonal (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt InterleavedDiffTransformer_CT_IHP_SG13G2_THICK P1_P P1_N P2_P P2_N CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.8309*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {484.006*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0075n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {1856.95*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0204n*scale_l}
L_pri _pri_sk2 P1_N {0.1173n*scale_l}
R_sec_dc P2_P _sec_dc {1.1557*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {17.9834*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {6.9871n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {1482.51*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0002n*scale_l}
L_sec _sec_sk2 P2_N {0.137n*scale_l}
K_pri_sec L_pri L_sec 0.872
Cp1 P1_P P1_N {0.45f*scale_c}
Cp2 P2_P P2_N {0.48f*scale_c}
Ciw_p P1_P P2_P {126.7f*scale_c}
Ciw_n P1_N P2_N {126.7f*scale_c}
C_p1a_ox P1_P _p1a_sub {48928.3f*scale_c}
R_p1a_sub _p1a_sub GND {464.5*scale_r}
C_p1b_ox P1_N _p1b_sub {48928.3f*scale_c}
R_p1b_sub _p1b_sub GND {464.5*scale_r}
C_p2a_ox P2_P _p2a_sub {48920.7f*scale_c}
R_p2a_sub _p2a_sub GND {464.5*scale_r}
C_p2b_ox P2_N _p2b_sub {48920.7f*scale_c}
R_p2b_sub _p2b_sub GND {464.5*scale_r}
.ends InterleavedDiffTransformer_CT_IHP_SG13G2_THICK
