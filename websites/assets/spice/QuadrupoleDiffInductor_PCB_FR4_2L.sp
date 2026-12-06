* Sizing-aware lumped SPICE subcircuit for QuadrupoleDiffInductor_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt QuadrupoleDiffInductor_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.0005*scale_r}
L_sa _sa_dc _mid {2.8906n*scale_l}
R_sb_dc _mid _sb_dc {0.0005*scale_r}
L_sb _sb_dc P2 {9.4307n*scale_l}
Cp1 P1 _mid {27.89f*scale_c}
Cp2 _mid P2 {27.89f*scale_c}
C_mid _mid GND {171.64f*scale_c}
C_p1_ox P1 GND {34.68f*scale_c}
C_p2_ox P2 GND {34.68f*scale_c}
.ends QuadrupoleDiffInductor_PCB_FR4_2L
