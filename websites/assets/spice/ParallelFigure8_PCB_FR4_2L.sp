* Sizing-aware lumped SPICE subcircuit for ParallelFigure8_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt ParallelFigure8_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.1085*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.6322*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0252n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {2.3708*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0236n*scale_l}
L_s _s_sk2 P2 {222.132n*scale_l}
Cp P1 P2 {45688.3f*scale_c}
C_p1_ox P1 GND {13437.7f*scale_c}
C_p2_ox P2 GND {13437.7f*scale_c}
.ends ParallelFigure8_PCB_FR4_2L
