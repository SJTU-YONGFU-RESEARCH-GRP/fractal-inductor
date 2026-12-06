* Sizing-aware lumped SPICE subcircuit for StackedQuarterTile_closed (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StackedQuarterTile_GENERIC_2L_10U_1U TOP_N TOP_E BOT_N BOT_E GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc TOP_N _s_dc {0.7816*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.075*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.003n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.2814*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0028n*scale_l}
L_s _s_sk2 TOP_E {1.8596n*scale_l}
Cp TOP_N TOP_E {36.03f*scale_c}
C_p1_ox TOP_N _p1_sub {144.12f*scale_c}
R_p1_sub _p1_sub GND {250*scale_r}
C_p2_ox TOP_E _p2_sub {144.12f*scale_c}
R_p2_sub _p2_sub GND {250*scale_r}
.ends StackedQuarterTile_GENERIC_2L_10U_1U
