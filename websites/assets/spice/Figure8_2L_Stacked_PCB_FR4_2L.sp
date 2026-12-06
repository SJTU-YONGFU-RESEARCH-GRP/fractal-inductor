* Sizing-aware lumped SPICE subcircuit for Figure8_2L_Stacked_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Figure8_2L_Stacked_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.3745*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {37.4926*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {0.21455n*scale_l}
L_sa _sa_sk1 _mid {1.5052n*scale_l}
R_sb_dc _mid _sb_dc {0.3745*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {37.4926*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {0.21455n*scale_l}
L_sb _sb_sk1 P2 {8.4968n*scale_l}
Cp1 P1 _mid {351.71f*scale_c}
Cp2 _mid P2 {351.71f*scale_c}
C_mid _mid GND {765.65f*scale_c}
C_p1_ox P1 GND {14.98f*scale_c}
C_p2_ox P2 GND {14.98f*scale_c}
.ends Figure8_2L_Stacked_PCB_FR4_2L
