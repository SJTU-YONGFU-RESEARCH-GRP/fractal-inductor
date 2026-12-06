* Sizing-aware lumped SPICE subcircuit for Abutted_2x1_TwistedCoupler (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 2000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x1_TwistedCoupler_GENERIC_2L_10U_1U P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {0.8034*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.0771*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0031n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.2892*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0029n*scale_l}
L_pri _pri_sk2 P3 {2.1815n*scale_l}
R_sec_dc P2 _sec_dc {1.2051*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.1157*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0046n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.4338*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0043n*scale_l}
L_sec _sec_sk2 P4 {2.1942n*scale_l}
K_pri_sec L_pri L_sec 0.692
Cp1 P1 P3 {37.05f*scale_c}
Cp2 P2 P4 {55.57f*scale_c}
Ciw_p P1 P2 {311.22f*scale_c}
Ciw_n P3 P4 {311.22f*scale_c}
C_p1a_ox P1 _p1a_sub {148.2f*scale_c}
R_p1a_sub _p1a_sub GND {250*scale_r}
C_p1b_ox P3 _p1b_sub {148.2f*scale_c}
R_p1b_sub _p1b_sub GND {250*scale_r}
C_p2a_ox P2 _p2a_sub {222.3f*scale_c}
R_p2a_sub _p2a_sub GND {250*scale_r}
C_p2b_ox P4 _p2b_sub {222.3f*scale_c}
R_p2b_sub _p2b_sub GND {250*scale_r}
.ends Abutted_2x1_TwistedCoupler_GENERIC_2L_10U_1U
