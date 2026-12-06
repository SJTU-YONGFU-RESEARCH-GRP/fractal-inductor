* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_StackedSpiral (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 200000.0x200000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_StackedSpiral_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.09765*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {0.10775*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {0.1791n*scale_l}
L_sa _sa_sk1 _mid {8.1968n*scale_l}
R_sb_dc _mid _sb_dc {0.09765*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {0.10775*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {0.1791n*scale_l}
L_sb _sb_sk1 P2 {47.27n*scale_l}
K_sec L_sa L_sb 0.337
Cp1 P1 _mid {0.05f*scale_c}
Cp2 _mid P2 {0.05f*scale_c}
C_mid _mid GND {298.86f*scale_c}
C_p1_ox P1 GND {140.82f*scale_c}
C_p2_ox P2 GND {140.82f*scale_c}
.ends Abutted_2x2_StackedSpiral_PCB_ROGERS_RO4350B
