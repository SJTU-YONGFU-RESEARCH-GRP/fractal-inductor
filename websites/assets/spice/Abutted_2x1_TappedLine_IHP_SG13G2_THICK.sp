* Sizing-aware lumped SPICE subcircuit for Abutted_2x1_TappedLine (IHP_SG13G2_THICK)
* Topology kind: tapped | Cell: 2000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x1_TappedLine_IHP_SG13G2_THICK P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.40035*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {186.701*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {5e-05n*scale_l}
R_h1_sk2 _h1_sk1 _h1_sk2 {761.681*scale_r}
L_h1_sk2 _h1_sk1 _h1_sk2 {0.0001n*scale_l}
L_h1 _h1_sk2 P2 {0.0810741n*scale_l}
R_h2_dc P2 _h2_dc {0.40035*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {186.701*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {5e-05n*scale_l}
R_h2_sk2 _h2_sk1 _h2_sk2 {761.681*scale_r}
L_h2_sk2 _h2_sk1 _h2_sk2 {0.0001n*scale_l}
L_h2 _h2_sk2 P3 {0.0810741n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P3 {0.21f*scale_c}
C_p1_ox P1 _p1_sub {48591.3f*scale_c}
R_p1_sub _p1_sub GND {16392.6*scale_r}
C_p2_ox P3 _p2_sub {48591.3f*scale_c}
R_p2_sub _p2_sub GND {16392.6*scale_r}
C_ct_ox P2 _ct_sub {24295.6f*scale_c}
R_ct_sub _ct_sub GND {16392.6*scale_r}
R_tap2 P2 P4 {0.08007*scale_r}
.ends Abutted_2x1_TappedLine_IHP_SG13G2_THICK
