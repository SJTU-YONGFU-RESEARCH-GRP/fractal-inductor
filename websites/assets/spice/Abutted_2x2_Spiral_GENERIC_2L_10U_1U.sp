* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_Spiral (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 2000.0x2000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_Spiral_GENERIC_2L_10U_1U P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {1.4989*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {100*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {2.75335n*scale_l}
L_sa _sa_sk1 _mid {1.8304n*scale_l}
R_sb_dc _mid _sb_dc {1.4989*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {100*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {2.75335n*scale_l}
L_sb _sb_sk1 P2 {5.8913n*scale_l}
Cp1 P1 _mid {6.32f*scale_c}
Cp2 _mid P2 {6.32f*scale_c}
C_mid _mid GND {94.74f*scale_c}
C_p1_ox P1 GND {25.51f*scale_c}
C_p2_ox P2 GND {25.51f*scale_c}
.ends Abutted_2x2_Spiral_GENERIC_2L_10U_1U
