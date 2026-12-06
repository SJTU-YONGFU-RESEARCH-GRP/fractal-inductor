* Sizing-aware lumped SPICE subcircuit for ParallelQuarterTile_closed (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt ParallelQuarterTile_PCB_ROGERS_RO4350B TOP_N TOP_E BOT_N BOT_E GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc TOP_N _s_dc {0.0976*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.5707*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0227n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {2.1401*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0213n*scale_l}
L_s _s_sk2 TOP_E {2288.3n*scale_l}
Cp TOP_N TOP_E {37633.7f*scale_c}
C_p1_ox TOP_N GND {11068.7f*scale_c}
C_p2_ox TOP_E GND {11068.7f*scale_c}
.ends ParallelQuarterTile_PCB_ROGERS_RO4350B
