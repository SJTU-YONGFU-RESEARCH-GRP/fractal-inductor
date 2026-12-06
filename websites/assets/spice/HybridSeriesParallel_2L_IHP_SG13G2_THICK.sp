* Sizing-aware lumped SPICE subcircuit for HybridSeriesParallel_2L_octagonal (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt HybridSeriesParallel_2L_IHP_SG13G2_THICK P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {1.2879*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.1221*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0049n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.4579*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0046n*scale_l}
L_s _s_sk2 P2 {0.1924n*scale_l}
Cp P1 P2 {8.06f*scale_c}
C_p1_ox P1 _p1_sub {32.25f*scale_c}
R_p1_sub _p1_sub GND {1250*scale_r}
C_p2_ox P2 _p2_sub {32.25f*scale_c}
R_p2_sub _p2_sub GND {1250*scale_r}
.ends HybridSeriesParallel_2L_IHP_SG13G2_THICK
