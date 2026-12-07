* Sizing-aware lumped SPICE subcircuit for CompactCoplanarBalun_octagonal (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt CompactCoplanarBalun_IHP_SG13G2_THICK P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {1.042*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.1*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.004n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.3751*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0037n*scale_l}
L_pri _pri_sk2 P1_N {1.5804n*scale_l}
R_sec_dc P2_P _sec_dc {1.1413*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.1095*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0044n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.4105*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0041n*scale_l}
L_sec _sec_sk2 P2_N {1.7166n*scale_l}
K_pri_sec L_pri L_sec 0.471
Cp1 P1_P P1_N {43.85f*scale_c}
Cp2 P2_P P2_N {45.92f*scale_c}
Ciw_p P1_P P2_P {253.21f*scale_c}
Ciw_n P1_N P2_N {253.21f*scale_c}
C_p1a_ox P1_P _p1a_sub {175.39f*scale_c}
R_p1a_sub _p1a_sub GND {1250*scale_r}
C_p1b_ox P1_N _p1b_sub {175.39f*scale_c}
R_p1b_sub _p1b_sub GND {1250*scale_r}
C_p2a_ox P2_P _p2a_sub {183.7f*scale_c}
R_p2a_sub _p2a_sub GND {1250*scale_r}
C_p2b_ox P2_N _p2b_sub {183.7f*scale_c}
R_p2b_sub _p2b_sub GND {1250*scale_r}
.ends CompactCoplanarBalun_IHP_SG13G2_THICK
