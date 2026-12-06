* Sizing-aware lumped SPICE subcircuit for CrossCoupledQuadTile_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt CrossCoupledQuadTile_GENERIC_2L_10U_1U N0 E0 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc N0 _s_dc {0.2515*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.05*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.002n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.1*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.001n*scale_l}
L_s _s_sk2 E0 {0.1061n*scale_l}
Cp N0 E0 {1.5f*scale_c}
C_p1_ox N0 _p1_sub {5.98f*scale_c}
R_p1_sub _p1_sub GND {250*scale_r}
C_p2_ox E0 _p2_sub {5.98f*scale_c}
R_p2_sub _p2_sub GND {250*scale_r}
.ends CrossCoupledQuadTile_GENERIC_2L_10U_1U
