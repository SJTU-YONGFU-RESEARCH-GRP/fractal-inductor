* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_Spiral (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 200000.0x200000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_Spiral_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {1.7672*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {100*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {8.6255n*scale_l}
L_sa _sa_sk1 _mid {250n*scale_l}
R_sb_dc _mid _sb_dc {1.7672*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {100*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {8.6255n*scale_l}
L_sb _sb_sk1 P2 {250n*scale_l}
K_sec L_sa L_sb 0.578
Cp1 P1 _mid {287.96f*scale_c}
Cp2 _mid P2 {287.96f*scale_c}
C_mid _mid GND {1793.14f*scale_c}
C_p1_ox P1 GND {555.67f*scale_c}
C_p2_ox P2 GND {555.67f*scale_c}
.ends Abutted_2x2_Spiral_PCB_ROGERS_RO4350B
