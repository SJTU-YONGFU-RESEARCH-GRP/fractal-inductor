* Sizing-aware lumped SPICE subcircuit for Abutted_2x1_MeanderCoupler (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 2000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x1_MeanderCoupler_IHP_SG13G2_THICK P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {2.5204*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.242*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0096n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.9073*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.009n*scale_l}
L_pri _pri_sk2 P3 {4.3101n*scale_l}
R_sec_dc P2 _sec_dc {4.1243*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.3959*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0158n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {1.4847*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0148n*scale_l}
L_sec _sec_sk2 P4 {4.3447n*scale_l}
K_pri_sec L_pri L_sec 0.95
Cp1 P1 P3 {106.1f*scale_c}
Cp2 P2 P4 {174.64f*scale_c}
Ciw_p P1 P2 {648.8f*scale_c}
Ciw_n P3 P4 {648.8f*scale_c}
C_p1a_ox P1 _p1a_sub {424.4f*scale_c}
R_p1a_sub _p1a_sub GND {1250*scale_r}
C_p1b_ox P3 _p1b_sub {424.4f*scale_c}
R_p1b_sub _p1b_sub GND {1250*scale_r}
C_p2a_ox P2 _p2a_sub {698.57f*scale_c}
R_p2a_sub _p2a_sub GND {1250*scale_r}
C_p2b_ox P4 _p2b_sub {698.57f*scale_c}
R_p2b_sub _p2b_sub GND {1250*scale_r}
.ends Abutted_2x1_MeanderCoupler_IHP_SG13G2_THICK
