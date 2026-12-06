* Sizing-aware lumped SPICE subcircuit for QuadrupoleDiffInductor_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt QuadrupoleDiffInductor_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.00865*scale_r}
L_sa _sa_dc _mid {1.3981n*scale_l}
R_sb_dc _mid _sb_dc {0.00865*scale_r}
L_sb _sb_dc P2 {6.5456n*scale_l}
Cp1 P1 _mid {0.05f*scale_c}
Cp2 _mid P2 {0.05f*scale_c}
C_mid _mid GND {48.47f*scale_c}
C_p1_ox P1 GND {0.05f*scale_c}
C_p2_ox P2 GND {0.05f*scale_c}
.ends QuadrupoleDiffInductor_PCB_ROGERS_RO4350B
