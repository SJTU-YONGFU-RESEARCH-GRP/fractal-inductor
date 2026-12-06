* Sizing-aware lumped SPICE subcircuit for Abutted_3x1_CoupledLine (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 3000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_3x1_CoupledLine_IHP_SG13G2_THICK P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {1.32*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.1267*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.005n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.4752*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0047n*scale_l}
L_pri _pri_sk2 P3 {3.5031n*scale_l}
R_sec_dc P2 _sec_dc {2.16*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.2074*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0083n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.7776*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0077n*scale_l}
L_sec _sec_sk2 P4 {3.5217n*scale_l}
K_pri_sec L_pri L_sec 0.95
Cp1 P1 P3 {55.66f*scale_c}
Cp2 P2 P4 {91.61f*scale_c}
Ciw_p P1 P2 {340.33f*scale_c}
Ciw_n P3 P4 {340.33f*scale_c}
C_p1a_ox P1 _p1a_sub {222.62f*scale_c}
R_p1a_sub _p1a_sub GND {1250*scale_r}
C_p1b_ox P3 _p1b_sub {222.62f*scale_c}
R_p1b_sub _p1b_sub GND {1250*scale_r}
C_p2a_ox P2 _p2a_sub {366.44f*scale_c}
R_p2a_sub _p2a_sub GND {1250*scale_r}
C_p2b_ox P4 _p2b_sub {366.44f*scale_c}
R_p2b_sub _p2b_sub GND {1250*scale_r}
.ends Abutted_3x1_CoupledLine_IHP_SG13G2_THICK
