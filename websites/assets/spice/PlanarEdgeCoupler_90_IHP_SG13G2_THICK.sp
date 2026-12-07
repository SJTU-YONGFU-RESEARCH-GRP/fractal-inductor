* Sizing-aware lumped SPICE subcircuit for PlanarEdgeCoupler_90_octagonal (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt PlanarEdgeCoupler_90_IHP_SG13G2_THICK P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.7606*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {500*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0038n*scale_l}
L_pri _pri_sk1 P1_N {0.0862n*scale_l}
R_sec_dc P2_P _sec_dc {0.7606*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {3.9005*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.1474n*scale_l}
L_sec _sec_sk1 P2_N {0.084n*scale_l}
K_pri_sec L_pri L_sec 0.043
Cp1 P1_P P1_N {0.09f*scale_c}
Cp2 P2_P P2_N {0.12f*scale_c}
Ciw_p P1_P P2_P {1.09f*scale_c}
Ciw_n P1_N P2_N {1.09f*scale_c}
C_p1a_ox P1_P _p1a_sub {49819.7f*scale_c}
R_p1a_sub _p1a_sub GND {20000*scale_r}
C_p1b_ox P1_N _p1b_sub {49819.7f*scale_c}
R_p1b_sub _p1b_sub GND {20000*scale_r}
C_p2a_ox P2_P _p2a_sub {49819.7f*scale_c}
R_p2a_sub _p2a_sub GND {20000*scale_r}
C_p2b_ox P2_N _p2b_sub {49819.7f*scale_c}
R_p2b_sub _p2b_sub GND {20000*scale_r}
.ends PlanarEdgeCoupler_90_IHP_SG13G2_THICK
