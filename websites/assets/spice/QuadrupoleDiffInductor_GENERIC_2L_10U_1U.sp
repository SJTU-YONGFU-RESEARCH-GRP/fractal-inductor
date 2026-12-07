* Sizing-aware lumped SPICE subcircuit for QuadrupoleDiffInductor_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt QuadrupoleDiffInductor_GENERIC_2L_10U_1U P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {1.7797*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {53.641*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {0.666n*scale_l}
L_sa _sa_sk1 _mid {1.3312n*scale_l}
R_sb_dc _mid _sb_dc {1.7797*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {53.641*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {0.666n*scale_l}
L_sb _sb_sk1 P2 {3.2878n*scale_l}
Cp1 P1 _mid {0.05f*scale_c}
Cp2 _mid P2 {0.05f*scale_c}
C_mid _mid GND {132.32f*scale_c}
C_p1_ox P1 GND {25.14f*scale_c}
C_p2_ox P2 GND {25.14f*scale_c}
.ends QuadrupoleDiffInductor_GENERIC_2L_10U_1U
