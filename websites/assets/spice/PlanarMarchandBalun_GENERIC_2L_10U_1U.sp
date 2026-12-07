* Sizing-aware lumped SPICE subcircuit for PlanarMarchandBalun_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt PlanarMarchandBalun_GENERIC_2L_10U_1U P_UNBAL GND P_BAL_P P_BAL_N CT_GND GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P_UNBAL _pri_dc {0.3045*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.9168*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.2457n*scale_l}
L_pri _pri_sk1 GND {5.0243n*scale_l}
R_sec_dc P_BAL_P _sec_dc {0.4589*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.9168*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.2502n*scale_l}
L_sec _sec_sk1 P_BAL_N {5.1139n*scale_l}
K_pri_sec L_pri L_sec 0.99
Cp1 P_UNBAL GND {423.91f*scale_c}
Ciw_p P_UNBAL P_BAL_P {2154.5f*scale_c}
Ciw_n GND P_BAL_N {2154.5f*scale_c}
C_p1a_ox P_UNBAL _p1a_sub {173.47f*scale_c}
R_p1a_sub _p1a_sub GND {18.3*scale_r}
C_p1b_ox GND _p1b_sub {173.47f*scale_c}
R_p1b_sub _p1b_sub GND {18.3*scale_r}
C_p2a_ox P_BAL_P _p2a_sub {1f*scale_c}
R_p2a_sub _p2a_sub GND {18.3*scale_r}
C_p2b_ox P_BAL_N _p2b_sub {1f*scale_c}
R_p2b_sub _p2b_sub GND {18.3*scale_r}
.ends PlanarMarchandBalun_GENERIC_2L_10U_1U
