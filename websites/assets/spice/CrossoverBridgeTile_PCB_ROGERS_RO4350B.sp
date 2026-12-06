* Sizing-aware lumped SPICE subcircuit for CrossoverBridgeTile (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt CrossoverBridgeTile_PCB_ROGERS_RO4350B AW AE BW BE GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc AW _s_dc {0.0251*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.1469*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0058n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.5508*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0055n*scale_l}
L_s _s_sk2 AE {101.75n*scale_l}
Cp AW AE {9688.22f*scale_c}
C_p1_ox AW GND {2849.48f*scale_c}
C_p2_ox AE GND {2849.48f*scale_c}
.ends CrossoverBridgeTile_PCB_ROGERS_RO4350B
