* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_StackedSpiral (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 200000.0x200000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_StackedSpiral_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.0005*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {5.4292*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {3.5339n*scale_l}
L_sa _sa_sk1 _mid {10.1983n*scale_l}
R_sb_dc _mid _sb_dc {0.0005*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {5.4292*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {3.5339n*scale_l}
L_sb _sb_sk1 P2 {79.0229n*scale_l}
Cp1 P1 _mid {0.05f*scale_c}
Cp2 _mid P2 {0.05f*scale_c}
C_mid _mid GND {7999.71f*scale_c}
C_p1_ox P1 GND {374.73f*scale_c}
C_p2_ox P2 GND {374.73f*scale_c}
.ends Abutted_2x2_StackedSpiral_PCB_FR4_2L
