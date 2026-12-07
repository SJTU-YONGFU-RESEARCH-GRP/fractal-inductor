* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_StackedSpiral (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 2000.0x2000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_StackedSpiral_GENERIC_2L_10U_1U P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {5.4281*scale_r}
L_sa _sa_dc _mid {0.1243n*scale_l}
R_sb_dc _mid _sb_dc {5.4281*scale_r}
L_sb _sb_dc P2 {30.1886n*scale_l}
Cp1 P1 _mid {587.64f*scale_c}
Cp2 _mid P2 {587.64f*scale_c}
C_mid _mid GND {310.12f*scale_c}
C_p1_ox P1 GND {0.05f*scale_c}
C_p2_ox P2 GND {0.05f*scale_c}
.ends Abutted_2x2_StackedSpiral_GENERIC_2L_10U_1U
