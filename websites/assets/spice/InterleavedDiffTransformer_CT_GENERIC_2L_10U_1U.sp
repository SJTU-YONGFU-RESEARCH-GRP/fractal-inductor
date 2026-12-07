* Sizing-aware lumped SPICE subcircuit for InterleavedDiffTransformer_CT_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt InterleavedDiffTransformer_CT_GENERIC_2L_10U_1U P1_P P1_N P2_P P2_N CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.7554*scale_r}
L_pri _pri_dc P1_N {0.1401n*scale_l}
R_sec_dc P2_P _sec_dc {1.0246*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {1.9565*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.4388n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {4.3902*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {39.0942n*scale_l}
L_sec _sec_sk2 P2_N {0.1348n*scale_l}
K_pri_sec L_pri L_sec 0.666
Cp1 P1_P P1_N {9.15f*scale_c}
Cp2 P2_P P2_N {10.04f*scale_c}
Ciw_p P1_P P2_P {0.05f*scale_c}
Ciw_n P1_N P2_N {0.05f*scale_c}
C_p1a_ox P1_P _p1a_sub {50000f*scale_c}
R_p1a_sub _p1a_sub GND {249.9*scale_r}
C_p1b_ox P1_N _p1b_sub {50000f*scale_c}
R_p1b_sub _p1b_sub GND {249.9*scale_r}
C_p2a_ox P2_P _p2a_sub {49995.6f*scale_c}
R_p2a_sub _p2a_sub GND {249.9*scale_r}
C_p2b_ox P2_N _p2b_sub {49995.6f*scale_c}
R_p2b_sub _p2b_sub GND {249.9*scale_r}
.ends InterleavedDiffTransformer_CT_GENERIC_2L_10U_1U
