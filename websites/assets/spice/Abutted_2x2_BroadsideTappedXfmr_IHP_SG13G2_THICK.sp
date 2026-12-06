* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_BroadsideTappedXfmr (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 2000.0x2000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_BroadsideTappedXfmr_IHP_SG13G2_THICK P1 P2 P3 P4 P5 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {3.4443*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.3307*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0132n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {1.2399*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0123n*scale_l}
L_pri _pri_sk2 P2 {7.7446n*scale_l}
R_sec_dc P3 _sec_dc {5.6487*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.5423*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0216n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {2.0335*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0202n*scale_l}
L_sec _sec_sk2 P4 {7.7926n*scale_l}
K_pri_sec L_pri L_sec 0.95
Cp1 P1 P2 {145.17f*scale_c}
Cp2 P3 P4 {239.48f*scale_c}
Ciw_p P1 P3 {887.69f*scale_c}
Ciw_n P2 P4 {887.69f*scale_c}
C_p1a_ox P1 _p1a_sub {580.67f*scale_c}
R_p1a_sub _p1a_sub GND {1250*scale_r}
C_p1b_ox P2 _p1b_sub {580.67f*scale_c}
R_p1b_sub _p1b_sub GND {1250*scale_r}
C_p2a_ox P3 _p2a_sub {957.93f*scale_c}
R_p2a_sub _p2a_sub GND {1250*scale_r}
C_p2b_ox P4 _p2b_sub {957.93f*scale_c}
R_p2b_sub _p2b_sub GND {1250*scale_r}
.ends Abutted_2x2_BroadsideTappedXfmr_IHP_SG13G2_THICK
