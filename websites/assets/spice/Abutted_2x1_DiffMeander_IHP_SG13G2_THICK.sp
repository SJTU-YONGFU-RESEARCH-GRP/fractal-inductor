* Sizing-aware lumped SPICE subcircuit for Abutted_2x1_DiffMeander (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 2000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x1_DiffMeander_IHP_SG13G2_THICK P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {2.0608*scale_r}
R_s_sk1 _s_dc _s_sk1 {4.7222*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0004n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {14.5414*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0008n*scale_l}
L_s _s_sk2 P2 {0.2476n*scale_l}
Cp P1 P2 {71.09f*scale_c}
C_p1_ox P1 _p1_sub {291.52f*scale_c}
R_p1_sub _p1_sub GND {1258.8*scale_r}
C_p2_ox P2 _p2_sub {291.52f*scale_c}
R_p2_sub _p2_sub GND {1258.8*scale_r}
.ends Abutted_2x1_DiffMeander_IHP_SG13G2_THICK
