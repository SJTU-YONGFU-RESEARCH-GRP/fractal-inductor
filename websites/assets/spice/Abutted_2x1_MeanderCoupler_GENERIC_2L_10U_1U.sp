* Sizing-aware lumped SPICE subcircuit for Abutted_2x1_MeanderCoupler (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 2000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x1_MeanderCoupler_GENERIC_2L_10U_1U P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {2.2913*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.22*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0088n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.8249*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0082n*scale_l}
L_pri _pri_sk2 P3 {4.3109n*scale_l}
R_sec_dc P2 _sec_dc {3.4369*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.3299*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0131n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {1.2373*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0123n*scale_l}
L_sec _sec_sk2 P4 {4.3472n*scale_l}
K_pri_sec L_pri L_sec 0.95
Cp1 P1 P3 {105.5f*scale_c}
Cp2 P2 P4 {158.24f*scale_c}
Ciw_p P1 P2 {886.16f*scale_c}
Ciw_n P3 P4 {886.16f*scale_c}
C_p1a_ox P1 _p1a_sub {421.98f*scale_c}
R_p1a_sub _p1a_sub GND {250*scale_r}
C_p1b_ox P3 _p1b_sub {421.98f*scale_c}
R_p1b_sub _p1b_sub GND {250*scale_r}
C_p2a_ox P2 _p2a_sub {632.97f*scale_c}
R_p2a_sub _p2a_sub GND {250*scale_r}
C_p2b_ox P4 _p2b_sub {632.97f*scale_c}
R_p2b_sub _p2b_sub GND {250*scale_r}
.ends Abutted_2x1_MeanderCoupler_GENERIC_2L_10U_1U
