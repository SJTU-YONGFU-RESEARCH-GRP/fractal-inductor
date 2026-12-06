* Sizing-aware lumped SPICE subcircuit for DifferentialTapTile_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DifferentialTapTile_PCB_ROGERS_RO4350B P CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P _s_dc {0.0151*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.0769*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0031n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.2884*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0029n*scale_l}
L_s _s_sk2 CT {6.3071n*scale_l}
Cp P CT {202.2f*scale_c}
C_p1_ox P GND {59.47f*scale_c}
C_p2_ox CT GND {59.47f*scale_c}
.ends DifferentialTapTile_PCB_ROGERS_RO4350B
