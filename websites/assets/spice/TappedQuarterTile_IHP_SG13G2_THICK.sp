* Sizing-aware lumped SPICE subcircuit for TappedQuarterTile_octagonal (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt TappedQuarterTile_IHP_SG13G2_THICK CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc CT _s_dc {0.8729*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.0837*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0033n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.3141*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0031n*scale_l}
L_s _s_sk2 CT_ret {1.8778n*scale_l}
Cp CT CT_ret {36.69f*scale_c}
C_p1_ox CT _p1_sub {146.76f*scale_c}
R_p1_sub _p1_sub GND {1250*scale_r}
C_p2_ox CT_ret _p2_sub {146.76f*scale_c}
R_p2_sub _p2_sub GND {1250*scale_r}
.ends TappedQuarterTile_IHP_SG13G2_THICK
