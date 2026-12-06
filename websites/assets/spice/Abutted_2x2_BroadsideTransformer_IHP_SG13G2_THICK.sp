* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_BroadsideTransformer (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 200.0x200.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_BroadsideTransformer_IHP_SG13G2_THICK P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {0.4022*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.6055*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0315n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.3874*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {99.9936n*scale_l}
L_pri _pri_sk2 P2 {0.5616n*scale_l}
R_sec_dc P3 _sec_dc {0.6581*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {91.5273*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0001n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {1.2419*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0362n*scale_l}
L_sec _sec_sk2 P4 {0.5697n*scale_l}
K_pri_sec L_pri L_sec 0.867
Cp1 P1 P2 {6.87f*scale_c}
Cp2 P3 P4 {6.55f*scale_c}
Ciw_p P1 P3 {13.03f*scale_c}
Ciw_n P2 P4 {13.03f*scale_c}
C_p1a_ox P1 _p1a_sub {856.05f*scale_c}
R_p1a_sub _p1a_sub GND {931.4*scale_r}
C_p1b_ox P2 _p1b_sub {856.05f*scale_c}
R_p1b_sub _p1b_sub GND {931.4*scale_r}
C_p2a_ox P3 _p2a_sub {856.07f*scale_c}
R_p2a_sub _p2a_sub GND {931.4*scale_r}
C_p2b_ox P4 _p2b_sub {856.07f*scale_c}
R_p2b_sub _p2b_sub GND {931.4*scale_r}
.ends Abutted_2x2_BroadsideTransformer_IHP_SG13G2_THICK
