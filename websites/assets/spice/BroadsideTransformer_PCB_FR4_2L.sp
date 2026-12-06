* Sizing-aware lumped SPICE subcircuit for BroadsideTransformer_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BroadsideTransformer_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0475*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {500*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.3134n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {1930.7*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {1.2118n*scale_l}
L_pri _pri_sk2 P1_N {9.7374n*scale_l}
R_sec_dc P2_P _sec_dc {0.0475*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {52.4747*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {4.1728n*scale_l}
L_sec _sec_sk1 P2_N {6.186n*scale_l}
K_pri_sec L_pri L_sec 0.723
Cp1 P1_P P1_N {149.56f*scale_c}
Cp2 P2_P P2_N {135.16f*scale_c}
Ciw_p P1_P P2_P {0.05f*scale_c}
Ciw_n P1_N P2_N {0.05f*scale_c}
C_p1a_ox P1_P _p1a_sub {0.52f*scale_c}
R_p1a_sub _p1a_sub GND {399*scale_r}
C_p1b_ox P1_N _p1b_sub {0.52f*scale_c}
R_p1b_sub _p1b_sub GND {399*scale_r}
C_p2a_ox P2_P _p2a_sub {0.52f*scale_c}
R_p2a_sub _p2a_sub GND {399*scale_r}
C_p2b_ox P2_N _p2b_sub {0.52f*scale_c}
R_p2b_sub _p2b_sub GND {399*scale_r}
.ends BroadsideTransformer_PCB_FR4_2L
