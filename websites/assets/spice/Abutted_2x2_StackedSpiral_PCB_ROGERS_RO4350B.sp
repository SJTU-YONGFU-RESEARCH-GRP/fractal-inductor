* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_StackedSpiral (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 8000.0x8000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_StackedSpiral_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.0734*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.4179*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0166n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {1.5672*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0156n*scale_l}
L_s _s_sk2 P2 {4.605n*scale_l}
Cp P1 P2 {1100.62f*scale_c}
C_p1_ox P1 GND {323.71f*scale_c}
C_p2_ox P2 GND {323.71f*scale_c}
.ends Abutted_2x2_StackedSpiral_PCB_ROGERS_RO4350B
