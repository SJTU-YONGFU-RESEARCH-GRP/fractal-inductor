* Sizing-aware lumped SPICE subcircuit for DualBandNestedInductor_octagonal (IHP_SG13G2_THICK)
* Topology kind: tapped | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DualBandNestedInductor_IHP_SG13G2_THICK P1 P2 TAP_MID GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.38765*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {0.0369*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.00145n*scale_l}
R_h1_sk2 _h1_sk1 _h1_sk2 {0.1384*scale_r}
L_h1_sk2 _h1_sk1 _h1_sk2 {0.0014n*scale_l}
L_h1 _h1_sk2 TAP_MID {0.142111n*scale_l}
R_h2_dc TAP_MID _h2_dc {0.38765*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {0.0369*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.00145n*scale_l}
R_h2_sk2 _h2_sk1 _h2_sk2 {0.1384*scale_r}
L_h2_sk2 _h2_sk1 _h2_sk2 {0.0014n*scale_l}
L_h2 _h2_sk2 P2 {0.142111n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {4.98f*scale_c}
C_p1_ox P1 _p1_sub {19.94f*scale_c}
R_p1_sub _p1_sub GND {1250*scale_r}
C_p2_ox P2 _p2_sub {19.94f*scale_c}
R_p2_sub _p2_sub GND {1250*scale_r}
C_ct_ox TAP_MID _ct_sub {9.97f*scale_c}
R_ct_sub _ct_sub GND {1250*scale_r}
.ends DualBandNestedInductor_IHP_SG13G2_THICK
