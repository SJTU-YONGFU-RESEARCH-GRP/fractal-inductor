* Sizing-aware lumped SPICE subcircuit for Solenoid_3Turn_2L_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Solenoid_3Turn_2L_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.13505*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {0.8989*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {2.06525n*scale_l}
L_sa _sa_sk1 _mid {124.973n*scale_l}
R_sb_dc _mid _sb_dc {0.13505*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {0.8989*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {2.06525n*scale_l}
L_sb _sb_sk1 P2 {245.702n*scale_l}
Cp1 P1 _mid {0.05f*scale_c}
Cp2 _mid P2 {0.05f*scale_c}
C_mid _mid GND {811.74f*scale_c}
C_p1_ox P1 GND {298.6f*scale_c}
C_p2_ox P2 GND {298.6f*scale_c}
.ends Solenoid_3Turn_2L_PCB_ROGERS_RO4350B
