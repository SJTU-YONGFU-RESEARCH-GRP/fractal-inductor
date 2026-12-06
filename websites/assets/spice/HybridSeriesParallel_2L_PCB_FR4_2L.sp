* Sizing-aware lumped SPICE subcircuit for HybridSeriesParallel_2L_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt HybridSeriesParallel_2L_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.0513*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.2415*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0096n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.9057*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.009n*scale_l}
L_s _s_sk2 P2 {14.7502n*scale_l}
Cp P1 P2 {1173.32f*scale_c}
C_p1_ox P1 GND {345.09f*scale_c}
C_p2_ox P2 GND {345.09f*scale_c}
.ends HybridSeriesParallel_2L_PCB_FR4_2L
