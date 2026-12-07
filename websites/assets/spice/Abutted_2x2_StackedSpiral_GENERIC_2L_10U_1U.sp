* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_StackedSpiral (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 2000.0x2000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_StackedSpiral_GENERIC_2L_10U_1U P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.9447*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {2.113*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {0.06955n*scale_l}
L_sa _sa_sk1 _mid {1.8648n*scale_l}
R_sb_dc _mid _sb_dc {0.9447*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {2.113*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {0.06955n*scale_l}
L_sb _sb_sk1 P2 {0.2112n*scale_l}
Cp1 P1 _mid {22.51f*scale_c}
Cp2 _mid P2 {22.51f*scale_c}
C_mid _mid GND {38.07f*scale_c}
C_p1_ox P1 GND {37.9f*scale_c}
C_p2_ox P2 GND {37.9f*scale_c}
.ends Abutted_2x2_StackedSpiral_GENERIC_2L_10U_1U
