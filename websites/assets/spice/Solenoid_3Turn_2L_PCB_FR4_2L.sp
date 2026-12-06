* Sizing-aware lumped SPICE subcircuit for Solenoid_3Turn_2L_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Solenoid_3Turn_2L_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.0371*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.1583*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0063n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.5937*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0059n*scale_l}
L_s _s_sk2 P2 {13.127n*scale_l}
Cp P1 P2 {772.82f*scale_c}
C_p1_ox P1 GND {227.3f*scale_c}
C_p2_ox P2 GND {227.3f*scale_c}
.ends Solenoid_3Turn_2L_PCB_FR4_2L
