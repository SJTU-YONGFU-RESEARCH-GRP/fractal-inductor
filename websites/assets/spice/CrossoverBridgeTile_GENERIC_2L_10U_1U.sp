* Sizing-aware lumped SPICE subcircuit for CrossoverBridgeTile (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt CrossoverBridgeTile_GENERIC_2L_10U_1U AW AE BW BE GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc AW _s_dc {0.4017*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.05*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.002n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.1446*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0014n*scale_l}
L_s _s_sk2 AE {0.9535n*scale_l}
Cp AW AE {18.52f*scale_c}
C_p1_ox AW _p1_sub {74.1f*scale_c}
R_p1_sub _p1_sub GND {250*scale_r}
C_p2_ox AE _p2_sub {74.1f*scale_c}
R_p2_sub _p2_sub GND {250*scale_r}
.ends CrossoverBridgeTile_GENERIC_2L_10U_1U
