* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_ParallelSpiral (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 8000.0x8000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_ParallelSpiral_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.0819*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.4203*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0167n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {1.5761*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0157n*scale_l}
L_s _s_sk2 P2 {20.3939n*scale_l}
Cp P1 P2 {1107.14f*scale_c}
C_p1_ox P1 GND {325.63f*scale_c}
C_p2_ox P2 GND {325.63f*scale_c}
.ends Abutted_2x2_ParallelSpiral_PCB_ROGERS_RO4350B
