* Sizing-aware lumped SPICE subcircuit for TappedQuarterTile_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt TappedQuarterTile_PCB_FR4_2L CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc CT _s_dc {0.0495*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.2883*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0115n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {1.081*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0108n*scale_l}
L_s _s_sk2 CT_ret {200.333n*scale_l}
Cp CT CT_ret {15630.2f*scale_c}
C_p1_ox CT GND {4597.11f*scale_c}
C_p2_ox CT_ret GND {4597.11f*scale_c}
.ends TappedQuarterTile_PCB_FR4_2L
