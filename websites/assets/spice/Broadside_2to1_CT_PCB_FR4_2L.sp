* Sizing-aware lumped SPICE subcircuit for Broadside_2to1_CT_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Broadside_2to1_CT_PCB_FR4_2L P1_P P1_N P2_P P2_N CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0513*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {499.993*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.2285n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {1999.99*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.9135n*scale_l}
L_pri _pri_sk2 P1_N {6.5966n*scale_l}
R_sec_dc P2_P _sec_dc {0.0288*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.0001*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {99.9998n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {62.9141*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {5.7163n*scale_l}
L_sec _sec_sk2 P2_N {1.3247n*scale_l}
K_pri_sec L_pri L_sec 0.739
Cp1 P1_P P1_N {217.59f*scale_c}
Cp2 P2_P P2_N {128.2f*scale_c}
Ciw_p P1_P P2_P {0.05f*scale_c}
Ciw_n P1_N P2_N {0.05f*scale_c}
C_p1a_ox P1_P _p1a_sub {0.05f*scale_c}
R_p1a_sub _p1a_sub GND {39.5*scale_r}
C_p1b_ox P1_N _p1b_sub {0.05f*scale_c}
R_p1b_sub _p1b_sub GND {39.5*scale_r}
C_p2a_ox P2_P _p2a_sub {0.05f*scale_c}
R_p2a_sub _p2a_sub GND {39.5*scale_r}
C_p2b_ox P2_N _p2b_sub {0.05f*scale_c}
R_p2b_sub _p2b_sub GND {39.5*scale_r}
.ends Broadside_2to1_CT_PCB_FR4_2L
