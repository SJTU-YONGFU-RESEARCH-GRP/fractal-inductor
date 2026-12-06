* Sizing-aware lumped SPICE subcircuit for InterleavedTransformer_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt InterleavedTransformer_GENERIC_2L_10U_1U P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.3917*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {1.1213*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0115n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.8288*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0276n*scale_l}
L_pri _pri_sk2 P1_N {0.1308n*scale_l}
R_sec_dc P2_P _sec_dc {0.386*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {3.1288*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {100n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.5682*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.063n*scale_l}
L_sec _sec_sk2 P2_N {0.0888n*scale_l}
K_pri_sec L_pri L_sec 0.832
Cp1 P1_P P1_N {13.76f*scale_c}
Cp2 P2_P P2_N {13.88f*scale_c}
Ciw_p P1_P P2_P {0.05f*scale_c}
Ciw_n P1_N P2_N {0.05f*scale_c}
C_p1a_ox P1_P GND {0.05f*scale_c}
C_p1b_ox P1_N GND {0.05f*scale_c}
C_p2a_ox P2_P GND {0.05f*scale_c}
C_p2b_ox P2_N GND {0.05f*scale_c}
.ends InterleavedTransformer_GENERIC_2L_10U_1U
