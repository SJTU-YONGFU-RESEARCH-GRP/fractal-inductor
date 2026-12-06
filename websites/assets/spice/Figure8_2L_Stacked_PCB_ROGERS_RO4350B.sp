* Sizing-aware lumped SPICE subcircuit for Figure8_2L_Stacked_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Figure8_2L_Stacked_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.02635*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {2.866*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {0.04335n*scale_l}
L_sa _sa_sk1 _mid {2.2282n*scale_l}
R_sb_dc _mid _sb_dc {0.02635*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {2.866*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {0.04335n*scale_l}
L_sb _sb_sk1 P2 {2.545n*scale_l}
K_sec L_sa L_sb 0.494
Cp1 P1 _mid {74.49f*scale_c}
Cp2 _mid P2 {74.49f*scale_c}
C_mid _mid GND {537.01f*scale_c}
C_p1_ox P1 GND {0.05f*scale_c}
C_p2_ox P2 GND {0.05f*scale_c}
.ends Figure8_2L_Stacked_PCB_ROGERS_RO4350B
