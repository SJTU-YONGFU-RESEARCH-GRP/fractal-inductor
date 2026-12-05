* Sizing-aware lumped SPICE subcircuit for PlanarMarchandBalun_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt PlanarMarchandBalun_PCB_FR4_2L P_UNBAL GND P_BAL_P P_BAL_N CT_GND GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P_UNBAL _pri_dc {0.0162*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.0946*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0038n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.3546*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0035n*scale_l}
L_pri _pri_sk2 GND {11.1425n*scale_l}
R_sec_dc P_BAL_P _sec_dc {0.0165*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.0965*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0038n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.3619*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0036n*scale_l}
L_sec _sec_sk2 P_BAL_N {11.1424n*scale_l}
K_pri_sec L_pri L_sec 0.408
Cp1 P_UNBAL GND {458.98f*scale_c}
Cp2 P_BAL_P P_BAL_N {468.5f*scale_c}
Ciw_p P_UNBAL P_BAL_P {197.26f*scale_c}
Ciw_n GND P_BAL_N {197.26f*scale_c}
C_p1a_ox P_UNBAL GND {134.99f*scale_c}
C_p1b_ox GND GND {134.99f*scale_c}
C_p2a_ox P_BAL_P GND {137.79f*scale_c}
C_p2b_ox P_BAL_N GND {137.79f*scale_c}
.ends PlanarMarchandBalun_PCB_FR4_2L
