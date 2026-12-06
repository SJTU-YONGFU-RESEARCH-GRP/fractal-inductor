* Sizing-aware lumped SPICE subcircuit for StackedSeriesAidingTapped_octagonal (IHP_SG13G2_THICK)
* Topology kind: tapped | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StackedSeriesAidingTapped_IHP_SG13G2_THICK P1 P2 TAP_MID GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.46415*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {0.0444*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.00175n*scale_l}
R_h1_sk2 _h1_sk1 _h1_sk2 {0.1665*scale_r}
L_h1_sk2 _h1_sk1 _h1_sk2 {0.00165n*scale_l}
L_h1 _h1_sk2 TAP_MID {0.232037n*scale_l}
R_h2_dc TAP_MID _h2_dc {0.46415*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {0.0444*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.00175n*scale_l}
R_h2_sk2 _h2_sk1 _h2_sk2 {0.1665*scale_r}
L_h2_sk2 _h2_sk1 _h2_sk2 {0.00165n*scale_l}
L_h2 _h2_sk2 P2 {0.232037n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {5.86f*scale_c}
C_p1_ox P1 _p1_sub {23.45f*scale_c}
R_p1_sub _p1_sub GND {1250*scale_r}
C_p2_ox P2 _p2_sub {23.45f*scale_c}
R_p2_sub _p2_sub GND {1250*scale_r}
C_ct_ox TAP_MID _ct_sub {11.725f*scale_c}
R_ct_sub _ct_sub GND {1250*scale_r}
.ends StackedSeriesAidingTapped_IHP_SG13G2_THICK
