* Sizing-aware lumped SPICE subcircuit for DiffStackedInductor_octagonal (IHP_SG13G2_THICK)
* Topology kind: tapped | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DiffStackedInductor_IHP_SG13G2_THICK P1 P2 CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {1.0739*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {37.5642*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {5e-05n*scale_l}
R_h1_sk2 _h1_sk1 _h1_sk2 {205.386*scale_r}
L_h1_sk2 _h1_sk1 _h1_sk2 {5e-05n*scale_l}
L_h1 _h1_sk2 CT {0.141074n*scale_l}
R_h2_dc CT _h2_dc {1.0739*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {37.5642*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {5e-05n*scale_l}
R_h2_sk2 _h2_sk1 _h2_sk2 {205.386*scale_r}
L_h2_sk2 _h2_sk1 _h2_sk2 {5e-05n*scale_l}
L_h2 _h2_sk2 P2 {0.141074n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {5.42f*scale_c}
C_p1_ox P1 _p1_sub {49999.8f*scale_c}
R_p1_sub _p1_sub GND {16953.1*scale_r}
C_p2_ox P2 _p2_sub {49999.8f*scale_c}
R_p2_sub _p2_sub GND {16953.1*scale_r}
C_ct_ox CT _ct_sub {24999.9f*scale_c}
R_ct_sub _ct_sub GND {16953.1*scale_r}
.ends DiffStackedInductor_IHP_SG13G2_THICK
