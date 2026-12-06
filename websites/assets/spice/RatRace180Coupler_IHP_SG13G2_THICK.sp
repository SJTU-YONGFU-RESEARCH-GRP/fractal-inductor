* Sizing-aware lumped SPICE subcircuit for RatRace180Coupler_octagonal (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt RatRace180Coupler_IHP_SG13G2_THICK P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.1285*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {428.449*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0291n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.1372*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0037n*scale_l}
L_pri _pri_sk2 P1_N {0.0289n*scale_l}
R_sec_dc P2_P _sec_dc {0.2103*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {9.4064*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.3792n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {762.196*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0001n*scale_l}
L_sec _sec_sk2 P2_N {0.0295n*scale_l}
K_pri_sec L_pri L_sec 0.03
Cp1 P1_P P1_N {1.33f*scale_c}
Cp2 P2_P P2_N {1.34f*scale_c}
Ciw_p P1_P P2_P {1.5f*scale_c}
Ciw_n P1_N P2_N {1.5f*scale_c}
C_p1a_ox P1_P _p1a_sub {1711.7f*scale_c}
R_p1a_sub _p1a_sub GND {3681.8*scale_r}
C_p1b_ox P1_N _p1b_sub {1711.7f*scale_c}
R_p1b_sub _p1b_sub GND {3681.8*scale_r}
C_p2a_ox P2_P _p2a_sub {1711.67f*scale_c}
R_p2a_sub _p2a_sub GND {3681.8*scale_r}
C_p2b_ox P2_N _p2b_sub {1711.67f*scale_c}
R_p2b_sub _p2b_sub GND {3681.8*scale_r}
.ends RatRace180Coupler_IHP_SG13G2_THICK
