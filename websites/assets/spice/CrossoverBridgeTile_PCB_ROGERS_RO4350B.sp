* Sizing-aware lumped SPICE subcircuit for CrossoverBridgeTile (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt CrossoverBridgeTile_PCB_ROGERS_RO4350B AW AE BW BE GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc AW _s_dc {0.0054*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.05*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.002n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.1176*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0012n*scale_l}
L_s _s_sk2 AE {2.9657n*scale_l}
Cp AW AE {82.7f*scale_c}
C_p1_ox AW GND {24.32f*scale_c}
C_p2_ox AE GND {24.32f*scale_c}
.ends CrossoverBridgeTile_PCB_ROGERS_RO4350B
