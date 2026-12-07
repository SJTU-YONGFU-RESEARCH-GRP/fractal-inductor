* Sizing-aware lumped SPICE subcircuit for CoupledHairpinResonator_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt CoupledHairpinResonator_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0539*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {3.5603*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {2.7214n*scale_l}
L_pri _pri_sk1 P1_N {159.302n*scale_l}
R_sec_dc P2_P _sec_dc {0.0549*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {71.8569*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {100n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {71.8367*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {100n*scale_l}
L_sec _sec_sk2 P2_N {60.3551n*scale_l}
K_pri_sec L_pri L_sec 0.208
Cp1 P1_P P1_N {321.01f*scale_c}
Cp2 P2_P P2_N {1264.35f*scale_c}
Ciw_p P1_P P2_P {528.08f*scale_c}
Ciw_n P1_N P2_N {528.08f*scale_c}
C_p1a_ox P1_P _p1a_sub {10996.9f*scale_c}
R_p1a_sub _p1a_sub GND {19995*scale_r}
C_p1b_ox P1_N _p1b_sub {10996.9f*scale_c}
R_p1b_sub _p1b_sub GND {19995*scale_r}
C_p2a_ox P2_P _p2a_sub {11020.2f*scale_c}
R_p2a_sub _p2a_sub GND {19995*scale_r}
C_p2b_ox P2_N _p2b_sub {11020.2f*scale_c}
R_p2b_sub _p2b_sub GND {19995*scale_r}
.ends CoupledHairpinResonator_PCB_FR4_2L
