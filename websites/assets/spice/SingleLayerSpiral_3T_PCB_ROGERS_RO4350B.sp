* Sizing-aware lumped SPICE subcircuit for SingleLayerSpiral_3T_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt SingleLayerSpiral_3T_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {10.092*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {0.5346*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {24.9973n*scale_l}
L_sa _sa_sk1 _mid {249.998n*scale_l}
R_sb_dc _mid _sb_dc {10.092*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {0.5346*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {24.9973n*scale_l}
L_sb _sb_sk1 P2 {250n*scale_l}
K_sec L_sa L_sb 0.658
Cp1 P1 _mid {0.05f*scale_c}
Cp2 _mid P2 {0.05f*scale_c}
C_mid _mid GND {1677.18f*scale_c}
C_p1_ox P1 GND {549.05f*scale_c}
C_p2_ox P2 GND {549.05f*scale_c}
.ends SingleLayerSpiral_3T_PCB_ROGERS_RO4350B
