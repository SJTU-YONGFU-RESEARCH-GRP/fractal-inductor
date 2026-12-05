* Sizing-aware lumped SPICE subcircuit for PlanarMarchandBalun_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt PlanarMarchandBalun_GENERIC_2L_10U_1U P_UNBAL GND P_BAL_P P_BAL_N CT_GND GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P_UNBAL _pri_dc {0.3304*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.05*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.002n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.1189*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0012n*scale_l}
L_pri _pri_sk2 GND {0.178n*scale_l}
R_sec_dc P_BAL_P _sec_dc {0.5046*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.05*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.002n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.1817*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0018n*scale_l}
L_sec _sec_sk2 P_BAL_N {0.1822n*scale_l}
K_pri_sec L_pri L_sec 0.889
Cp1 P_UNBAL GND {2.42f*scale_c}
Cp2 P_BAL_P P_BAL_N {3.7f*scale_c}
Ciw_p P_UNBAL P_BAL_P {20.37f*scale_c}
Ciw_n GND P_BAL_N {20.37f*scale_c}
C_p1a_ox P_UNBAL _p1a_sub {9.7f*scale_c}
R_p1a_sub _p1a_sub GND {250*scale_r}
C_p1b_ox GND _p1b_sub {9.7f*scale_c}
R_p1b_sub _p1b_sub GND {250*scale_r}
C_p2a_ox P_BAL_P _p2a_sub {14.81f*scale_c}
R_p2a_sub _p2a_sub GND {250*scale_r}
C_p2b_ox P_BAL_N _p2b_sub {14.81f*scale_c}
R_p2b_sub _p2b_sub GND {250*scale_r}
.ends PlanarMarchandBalun_GENERIC_2L_10U_1U
