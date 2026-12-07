* Sizing-aware lumped SPICE subcircuit for PlanarMarchandBalun_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt PlanarMarchandBalun_PCB_FR4_2L P_UNBAL GND P_BAL_P P_BAL_N CT_GND GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P_UNBAL _pri_dc {0.3221*scale_r}
L_pri _pri_dc GND {140.837n*scale_l}
R_sec_dc P_BAL_P _sec_dc {0.0191*scale_r}
L_sec _sec_dc P_BAL_N {640.782n*scale_l}
K_pri_sec L_pri L_sec 0.977
Cp1 P_UNBAL GND {214.62f*scale_c}
Cp2 P_BAL_P P_BAL_N {440.26f*scale_c}
Ciw_p P_UNBAL P_BAL_P {1f*scale_c}
Ciw_n GND P_BAL_N {1f*scale_c}
C_p1a_ox P_UNBAL _p1a_sub {43.79f*scale_c}
R_p1a_sub _p1a_sub GND {134.6*scale_r}
C_p1b_ox GND _p1b_sub {43.79f*scale_c}
R_p1b_sub _p1b_sub GND {134.6*scale_r}
C_p2a_ox P_BAL_P _p2a_sub {104.1f*scale_c}
R_p2a_sub _p2a_sub GND {134.6*scale_r}
C_p2b_ox P_BAL_N _p2b_sub {104.1f*scale_c}
R_p2b_sub _p2b_sub GND {134.6*scale_r}
.ends PlanarMarchandBalun_PCB_FR4_2L
