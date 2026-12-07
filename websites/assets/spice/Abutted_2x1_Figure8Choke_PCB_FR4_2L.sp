* Sizing-aware lumped SPICE subcircuit for Abutted_2x1_Figure8Choke (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 200000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x1_Figure8Choke_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {22.8899*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {98.4777*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {2.7055n*scale_l}
L_sa _sa_sk1 _mid {82.15n*scale_l}
R_sb_dc _mid _sb_dc {22.8899*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {98.4777*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {2.7055n*scale_l}
L_sb _sb_sk1 P2 {385.577n*scale_l}
Cp1 P1 _mid {866.15f*scale_c}
Cp2 _mid P2 {866.15f*scale_c}
C_mid _mid GND {2829.46f*scale_c}
C_p1_ox P1 GND {1545.04f*scale_c}
C_p2_ox P2 GND {1545.04f*scale_c}
.ends Abutted_2x1_Figure8Choke_PCB_FR4_2L
