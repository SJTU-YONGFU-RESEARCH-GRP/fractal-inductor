* Sizing-aware lumped SPICE subcircuit for TwinLoopTile_fwd (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt TwinLoopTile_PCB_ROGERS_RO4350B P GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P _s_dc {0.0841*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.4912*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0195n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {1.8421*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0183n*scale_l}
L_s _s_sk2 P_ret {240.35n*scale_l}
Cp P P_ret {32403.7f*scale_c}
C_p1_ox P GND {9530.49f*scale_c}
C_p2_ox P_ret GND {9530.49f*scale_c}
.ends TwinLoopTile_PCB_ROGERS_RO4350B
