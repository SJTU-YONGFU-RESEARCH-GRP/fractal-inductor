* Sizing-aware lumped SPICE subcircuit for CommonModeChoke_2L_manhattan (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt CommonModeChoke_2L_IHP_SG13G2_THICK W1 W2 E1 E2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc W1 _pri_dc {1.2892*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.1238*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0049n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.4641*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0046n*scale_l}
L_pri _pri_sk2 E1 {2.2161n*scale_l}
R_sec_dc W2 _sec_dc {2.1096*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.2025*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0081n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.7595*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0076n*scale_l}
L_sec _sec_sk2 E2 {2.2341n*scale_l}
K_pri_sec L_pri L_sec 0.95
Cp1 W1 E1 {54.36f*scale_c}
Cp2 W2 E2 {89.47f*scale_c}
Ciw_p W1 W2 {332.39f*scale_c}
Ciw_n E1 E2 {332.39f*scale_c}
C_p1a_ox W1 _p1a_sub {217.43f*scale_c}
R_p1a_sub _p1a_sub GND {1250*scale_r}
C_p1b_ox E1 _p1b_sub {217.43f*scale_c}
R_p1b_sub _p1b_sub GND {1250*scale_r}
C_p2a_ox W2 _p2a_sub {357.89f*scale_c}
R_p2a_sub _p2a_sub GND {1250*scale_r}
C_p2b_ox E2 _p2b_sub {357.89f*scale_c}
R_p2b_sub _p2b_sub GND {1250*scale_r}
.ends CommonModeChoke_2L_IHP_SG13G2_THICK
