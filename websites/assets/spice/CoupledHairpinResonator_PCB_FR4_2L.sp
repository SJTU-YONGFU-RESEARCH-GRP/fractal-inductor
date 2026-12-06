* Sizing-aware lumped SPICE subcircuit for CoupledHairpinResonator_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt CoupledHairpinResonator_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.005*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {13.5212*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0001n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {4.5492*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.2648n*scale_l}
L_pri _pri_sk2 P1_N {5.7164n*scale_l}
R_sec_dc P2_P _sec_dc {0.005*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {330.488*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {100n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {2000*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {8.5799n*scale_l}
L_sec _sec_sk2 P2_N {5.7986n*scale_l}
K_pri_sec L_pri L_sec 0.042
Cp1 P1_P P1_N {48.26f*scale_c}
Cp2 P2_P P2_N {64.79f*scale_c}
Ciw_p P1_P P2_P {8.85f*scale_c}
Ciw_n P1_N P2_N {8.85f*scale_c}
C_p1a_ox P1_P _p1a_sub {0.05f*scale_c}
R_p1a_sub _p1a_sub GND {4.5*scale_r}
C_p1b_ox P1_N _p1b_sub {0.05f*scale_c}
R_p1b_sub _p1b_sub GND {4.5*scale_r}
C_p2a_ox P2_P _p2a_sub {0.05f*scale_c}
R_p2a_sub _p2a_sub GND {4.5*scale_r}
C_p2b_ox P2_N _p2b_sub {0.05f*scale_c}
R_p2b_sub _p2b_sub GND {4.5*scale_r}
.ends CoupledHairpinResonator_PCB_FR4_2L
