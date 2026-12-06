* Sizing-aware lumped SPICE subcircuit for ParallelQuarterTile_closed (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt ParallelQuarterTile_IHP_SG13G2_THICK TOP_N TOP_E BOT_N BOT_E GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc TOP_N _s_dc {2.2672*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.2176*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0087n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.816*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0081n*scale_l}
L_s _s_sk2 TOP_E {22.5293n*scale_l}
Cp TOP_N TOP_E {90.17f*scale_c}
C_p1_ox TOP_N _p1_sub {360.67f*scale_c}
R_p1_sub _p1_sub GND {1250*scale_r}
C_p2_ox TOP_E _p2_sub {360.67f*scale_c}
R_p2_sub _p2_sub GND {1250*scale_r}
.ends ParallelQuarterTile_IHP_SG13G2_THICK
