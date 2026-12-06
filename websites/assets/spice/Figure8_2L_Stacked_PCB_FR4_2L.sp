* Sizing-aware lumped SPICE subcircuit for Figure8_2L_Stacked_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Figure8_2L_Stacked_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.0201*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.024*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0502n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {1.5175*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0031n*scale_l}
L_s _s_sk2 P2 {1.1807n*scale_l}
Cp P1 P2 {505.13f*scale_c}
C_p1_ox P1 _p1_sub {147.44f*scale_c}
R_p1_sub _p1_sub GND {216.4*scale_r}
C_p2_ox P2 _p2_sub {147.44f*scale_c}
R_p2_sub _p2_sub GND {216.4*scale_r}
.ends Figure8_2L_Stacked_PCB_FR4_2L
