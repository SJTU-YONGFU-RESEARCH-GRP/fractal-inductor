* Sizing-aware lumped SPICE subcircuit for ParallelFigure8_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt ParallelFigure8_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.0249*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.1221*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0049n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.4578*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0046n*scale_l}
L_s _s_sk2 P2 {7.6595n*scale_l}
Cp P1 P2 {593.71f*scale_c}
C_p1_ox P1 GND {174.62f*scale_c}
C_p2_ox P2 GND {174.62f*scale_c}
.ends ParallelFigure8_PCB_FR4_2L
