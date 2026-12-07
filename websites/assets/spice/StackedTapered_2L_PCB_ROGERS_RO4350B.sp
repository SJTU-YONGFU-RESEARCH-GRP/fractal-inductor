* Sizing-aware lumped SPICE subcircuit for StackedTapered_2L_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StackedTapered_2L_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.1378*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.8053*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.032n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {3.0198*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.03n*scale_l}
L_s _s_sk2 P2 {743.677n*scale_l}
Cp P1 P2 {72090.4f*scale_c}
C_p1_ox P1 GND {21203.1f*scale_c}
C_p2_ox P2 GND {21203.1f*scale_c}
.ends StackedTapered_2L_PCB_ROGERS_RO4350B
