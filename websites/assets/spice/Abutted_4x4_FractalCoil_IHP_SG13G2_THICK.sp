* Sizing-aware lumped SPICE subcircuit for Abutted_4x4_FractalCoil (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 400.0x400.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_4x4_FractalCoil_IHP_SG13G2_THICK P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {49.9999*scale_r}
R_s_sk1 _s_dc _s_sk1 {499.986*scale_r}
L_s_sk1 _s_dc _s_sk1 {99.9999n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {1998.39*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {100n*scale_l}
L_s _s_sk2 P2 {500n*scale_l}
Cp P1 P2 {468.13f*scale_c}
C_p1_ox P1 _p1_sub {0.09f*scale_c}
R_p1_sub _p1_sub GND {131.7*scale_r}
C_p2_ox P2 _p2_sub {0.09f*scale_c}
R_p2_sub _p2_sub GND {131.7*scale_r}
.ends Abutted_4x4_FractalCoil_IHP_SG13G2_THICK
