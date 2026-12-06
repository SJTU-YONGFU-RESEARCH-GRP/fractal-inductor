* Sizing-aware lumped SPICE subcircuit for InterleavedQuarterTile_closed (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt InterleavedQuarterTile_GENERIC_2L_10U_1U PRI_N PRI_E SEC_N SEC_E GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc PRI_N _s_dc {0.1816*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.05*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.002n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.1*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.001n*scale_l}
L_s _s_sk2 PRI_E {0.1167n*scale_l}
Cp PRI_N PRI_E {1.34f*scale_c}
C_p1_ox PRI_N _p1_sub {5.35f*scale_c}
R_p1_sub _p1_sub GND {250*scale_r}
C_p2_ox PRI_E _p2_sub {5.35f*scale_c}
R_p2_sub _p2_sub GND {250*scale_r}
.ends InterleavedQuarterTile_GENERIC_2L_10U_1U
