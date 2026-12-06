* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_SlowWaveCoil (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 12000.0x12000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_SlowWaveCoil_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.0516*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.2669*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0106n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {1.0008*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.01n*scale_l}
L_s _s_sk2 P2 {31.0124n*scale_l}
Cp P1 P2 {1301.09f*scale_c}
C_p1_ox P1 GND {382.67f*scale_c}
C_p2_ox P2 GND {382.67f*scale_c}
.ends Abutted_2x2_SlowWaveCoil_PCB_FR4_2L
