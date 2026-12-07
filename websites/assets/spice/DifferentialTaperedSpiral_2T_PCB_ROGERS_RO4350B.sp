* Sizing-aware lumped SPICE subcircuit for DifferentialTaperedSpiral_2T_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DifferentialTaperedSpiral_2T_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.1816*scale_r}
R_s_sk1 _s_dc _s_sk1 {1.061*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0422n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {3.9788*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0396n*scale_l}
L_s _s_sk2 P2 {1097.61n*scale_l}
Cp P1 P2 {74840f*scale_c}
C_p1_ox P1 GND {22011.8f*scale_c}
C_p2_ox P2 GND {22011.8f*scale_c}
.ends DifferentialTaperedSpiral_2T_PCB_ROGERS_RO4350B
