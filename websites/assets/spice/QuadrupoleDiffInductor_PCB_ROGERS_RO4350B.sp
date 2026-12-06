* Sizing-aware lumped SPICE subcircuit for QuadrupoleDiffInductor_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt QuadrupoleDiffInductor_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.0101*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {4.08075*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {0.07465n*scale_l}
L_sa _sa_sk1 _mid {1.7723n*scale_l}
R_sb_dc _mid _sb_dc {0.0101*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {4.08075*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {0.07465n*scale_l}
L_sb _sb_sk1 P2 {3.1029n*scale_l}
Cp1 P1 _mid {31.32f*scale_c}
Cp2 _mid P2 {31.32f*scale_c}
C_mid _mid GND {135.1f*scale_c}
C_p1_ox P1 GND {28.27f*scale_c}
C_p2_ox P2 GND {28.27f*scale_c}
.ends QuadrupoleDiffInductor_PCB_ROGERS_RO4350B
