* Sizing-aware lumped SPICE subcircuit for DifferentialTapTile_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DifferentialTapTile_PCB_FR4_2L P CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P _s_dc {0.0152*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.0773*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0031n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.2898*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0029n*scale_l}
L_s _s_sk2 CT {9.6163n*scale_l}
Cp P CT {375.99f*scale_c}
C_p1_ox P GND {110.58f*scale_c}
C_p2_ox CT GND {110.58f*scale_c}
.ends DifferentialTapTile_PCB_FR4_2L
