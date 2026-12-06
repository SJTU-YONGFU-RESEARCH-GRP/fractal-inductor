* Sizing-aware lumped SPICE subcircuit for ParallelFigure8_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt ParallelFigure8_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.12*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.7011*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0279n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {2.6291*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0262n*scale_l}
L_s _s_sk2 P2 {235.604n*scale_l}
Cp P1 P2 {46206.5f*scale_c}
C_p1_ox P1 GND {13590.2f*scale_c}
C_p2_ox P2 GND {13590.2f*scale_c}
.ends ParallelFigure8_PCB_ROGERS_RO4350B
