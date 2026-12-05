* Sizing-aware lumped SPICE subcircuit for CrossoverBridgeTile (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt CrossoverBridgeTile_PCB_FR4_2L AW AE BW BE GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc AW _s_dc {0.0053*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.05*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.002n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.1171*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0012n*scale_l}
L_s _s_sk2 AE {4.4657n*scale_l}
Cp AW AE {152.41f*scale_c}
C_p1_ox AW GND {44.83f*scale_c}
C_p2_ox AE GND {44.83f*scale_c}
.ends CrossoverBridgeTile_PCB_FR4_2L
