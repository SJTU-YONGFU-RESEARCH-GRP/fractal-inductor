* Sizing-aware lumped SPICE subcircuit for SingleLayerSpiral_3T_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt SingleLayerSpiral_3T_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.0413*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {5.17615*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {0.25295n*scale_l}
L_sa _sa_sk1 _mid {4.8038n*scale_l}
R_sb_dc _mid _sb_dc {0.0413*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {5.17615*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {0.25295n*scale_l}
L_sb _sb_sk1 P2 {13.2093n*scale_l}
Cp1 P1 _mid {0.05f*scale_c}
Cp2 _mid P2 {0.05f*scale_c}
C_mid _mid GND {0.12f*scale_c}
C_p1_ox P1 GND {87.73f*scale_c}
C_p2_ox P2 GND {87.73f*scale_c}
.ends SingleLayerSpiral_3T_PCB_ROGERS_RO4350B
