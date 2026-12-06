* Sizing-aware lumped SPICE subcircuit for CommonModeChoke_2L_manhattan (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt CommonModeChoke_2L_GENERIC_2L_10U_1U W1 W2 E1 E2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc W1 _pri_dc {1.172*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.1125*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0045n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.4219*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0042n*scale_l}
L_pri _pri_sk2 E1 {2.2165n*scale_l}
R_sec_dc W2 _sec_dc {1.758*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.1688*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0067n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.6329*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0063n*scale_l}
L_sec _sec_sk2 E2 {2.2354n*scale_l}
K_pri_sec L_pri L_sec 0.95
Cp1 W1 E1 {54.05f*scale_c}
Cp2 W2 E2 {81.07f*scale_c}
Ciw_p W1 W2 {454f*scale_c}
Ciw_n E1 E2 {454f*scale_c}
C_p1a_ox W1 _p1a_sub {216.19f*scale_c}
R_p1a_sub _p1a_sub GND {250*scale_r}
C_p1b_ox E1 _p1b_sub {216.19f*scale_c}
R_p1b_sub _p1b_sub GND {250*scale_r}
C_p2a_ox W2 _p2a_sub {324.28f*scale_c}
R_p2a_sub _p2a_sub GND {250*scale_r}
C_p2b_ox E2 _p2b_sub {324.28f*scale_c}
R_p2b_sub _p2b_sub GND {250*scale_r}
.ends CommonModeChoke_2L_GENERIC_2L_10U_1U
