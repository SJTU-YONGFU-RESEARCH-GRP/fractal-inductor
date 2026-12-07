* Sizing-aware lumped SPICE subcircuit for TappedQuarterTile_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt TappedQuarterTile_GENERIC_2L_10U_1U CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc CT _s_dc {0.8243*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.0789*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0031n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.296*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0029n*scale_l}
L_s _s_sk2 CT_ret {1.9605n*scale_l}
Cp CT CT_ret {37.69f*scale_c}
C_p1_ox CT _p1_sub {150.78f*scale_c}
R_p1_sub _p1_sub GND {250*scale_r}
C_p2_ox CT_ret _p2_sub {150.78f*scale_c}
R_p2_sub _p2_sub GND {250*scale_r}
.ends TappedQuarterTile_GENERIC_2L_10U_1U
