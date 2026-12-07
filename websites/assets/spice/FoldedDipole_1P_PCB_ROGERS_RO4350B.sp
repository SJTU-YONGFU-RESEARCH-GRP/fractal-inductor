* Sizing-aware lumped SPICE subcircuit for FoldedDipole_1P_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt FoldedDipole_1P_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.0838*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.4888*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0195n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {1.8331*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0182n*scale_l}
L_s _s_sk2 P2 {162.511n*scale_l}
Cp P1 P2 {32246.2f*scale_c}
C_p1_ox P1 GND {9484.16f*scale_c}
C_p2_ox P2 GND {9484.16f*scale_c}
.ends FoldedDipole_1P_PCB_ROGERS_RO4350B
