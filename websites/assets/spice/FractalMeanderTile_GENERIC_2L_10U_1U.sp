* Sizing-aware lumped SPICE subcircuit for FractalMeanderTile_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt FractalMeanderTile_GENERIC_2L_10U_1U W E GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc W _s_dc {0.3271*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.05*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.002n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.1178*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0012n*scale_l}
L_s _s_sk2 E {0.1281n*scale_l}
Cp W E {2.4f*scale_c}
C_p1_ox W _p1_sub {9.58f*scale_c}
R_p1_sub _p1_sub GND {250*scale_r}
C_p2_ox E _p2_sub {9.58f*scale_c}
R_p2_sub _p2_sub GND {250*scale_r}
.ends FractalMeanderTile_GENERIC_2L_10U_1U
