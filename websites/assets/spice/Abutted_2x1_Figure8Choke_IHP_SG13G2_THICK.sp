* Sizing-aware lumped SPICE subcircuit for Abutted_2x1_Figure8Choke (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 2000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x1_Figure8Choke_IHP_SG13G2_THICK P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {2.0247*scale_r}
R_s_sk1 _s_dc _s_sk1 {5.1564*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0004n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {13.862*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0009n*scale_l}
L_s _s_sk2 P2 {0.1543n*scale_l}
Cp P1 P2 {76.13f*scale_c}
C_p1_ox P1 _p1_sub {310.69f*scale_c}
R_p1_sub _p1_sub GND {1255.8*scale_r}
C_p2_ox P2 _p2_sub {310.69f*scale_c}
R_p2_sub _p2_sub GND {1255.8*scale_r}
.ends Abutted_2x1_Figure8Choke_IHP_SG13G2_THICK
