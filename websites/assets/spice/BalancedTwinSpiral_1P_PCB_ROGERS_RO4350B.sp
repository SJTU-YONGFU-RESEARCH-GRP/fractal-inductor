* Sizing-aware lumped SPICE subcircuit for BalancedTwinSpiral_1P_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BalancedTwinSpiral_1P_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.6087*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {2.18765*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {22.4179n*scale_l}
L_sa _sa_sk1 _mid {161.957n*scale_l}
R_sb_dc _mid _sb_dc {0.6087*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {2.18765*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {22.4179n*scale_l}
L_sb _sb_sk1 P2 {250n*scale_l}
K_sec L_sa L_sb 0.581
Cp1 P1 _mid {0.05f*scale_c}
Cp2 _mid P2 {0.05f*scale_c}
C_mid _mid GND {1417.72f*scale_c}
C_p1_ox P1 GND {1197.3f*scale_c}
C_p2_ox P2 GND {1197.3f*scale_c}
.ends BalancedTwinSpiral_1P_PCB_ROGERS_RO4350B
