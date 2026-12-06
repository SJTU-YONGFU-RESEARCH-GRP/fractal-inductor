* Sizing-aware lumped SPICE subcircuit for TapJunctionTile (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt TapJunctionTile_IHP_SG13G2_THICK TAP GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc TAP _s_dc {0.8006*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.0768*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0031n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.288*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0029n*scale_l}
L_s _s_sk2 TAP_ret {1.3644n*scale_l}
Cp TAP TAP_ret {32.02f*scale_c}
C_p1_ox TAP _p1_sub {128.07f*scale_c}
R_p1_sub _p1_sub GND {1250*scale_r}
C_p2_ox TAP_ret _p2_sub {128.07f*scale_c}
R_p2_sub _p2_sub GND {1250*scale_r}
.ends TapJunctionTile_IHP_SG13G2_THICK
