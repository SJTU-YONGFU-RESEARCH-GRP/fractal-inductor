* Sizing-aware lumped SPICE subcircuit for PlanarMarchandBalun_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt PlanarMarchandBalun_PCB_ROGERS_RO4350B P_UNBAL GND P_BAL_P P_BAL_N CT_GND GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P_UNBAL _pri_dc {0.0161*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.094*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0037n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.3526*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0035n*scale_l}
L_pri _pri_sk2 GND {7.308n*scale_l}
R_sec_dc P_BAL_P _sec_dc {0.0164*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.096*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0038n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.3601*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0036n*scale_l}
L_sec _sec_sk2 P_BAL_N {7.308n*scale_l}
K_pri_sec L_pri L_sec 0.417
Cp1 P_UNBAL GND {246.67f*scale_c}
Cp2 P_BAL_P P_BAL_N {251.98f*scale_c}
Ciw_p P_UNBAL P_BAL_P {108.57f*scale_c}
Ciw_n GND P_BAL_N {108.57f*scale_c}
C_p1a_ox P_UNBAL GND {72.55f*scale_c}
C_p1b_ox GND GND {72.55f*scale_c}
C_p2a_ox P_BAL_P GND {74.11f*scale_c}
C_p2b_ox P_BAL_N GND {74.11f*scale_c}
.ends PlanarMarchandBalun_PCB_ROGERS_RO4350B
