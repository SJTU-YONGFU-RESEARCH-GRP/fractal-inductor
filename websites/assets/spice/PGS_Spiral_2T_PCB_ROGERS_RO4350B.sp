* Sizing-aware lumped SPICE subcircuit for PGS_Spiral_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: tapped | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt PGS_Spiral_2T_PCB_ROGERS_RO4350B P1 P2 SHIELD GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.0065*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {12.2341*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.24345n*scale_l}
L_h1 _h1_sk1 SHIELD {2.45348n*scale_l}
R_h2_dc SHIELD _h2_dc {0.0065*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {12.2341*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.24345n*scale_l}
L_h2 _h2_sk1 P2 {2.45348n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {29.71f*scale_c}
C_p1_ox P1 GND {47.17f*scale_c}
C_p2_ox P2 GND {47.17f*scale_c}
C_ct_ox SHIELD GND {23.585f*scale_c}
.ends PGS_Spiral_2T_PCB_ROGERS_RO4350B
