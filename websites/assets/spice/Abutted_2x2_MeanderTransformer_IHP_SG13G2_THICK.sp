* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_MeanderTransformer (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 2000.0x2000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_MeanderTransformer_IHP_SG13G2_THICK P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {3.4153*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.3279*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.013n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {1.2295*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0122n*scale_l}
L_pri _pri_sk2 P2 {7.082n*scale_l}
R_sec_dc P3 _sec_dc {5.5887*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.5365*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0213n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {2.0119*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.02n*scale_l}
L_sec _sec_sk2 P4 {7.1292n*scale_l}
K_pri_sec L_pri L_sec 0.95
Cp1 P1 P2 {143.86f*scale_c}
Cp2 P3 P4 {236.8f*scale_c}
Ciw_p P1 P3 {879.7f*scale_c}
Ciw_n P2 P4 {879.7f*scale_c}
C_p1a_ox P1 _p1a_sub {575.44f*scale_c}
R_p1a_sub _p1a_sub GND {1250*scale_r}
C_p1b_ox P2 _p1b_sub {575.44f*scale_c}
R_p1b_sub _p1b_sub GND {1250*scale_r}
C_p2a_ox P3 _p2a_sub {947.19f*scale_c}
R_p2a_sub _p2a_sub GND {1250*scale_r}
C_p2b_ox P4 _p2b_sub {947.19f*scale_c}
R_p2b_sub _p2b_sub GND {1250*scale_r}
.ends Abutted_2x2_MeanderTransformer_IHP_SG13G2_THICK
