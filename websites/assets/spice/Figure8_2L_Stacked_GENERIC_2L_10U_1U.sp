* Sizing-aware lumped SPICE subcircuit for Figure8_2L_Stacked_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Figure8_2L_Stacked_GENERIC_2L_10U_1U P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {2.14345*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {1.0216*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {0.06265n*scale_l}
L_sa _sa_sk1 _mid {0.0918n*scale_l}
R_sb_dc _mid _sb_dc {2.14345*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {1.0216*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {0.06265n*scale_l}
L_sb _sb_sk1 P2 {0.6359n*scale_l}
Cp1 P1 _mid {0.05f*scale_c}
Cp2 _mid P2 {0.05f*scale_c}
C_mid _mid GND {1405.73f*scale_c}
C_p1_ox P1 GND {271.97f*scale_c}
C_p2_ox P2 GND {271.97f*scale_c}
.ends Figure8_2L_Stacked_GENERIC_2L_10U_1U
