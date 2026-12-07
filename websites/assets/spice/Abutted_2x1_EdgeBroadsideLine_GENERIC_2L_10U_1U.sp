* Sizing-aware lumped SPICE subcircuit for Abutted_2x1_EdgeBroadsideLine (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 2000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x1_EdgeBroadsideLine_GENERIC_2L_10U_1U P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {0.801*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.0769*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0031n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.2884*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0029n*scale_l}
L_pri _pri_sk2 P3 {2.1783n*scale_l}
R_sec_dc P2 _sec_dc {1.0332*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.0988*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0039n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.3704*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0037n*scale_l}
L_sec _sec_sk2 P4 {2.1904n*scale_l}
K_pri_sec L_pri L_sec 0.749
Cp1 P1 P3 {36.94f*scale_c}
Cp2 P2 P4 {45.55f*scale_c}
Ciw_p P1 P2 {310.3f*scale_c}
Ciw_n P3 P4 {310.3f*scale_c}
C_p1a_ox P1 _p1a_sub {147.76f*scale_c}
R_p1a_sub _p1a_sub GND {250*scale_r}
C_p1b_ox P3 _p1b_sub {147.76f*scale_c}
R_p1b_sub _p1b_sub GND {250*scale_r}
C_p2a_ox P2 _p2a_sub {182.19f*scale_c}
R_p2a_sub _p2a_sub GND {250*scale_r}
C_p2b_ox P4 _p2b_sub {182.19f*scale_c}
R_p2b_sub _p2b_sub GND {250*scale_r}
.ends Abutted_2x1_EdgeBroadsideLine_GENERIC_2L_10U_1U
