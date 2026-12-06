* Sizing-aware lumped SPICE subcircuit for CoupledMeanderQuarterTile_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt CoupledMeanderQuarterTile_GENERIC_2L_10U_1U PRI_N PRI_E SEC_N SEC_E GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc PRI_N _s_dc {0.7728*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.0742*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.003n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.2782*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0028n*scale_l}
L_s _s_sk2 PRI_E {1.7196n*scale_l}
Cp PRI_N PRI_E {35.6f*scale_c}
C_p1_ox PRI_N _p1_sub {142.39f*scale_c}
R_p1_sub _p1_sub GND {250*scale_r}
C_p2_ox PRI_E _p2_sub {142.39f*scale_c}
R_p2_sub _p2_sub GND {250*scale_r}
.ends CoupledMeanderQuarterTile_GENERIC_2L_10U_1U
