* Sizing-aware lumped SPICE subcircuit for BranchLine90Coupler_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BranchLine90Coupler_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1_P _sa_dc {0.0196*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {6.34725*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {0.03565n*scale_l}
L_sa _sa_sk1 _mid {2.4789n*scale_l}
R_sb_dc _mid _sb_dc {0.0196*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {6.34725*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {0.03565n*scale_l}
L_sb _sb_sk1 P1_N {0.0867n*scale_l}
K_sec L_sa L_sb 0.312
Cp1 P1_P _mid {0.05f*scale_c}
Cp2 _mid P1_N {0.05f*scale_c}
C_mid _mid GND {140.05f*scale_c}
C_p1_ox P1_P GND {15.37f*scale_c}
C_p2_ox P1_N GND {15.37f*scale_c}
.ends BranchLine90Coupler_PCB_ROGERS_RO4350B
