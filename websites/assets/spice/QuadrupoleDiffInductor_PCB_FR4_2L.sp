* Sizing-aware lumped SPICE subcircuit for QuadrupoleDiffInductor_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt QuadrupoleDiffInductor_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.0005*scale_r}
L_sa _sa_dc _mid {2.9108n*scale_l}
R_sb_dc _mid _sb_dc {0.0005*scale_r}
L_sb _sb_dc P2 {9.4105n*scale_l}
Cp1 P1 _mid {27.57f*scale_c}
Cp2 _mid P2 {27.57f*scale_c}
C_mid _mid GND {185.85f*scale_c}
C_p1_ox P1 GND {34.84f*scale_c}
C_p2_ox P2 GND {34.84f*scale_c}
.ends QuadrupoleDiffInductor_PCB_FR4_2L
