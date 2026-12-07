* Sizing-aware lumped SPICE subcircuit for Differential3TurnOctagonal_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Differential3TurnOctagonal_GENERIC_2L_10U_1U P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {9.17685*scale_r}
L_sa _sa_dc _mid {1.5307n*scale_l}
R_sb_dc _mid _sb_dc {9.17685*scale_r}
L_sb _sb_dc P2 {26.5431n*scale_l}
Cp1 P1 _mid {0.05f*scale_c}
Cp2 _mid P2 {0.05f*scale_c}
C_mid _mid GND {219.53f*scale_c}
C_p1_ox P1 GND {58.66f*scale_c}
C_p2_ox P2 GND {58.66f*scale_c}
.ends Differential3TurnOctagonal_GENERIC_2L_10U_1U
