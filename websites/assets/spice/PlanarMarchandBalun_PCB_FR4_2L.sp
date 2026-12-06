* Sizing-aware lumped SPICE subcircuit for PlanarMarchandBalun_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt PlanarMarchandBalun_PCB_FR4_2L P_UNBAL GND P_BAL_P P_BAL_N CT_GND GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P_UNBAL _pri_dc {0.0032*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.1279*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.5065n*scale_l}
L_pri _pri_sk1 GND {11.6443n*scale_l}
R_sec_dc P_BAL_P _sec_dc {0.4541*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.1279*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.515n*scale_l}
L_sec _sec_sk1 P_BAL_N {11.8125n*scale_l}
K_pri_sec L_pri L_sec 0.601
Cp1 P_UNBAL GND {184.53f*scale_c}
Cp2 P_BAL_P P_BAL_N {326.6f*scale_c}
Ciw_p P_UNBAL P_BAL_P {1f*scale_c}
Ciw_n GND P_BAL_N {1f*scale_c}
C_p1a_ox P_UNBAL GND {52.09f*scale_c}
C_p1b_ox GND GND {52.09f*scale_c}
C_p2a_ox P_BAL_P GND {247.49f*scale_c}
C_p2b_ox P_BAL_N GND {247.49f*scale_c}
.ends PlanarMarchandBalun_PCB_FR4_2L
