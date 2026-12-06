* Sizing-aware lumped SPICE subcircuit for Abutted_2x1_SymInductor (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 2000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x1_SymInductor_GENERIC_2L_10U_1U P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {1.10655*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {98.1335*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {1.6785n*scale_l}
L_sa _sa_sk1 _mid {1.8552n*scale_l}
R_sb_dc _mid _sb_dc {1.10655*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {98.1335*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {1.6785n*scale_l}
L_sb _sb_sk1 P2 {2.7957n*scale_l}
Cp1 P1 _mid {0.05f*scale_c}
Cp2 _mid P2 {0.05f*scale_c}
C_mid _mid GND {20.45f*scale_c}
C_p1_ox P1 GND {24.63f*scale_c}
C_p2_ox P2 GND {24.63f*scale_c}
.ends Abutted_2x1_SymInductor_GENERIC_2L_10U_1U
