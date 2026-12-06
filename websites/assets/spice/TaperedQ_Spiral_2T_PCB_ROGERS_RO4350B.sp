* Sizing-aware lumped SPICE subcircuit for TaperedWidthSpiral_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt TaperedQ_Spiral_2T_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.02285*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {0.5875*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {0.02945n*scale_l}
L_sa _sa_sk1 _mid {2.6097n*scale_l}
R_sb_dc _mid _sb_dc {0.02285*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {0.5875*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {0.02945n*scale_l}
L_sb _sb_sk1 P2 {2.5068n*scale_l}
Cp1 P1 _mid {94.46f*scale_c}
Cp2 _mid P2 {94.46f*scale_c}
C_mid _mid GND {157.24f*scale_c}
C_p1_ox P1 GND {0.05f*scale_c}
C_p2_ox P2 GND {0.05f*scale_c}
.ends TaperedQ_Spiral_2T_PCB_ROGERS_RO4350B
