* Sizing-aware lumped SPICE subcircuit for TwinLoopTile_fwd (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt TwinLoopTile_PCB_ROGERS_RO4350B P GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P _s_dc {0.0171*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.0881*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0035n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.3302*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0033n*scale_l}
L_s _s_sk2 P_ret {5.3252n*scale_l}
Cp P P_ret {232.36f*scale_c}
C_p1_ox P GND {68.34f*scale_c}
C_p2_ox P_ret GND {68.34f*scale_c}
.ends TwinLoopTile_PCB_ROGERS_RO4350B
