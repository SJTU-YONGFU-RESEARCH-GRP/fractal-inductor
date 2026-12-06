* Sizing-aware lumped SPICE subcircuit for Solenoid_3Turn_2L_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Solenoid_3Turn_2L_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.00075*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {0.01545*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {0.6028n*scale_l}
L_sa _sa_sk1 _mid {2.7111n*scale_l}
R_sb_dc _mid _sb_dc {0.00075*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {0.01545*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {0.6028n*scale_l}
L_sb _sb_sk1 P2 {11.3536n*scale_l}
Cp1 P1 _mid {30.64f*scale_c}
Cp2 _mid P2 {30.64f*scale_c}
C_mid _mid GND {42.67f*scale_c}
C_p1_ox P1 GND {16.51f*scale_c}
C_p2_ox P2 GND {16.51f*scale_c}
.ends Solenoid_3Turn_2L_PCB_FR4_2L
