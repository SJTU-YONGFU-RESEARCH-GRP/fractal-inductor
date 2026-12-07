* Sizing-aware lumped SPICE subcircuit for PlanarMarchandBalun_octagonal (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt PlanarMarchandBalun_IHP_SG13G2_THICK P_UNBAL GND P_BAL_P P_BAL_N CT_GND GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P_UNBAL _pri_dc {0.8375*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {466.165*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0001n*scale_l}
L_pri _pri_sk1 GND {0.0925n*scale_l}
R_sec_dc P_BAL_P _sec_dc {1.3848*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {489.47*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {100n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {1876.36*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {100n*scale_l}
L_sec _sec_sk2 P_BAL_N {0.097n*scale_l}
K_pri_sec L_pri L_sec 0.952
Cp1 P_UNBAL GND {9.53f*scale_c}
Cp2 P_BAL_P P_BAL_N {18.06f*scale_c}
Ciw_p P_UNBAL P_BAL_P {9113.93f*scale_c}
Ciw_n GND P_BAL_N {9113.93f*scale_c}
C_p1a_ox P_UNBAL _p1a_sub {2517.28f*scale_c}
R_p1a_sub _p1a_sub GND {19790.3*scale_r}
C_p1b_ox GND _p1b_sub {2517.28f*scale_c}
R_p1b_sub _p1b_sub GND {19790.3*scale_r}
C_p2a_ox P_BAL_P _p2a_sub {2516.74f*scale_c}
R_p2a_sub _p2a_sub GND {19790.3*scale_r}
C_p2b_ox P_BAL_N _p2b_sub {2516.74f*scale_c}
R_p2b_sub _p2b_sub GND {19790.3*scale_r}
.ends PlanarMarchandBalun_IHP_SG13G2_THICK
