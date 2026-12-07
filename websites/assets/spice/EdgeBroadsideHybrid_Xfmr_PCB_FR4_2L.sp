* Sizing-aware lumped SPICE subcircuit for EdgeBroadsideHybrid_Xfmr_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt EdgeBroadsideHybrid_Xfmr_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.3369*scale_r}
L_pri _pri_dc P1_N {139.842n*scale_l}
R_sec_dc P2_P _sec_dc {0.0368*scale_r}
L_sec _sec_dc P2_N {656.924n*scale_l}
K_pri_sec L_pri L_sec 0.982
Cp1 P1_P P1_N {294.53f*scale_c}
Cp2 P2_P P2_N {401.53f*scale_c}
Ciw_p P1_P P2_P {4.23f*scale_c}
Ciw_n P1_N P2_N {4.23f*scale_c}
C_p1a_ox P1_P _p1a_sub {326.36f*scale_c}
R_p1a_sub _p1a_sub GND {262.2*scale_r}
C_p1b_ox P1_N _p1b_sub {326.36f*scale_c}
R_p1b_sub _p1b_sub GND {262.2*scale_r}
C_p2a_ox P2_P _p2a_sub {16.92f*scale_c}
R_p2a_sub _p2a_sub GND {262.2*scale_r}
C_p2b_ox P2_N _p2b_sub {16.92f*scale_c}
R_p2b_sub _p2b_sub GND {262.2*scale_r}
.ends EdgeBroadsideHybrid_Xfmr_PCB_FR4_2L
