* Sizing-aware lumped SPICE subcircuit for SymmetricHalfTurnTile_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt SymmetricHalfTurnTile_PCB_FR4_2L P GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P _s_dc {0.0128*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.0749*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.003n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.2807*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0028n*scale_l}
L_s _s_sk2 P_ret {9.3973n*scale_l}
Cp P P_ret {364.09f*scale_c}
C_p1_ox P GND {107.08f*scale_c}
C_p2_ox P_ret GND {107.08f*scale_c}
.ends SymmetricHalfTurnTile_PCB_FR4_2L
