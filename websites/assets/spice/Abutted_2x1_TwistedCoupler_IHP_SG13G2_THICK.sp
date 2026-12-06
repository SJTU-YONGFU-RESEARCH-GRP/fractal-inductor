* Sizing-aware lumped SPICE subcircuit for Abutted_2x1_TwistedCoupler (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 2000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x1_TwistedCoupler_IHP_SG13G2_THICK P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {0.8838*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.0848*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0034n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.3182*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0032n*scale_l}
L_pri _pri_sk2 P3 {2.1812n*scale_l}
R_sec_dc P2 _sec_dc {1.4461*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.1388*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0055n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.5206*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0052n*scale_l}
L_sec _sec_sk2 P4 {2.1933n*scale_l}
K_pri_sec L_pri L_sec 0.691
Cp1 P1 P3 {37.26f*scale_c}
Cp2 P2 P4 {61.33f*scale_c}
Ciw_p P1 P2 {227.86f*scale_c}
Ciw_n P3 P4 {227.86f*scale_c}
C_p1a_ox P1 _p1a_sub {149.05f*scale_c}
R_p1a_sub _p1a_sub GND {1250*scale_r}
C_p1b_ox P3 _p1b_sub {149.05f*scale_c}
R_p1b_sub _p1b_sub GND {1250*scale_r}
C_p2a_ox P2 _p2a_sub {245.34f*scale_c}
R_p2a_sub _p2a_sub GND {1250*scale_r}
C_p2b_ox P4 _p2b_sub {245.34f*scale_c}
R_p2b_sub _p2b_sub GND {1250*scale_r}
.ends Abutted_2x1_TwistedCoupler_IHP_SG13G2_THICK
