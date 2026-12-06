* Sizing-aware lumped SPICE subcircuit for StackedSeriesAidingTapped_octagonal (IHP_SG13G2_THICK)
* Topology kind: tapped | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StackedSeriesAidingTapped_IHP_SG13G2_THICK P1 P2 TAP_MID GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {2.20265*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {0.21145*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.0084n*scale_l}
R_h1_sk2 _h1_sk1 _h1_sk2 {0.79285*scale_r}
L_h1_sk2 _h1_sk1 _h1_sk2 {0.0079n*scale_l}
L_h1 _h1_sk2 TAP_MID {12.4944n*scale_l}
R_h2_dc TAP_MID _h2_dc {2.20265*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {0.21145*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.0084n*scale_l}
R_h2_sk2 _h2_sk1 _h2_sk2 {0.79285*scale_r}
L_h2_sk2 _h2_sk1 _h2_sk2 {0.0079n*scale_l}
L_h2 _h2_sk2 P2 {12.4944n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {175.12f*scale_c}
C_p1_ox P1 _p1_sub {700.47f*scale_c}
R_p1_sub _p1_sub GND {1250*scale_r}
C_p2_ox P2 _p2_sub {700.47f*scale_c}
R_p2_sub _p2_sub GND {1250*scale_r}
C_ct_ox TAP_MID _ct_sub {350.235f*scale_c}
R_ct_sub _ct_sub GND {1250*scale_r}
.ends StackedSeriesAidingTapped_IHP_SG13G2_THICK
