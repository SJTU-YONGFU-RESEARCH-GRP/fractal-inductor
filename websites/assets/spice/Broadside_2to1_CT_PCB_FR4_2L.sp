* Sizing-aware lumped SPICE subcircuit for Broadside_2to1_CT_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Broadside_2to1_CT_PCB_FR4_2L P1_P P1_N P2_P P2_N CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0041*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.1124*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.2854n*scale_l}
L_pri _pri_sk1 P1_N {8.2365n*scale_l}
R_sec_dc P2_P _sec_dc {0.0023*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.1124*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.1927n*scale_l}
L_sec _sec_sk1 P2_N {6.3839n*scale_l}
K_pri_sec L_pri L_sec 0.43
Cp1 P1_P P1_N {173.22f*scale_c}
Ciw_p P1_P P2_P {28.57f*scale_c}
Ciw_n P1_N P2_N {28.57f*scale_c}
C_p1a_ox P1_P GND {286.56f*scale_c}
C_p1b_ox P1_N GND {286.56f*scale_c}
C_p2a_ox P2_P GND {479.92f*scale_c}
C_p2b_ox P2_N GND {479.92f*scale_c}
.ends Broadside_2to1_CT_PCB_FR4_2L
