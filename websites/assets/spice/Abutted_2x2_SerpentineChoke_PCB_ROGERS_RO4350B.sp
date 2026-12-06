* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_SerpentineChoke (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 8000.0x8000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_SerpentineChoke_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.03675*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {1.6742*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {0.2053n*scale_l}
L_sa _sa_sk1 _mid {3.762n*scale_l}
R_sb_dc _mid _sb_dc {0.03675*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {1.6742*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {0.2053n*scale_l}
L_sb _sb_sk1 P2 {15.2691n*scale_l}
Cp1 P1 _mid {91.73f*scale_c}
Cp2 _mid P2 {91.73f*scale_c}
C_mid _mid GND {61.78f*scale_c}
C_p1_ox P1 GND {53.58f*scale_c}
C_p2_ox P2 GND {53.58f*scale_c}
.ends Abutted_2x2_SerpentineChoke_PCB_ROGERS_RO4350B
