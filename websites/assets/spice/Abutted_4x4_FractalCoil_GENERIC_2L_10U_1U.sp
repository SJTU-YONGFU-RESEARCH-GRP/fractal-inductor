* Sizing-aware lumped SPICE subcircuit for Abutted_4x4_FractalCoil (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_4x4_FractalCoil_GENERIC_2L_10U_1U P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {13.5841*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {100*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {15.2357n*scale_l}
L_sa _sa_sk1 _mid {1.3836n*scale_l}
R_sb_dc _mid _sb_dc {13.5841*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {100*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {15.2357n*scale_l}
L_sb _sb_sk1 P2 {9.9093n*scale_l}
Cp1 P1 _mid {40.22f*scale_c}
Cp2 _mid P2 {40.22f*scale_c}
C_mid _mid GND {321.51f*scale_c}
C_p1_ox P1 GND {0.05f*scale_c}
C_p2_ox P2 GND {0.05f*scale_c}
.ends Abutted_4x4_FractalCoil_GENERIC_2L_10U_1U
