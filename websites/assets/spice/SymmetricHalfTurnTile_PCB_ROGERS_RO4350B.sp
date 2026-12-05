* Sizing-aware lumped SPICE subcircuit for SymmetricHalfTurnTile_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt SymmetricHalfTurnTile_PCB_ROGERS_RO4350B P GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P _s_dc {0.0127*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.0743*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.003n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.2788*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0028n*scale_l}
L_s _s_sk2 P_ret {6.1525n*scale_l}
Cp P P_ret {195.44f*scale_c}
C_p1_ox P GND {57.48f*scale_c}
C_p2_ox P_ret GND {57.48f*scale_c}
.ends SymmetricHalfTurnTile_PCB_ROGERS_RO4350B
