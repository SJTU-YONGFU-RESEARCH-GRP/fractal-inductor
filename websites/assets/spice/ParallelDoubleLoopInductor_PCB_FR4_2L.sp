* Sizing-aware lumped SPICE subcircuit for ParallelDoubleLoopInductor_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt ParallelDoubleLoopInductor_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.1855*scale_r}
R_s_sk1 _s_dc _s_sk1 {1.0851*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0432n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {4.0691*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0405n*scale_l}
L_s _s_sk2 P2 {344.251n*scale_l}
Cp P1 P2 {58852.9f*scale_c}
C_p1_ox P1 GND {17309.7f*scale_c}
C_p2_ox P2 GND {17309.7f*scale_c}
.ends ParallelDoubleLoopInductor_PCB_FR4_2L
