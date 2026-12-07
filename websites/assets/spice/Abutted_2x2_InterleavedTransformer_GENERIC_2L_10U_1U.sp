* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_InterleavedTransformer (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 2000.0x2000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_InterleavedTransformer_GENERIC_2L_10U_1U P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {1.5656*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {9.4884*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0208n*scale_l}
L_pri _pri_sk1 P2 {0.2503n*scale_l}
R_sec_dc P3 _sec_dc {1.5456*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {500*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {100n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {1999.8*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {100n*scale_l}
L_sec _sec_sk2 P4 {0.2554n*scale_l}
K_pri_sec L_pri L_sec 0.995
Cp1 P1 P2 {1.98f*scale_c}
Cp2 P3 P4 {2.41f*scale_c}
Ciw_p P1 P3 {12183.5f*scale_c}
Ciw_n P2 P4 {12183.5f*scale_c}
C_p1a_ox P1 _p1a_sub {21291.7f*scale_c}
R_p1a_sub _p1a_sub GND {13619.3*scale_r}
C_p1b_ox P2 _p1b_sub {21291.7f*scale_c}
R_p1b_sub _p1b_sub GND {13619.3*scale_r}
C_p2a_ox P3 _p2a_sub {21287.1f*scale_c}
R_p2a_sub _p2a_sub GND {13619.3*scale_r}
C_p2b_ox P4 _p2b_sub {21287.1f*scale_c}
R_p2b_sub _p2b_sub GND {13619.3*scale_r}
.ends Abutted_2x2_InterleavedTransformer_GENERIC_2L_10U_1U
