* Sizing-aware lumped SPICE subcircuit for PlanarMarchandBalun_octagonal (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt PlanarMarchandBalun_IHP_SG13G2_THICK P_UNBAL GND P_BAL_P P_BAL_N CT_GND GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P_UNBAL _pri_dc {0.1907*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {31.7276*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0001n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.6653*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0057n*scale_l}
L_pri _pri_sk2 GND {0.1539n*scale_l}
R_sec_dc P_BAL_P _sec_dc {0.2968*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {218.208*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0001n*scale_l}
L_sec _sec_sk1 P_BAL_N {0.0511n*scale_l}
K_pri_sec L_pri L_sec 0.995
Cp1 P_UNBAL GND {0.05f*scale_c}
Cp2 P_BAL_P P_BAL_N {0.05f*scale_c}
Ciw_p P_UNBAL P_BAL_P {0.05f*scale_c}
Ciw_n GND P_BAL_N {0.05f*scale_c}
C_p1a_ox P_UNBAL _p1a_sub {229.54f*scale_c}
R_p1a_sub _p1a_sub GND {17091.7*scale_r}
C_p1b_ox GND _p1b_sub {229.54f*scale_c}
R_p1b_sub _p1b_sub GND {17091.7*scale_r}
C_p2a_ox P_BAL_P _p2a_sub {229.54f*scale_c}
R_p2a_sub _p2a_sub GND {17091.7*scale_r}
C_p2b_ox P_BAL_N _p2b_sub {229.54f*scale_c}
R_p2b_sub _p2b_sub GND {17091.7*scale_r}
.ends PlanarMarchandBalun_IHP_SG13G2_THICK
