* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_TappedSpiral (IHP_SG13G2_THICK)
* Topology kind: tapped | Cell: 2000.0x2000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_TappedSpiral_IHP_SG13G2_THICK P1 P2 P3 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.8644*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {79.6212*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {5e-05n*scale_l}
R_h1_sk2 _h1_sk1 _h1_sk2 {114.294*scale_r}
L_h1_sk2 _h1_sk1 _h1_sk2 {0.0096n*scale_l}
L_h1 _h1_sk2 P3 {0.205037n*scale_l}
R_h2_dc P3 _h2_dc {0.8644*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {79.6212*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {5e-05n*scale_l}
R_h2_sk2 _h2_sk1 _h2_sk2 {114.294*scale_r}
L_h2_sk2 _h2_sk1 _h2_sk2 {0.0096n*scale_l}
L_h2 _h2_sk2 P2 {0.205037n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {6.4f*scale_c}
C_p1_ox P1 _p1_sub {50000f*scale_c}
R_p1_sub _p1_sub GND {2729.3*scale_r}
C_p2_ox P2 _p2_sub {50000f*scale_c}
R_p2_sub _p2_sub GND {2729.3*scale_r}
C_ct_ox P3 _ct_sub {25000f*scale_c}
R_ct_sub _ct_sub GND {2729.3*scale_r}
.ends Abutted_2x2_TappedSpiral_IHP_SG13G2_THICK
