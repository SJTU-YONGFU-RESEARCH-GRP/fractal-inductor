* Sizing-aware lumped SPICE subcircuit for InterleavedDiffTransformer_CT_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt InterleavedDiffTransformer_CT_PCB_FR4_2L P1_P P1_N P2_P P2_N CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0471*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {487.319*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.7366n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {1925.67*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {2.9254n*scale_l}
L_pri _pri_sk2 P1_N {6.5155n*scale_l}
R_sec_dc P2_P _sec_dc {0.0575*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {27.0907*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {2.423n*scale_l}
L_sec _sec_sk1 P2_N {4.1186n*scale_l}
K_pri_sec L_pri L_sec 0.788
Cp1 P1_P P1_N {128.58f*scale_c}
Cp2 P2_P P2_N {140.34f*scale_c}
Ciw_p P1_P P2_P {0.05f*scale_c}
Ciw_n P1_N P2_N {0.05f*scale_c}
C_p1a_ox P1_P _p1a_sub {0.05f*scale_c}
R_p1a_sub _p1a_sub GND {15562.1*scale_r}
C_p1b_ox P1_N _p1b_sub {0.05f*scale_c}
R_p1b_sub _p1b_sub GND {15562.1*scale_r}
C_p2a_ox P2_P _p2a_sub {0.05f*scale_c}
R_p2a_sub _p2a_sub GND {15562.1*scale_r}
C_p2b_ox P2_N _p2b_sub {0.05f*scale_c}
R_p2b_sub _p2b_sub GND {15562.1*scale_r}
.ends InterleavedDiffTransformer_CT_PCB_FR4_2L
