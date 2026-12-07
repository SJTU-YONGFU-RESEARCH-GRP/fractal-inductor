* Sizing-aware lumped SPICE subcircuit for PlanarMarchandBalun_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt PlanarMarchandBalun_PCB_FR4_2L P_UNBAL GND P_BAL_P P_BAL_N CT_GND GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P_UNBAL _pri_dc {1.2068*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {4.6823*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {14.0233n*scale_l}
L_pri _pri_sk1 GND {290.466n*scale_l}
R_sec_dc P_BAL_P _sec_dc {0.0191*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {4.6823*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {10.53n*scale_l}
L_sec _sec_sk1 P_BAL_N {220.6n*scale_l}
K_pri_sec L_pri L_sec 0.963
Cp1 P_UNBAL GND {1332.68f*scale_c}
Cp2 P_BAL_P P_BAL_N {1399.85f*scale_c}
Ciw_p P_UNBAL P_BAL_P {38668.4f*scale_c}
Ciw_n GND P_BAL_N {38668.4f*scale_c}
C_p1a_ox P_UNBAL GND {1146.75f*scale_c}
C_p1b_ox GND GND {1146.75f*scale_c}
C_p2a_ox P_BAL_P GND {1f*scale_c}
C_p2b_ox P_BAL_N GND {1f*scale_c}
.ends PlanarMarchandBalun_PCB_FR4_2L
