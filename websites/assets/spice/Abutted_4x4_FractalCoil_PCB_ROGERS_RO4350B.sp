* Sizing-aware lumped SPICE subcircuit for Abutted_4x4_FractalCoil (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 16000.0x16000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_4x4_FractalCoil_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.2304*scale_r}
R_s_sk1 _s_dc _s_sk1 {1.3476*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0536n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {5.0534*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0503n*scale_l}
L_s _s_sk2 P2 {83.4249n*scale_l}
Cp P1 P2 {3530.01f*scale_c}
C_p1_ox P1 GND {1038.24f*scale_c}
C_p2_ox P2 GND {1038.24f*scale_c}
.ends Abutted_4x4_FractalCoil_PCB_ROGERS_RO4350B
