* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_BroadsideTransformer (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 200.0x200.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_BroadsideTransformer_GENERIC_2L_10U_1U P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {0.7228*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.5341*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0305n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {598.367*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.003n*scale_l}
L_pri _pri_sk2 P2 {0.5571n*scale_l}
R_sec_dc P3 _sec_dc {1.0639*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.7503*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.019n*scale_l}
L_sec _sec_sk1 P4 {0.5678n*scale_l}
K_pri_sec L_pri L_sec 0.898
Cp1 P1 P2 {8.64f*scale_c}
Cp2 P3 P4 {8.24f*scale_c}
Ciw_p P1 P3 {14.69f*scale_c}
Ciw_n P2 P4 {14.69f*scale_c}
C_p1a_ox P1 _p1a_sub {901.45f*scale_c}
R_p1a_sub _p1a_sub GND {891.6*scale_r}
C_p1b_ox P2 _p1b_sub {901.45f*scale_c}
R_p1b_sub _p1b_sub GND {891.6*scale_r}
C_p2a_ox P3 _p2a_sub {901.46f*scale_c}
R_p2a_sub _p2a_sub GND {891.6*scale_r}
C_p2b_ox P4 _p2b_sub {901.46f*scale_c}
R_p2b_sub _p2b_sub GND {891.6*scale_r}
.ends Abutted_2x2_BroadsideTransformer_GENERIC_2L_10U_1U
