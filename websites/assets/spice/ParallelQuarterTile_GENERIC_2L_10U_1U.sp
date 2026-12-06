* Sizing-aware lumped SPICE subcircuit for ParallelQuarterTile_closed (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt ParallelQuarterTile_GENERIC_2L_10U_1U TOP_N TOP_E BOT_N BOT_E GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc TOP_N _s_dc {1.9562*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.1876*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0075n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.7034*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.007n*scale_l}
L_s _s_sk2 TOP_E {25.258n*scale_l}
Cp TOP_N TOP_E {86.47f*scale_c}
C_p1_ox TOP_N _p1_sub {345.89f*scale_c}
R_p1_sub _p1_sub GND {250*scale_r}
C_p2_ox TOP_E _p2_sub {345.89f*scale_c}
R_p2_sub _p2_sub GND {250*scale_r}
.ends ParallelQuarterTile_GENERIC_2L_10U_1U
