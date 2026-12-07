* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_MeanderTransformer (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 2000.0x2000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_MeanderTransformer_GENERIC_2L_10U_1U P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {2.6125*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.6437*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.5199n*scale_l}
L_pri _pri_sk1 P2 {10.5179n*scale_l}
R_sec_dc P3 _sec_dc {2.2864*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.6437*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.5482n*scale_l}
L_sec _sec_sk1 P4 {11.0835n*scale_l}
K_pri_sec L_pri L_sec 0.972
Cp1 P1 P2 {59.54f*scale_c}
Ciw_p P1 P3 {533f*scale_c}
Ciw_n P2 P4 {533f*scale_c}
C_p1a_ox P1 _p1a_sub {10.34f*scale_c}
R_p1a_sub _p1a_sub GND {292.6*scale_r}
C_p1b_ox P2 _p1b_sub {10.34f*scale_c}
R_p1b_sub _p1b_sub GND {292.6*scale_r}
C_p2a_ox P3 _p2a_sub {609.21f*scale_c}
R_p2a_sub _p2a_sub GND {292.6*scale_r}
C_p2b_ox P4 _p2b_sub {609.21f*scale_c}
R_p2b_sub _p2b_sub GND {292.6*scale_r}
.ends Abutted_2x2_MeanderTransformer_GENERIC_2L_10U_1U
