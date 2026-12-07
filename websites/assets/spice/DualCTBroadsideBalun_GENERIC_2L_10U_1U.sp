* Sizing-aware lumped SPICE subcircuit for DualCTBroadsideBalun_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DualCTBroadsideBalun_GENERIC_2L_10U_1U P1_P P1_N CT1 P2_P P2_N CT2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {1.1702*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.1123*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0045n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.4213*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0042n*scale_l}
L_pri _pri_sk2 P1_N {2.5793n*scale_l}
R_sec_dc P2_P _sec_dc {1.7553*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.1685*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0067n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.6319*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0063n*scale_l}
L_sec _sec_sk2 P2_N {2.5981n*scale_l}
K_pri_sec L_pri L_sec 0.592
Cp1 P1_P P1_N {53.94f*scale_c}
Cp2 P2_P P2_N {80.91f*scale_c}
Ciw_p P1_P P2_P {453.07f*scale_c}
Ciw_n P1_N P2_N {453.07f*scale_c}
C_p1a_ox P1_P _p1a_sub {215.75f*scale_c}
R_p1a_sub _p1a_sub GND {250*scale_r}
C_p1b_ox P1_N _p1b_sub {215.75f*scale_c}
R_p1b_sub _p1b_sub GND {250*scale_r}
C_p2a_ox P2_P _p2a_sub {323.62f*scale_c}
R_p2a_sub _p2a_sub GND {250*scale_r}
C_p2b_ox P2_N _p2b_sub {323.62f*scale_c}
R_p2b_sub _p2b_sub GND {250*scale_r}
.ends DualCTBroadsideBalun_GENERIC_2L_10U_1U
