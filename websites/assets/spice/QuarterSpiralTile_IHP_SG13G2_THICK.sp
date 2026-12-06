* Sizing-aware lumped SPICE subcircuit for QuarterSpiralTile_1T_closed (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt QuarterSpiralTile_IHP_SG13G2_THICK N0 E0 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc N0 _s_dc {0.8598*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.0825*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0033n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.3095*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0031n*scale_l}
L_s _s_sk2 E0 {1.8593n*scale_l}
Cp N0 E0 {36.24f*scale_c}
C_p1_ox N0 _p1_sub {144.95f*scale_c}
R_p1_sub _p1_sub GND {1250*scale_r}
C_p2_ox E0 _p2_sub {144.95f*scale_c}
R_p2_sub _p2_sub GND {1250*scale_r}
.ends QuarterSpiralTile_IHP_SG13G2_THICK
