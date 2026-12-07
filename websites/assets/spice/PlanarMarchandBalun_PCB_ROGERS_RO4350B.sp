* Sizing-aware lumped SPICE subcircuit for PlanarMarchandBalun_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt PlanarMarchandBalun_PCB_ROGERS_RO4350B P_UNBAL GND P_BAL_P P_BAL_N CT_GND GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P_UNBAL _pri_dc {0.0493*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {48.6135*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.3823n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {166.532*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {1.3741n*scale_l}
L_pri _pri_sk2 GND {4.9185n*scale_l}
R_sec_dc P_BAL_P _sec_dc {0.0478*scale_r}
L_sec _sec_dc P_BAL_N {1.7969n*scale_l}
K_pri_sec L_pri L_sec 0.736
Cp1 P_UNBAL GND {0.05f*scale_c}
Cp2 P_BAL_P P_BAL_N {0.05f*scale_c}
Ciw_p P_UNBAL P_BAL_P {218.4f*scale_c}
Ciw_n GND P_BAL_N {218.4f*scale_c}
C_p1a_ox P_UNBAL _p1a_sub {5382.74f*scale_c}
R_p1a_sub _p1a_sub GND {16685.4*scale_r}
C_p1b_ox GND _p1b_sub {5382.74f*scale_c}
R_p1b_sub _p1b_sub GND {16685.4*scale_r}
C_p2a_ox P_BAL_P _p2a_sub {5273.13f*scale_c}
R_p2a_sub _p2a_sub GND {16685.4*scale_r}
C_p2b_ox P_BAL_N _p2b_sub {5273.13f*scale_c}
R_p2b_sub _p2b_sub GND {16685.4*scale_r}
.ends PlanarMarchandBalun_PCB_ROGERS_RO4350B
