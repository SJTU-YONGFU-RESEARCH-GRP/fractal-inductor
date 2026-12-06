* Sizing-aware lumped SPICE subcircuit for Figure8_2L_Stacked_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Figure8_2L_Stacked_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.0397*scale_r}
R_s_sk1 _s_dc _s_sk1 {25.4656*scale_r}
L_s_sk1 _s_dc _s_sk1 {93.2312n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {25.1285*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {92.0123n*scale_l}
L_s _s_sk2 P2 {20.4936n*scale_l}
Cp P1 P2 {0.05f*scale_c}
C_p1_ox P1 _p1_sub {480.53f*scale_c}
R_p1_sub _p1_sub GND {8221.7*scale_r}
C_p2_ox P2 _p2_sub {480.53f*scale_c}
R_p2_sub _p2_sub GND {8221.7*scale_r}
.ends Figure8_2L_Stacked_PCB_ROGERS_RO4350B
