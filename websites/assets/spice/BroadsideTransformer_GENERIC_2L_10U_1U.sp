* Sizing-aware lumped SPICE subcircuit for BroadsideTransformer_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BroadsideTransformer_GENERIC_2L_10U_1U P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.3045*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.9171*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.2456n*scale_l}
L_pri _pri_sk1 P1_N {5.0248n*scale_l}
R_sec_dc P2_P _sec_dc {0.4568*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.9171*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.2502n*scale_l}
L_sec _sec_sk1 P2_N {5.1168n*scale_l}
K_pri_sec L_pri L_sec 0.99
Cp1 P1_P P1_N {424.59f*scale_c}
Ciw_p P1_P P2_P {2148.35f*scale_c}
Ciw_n P1_N P2_N {2148.35f*scale_c}
C_p1a_ox P1_P _p1a_sub {173.31f*scale_c}
R_p1a_sub _p1a_sub GND {18.3*scale_r}
C_p1b_ox P1_N _p1b_sub {173.31f*scale_c}
R_p1b_sub _p1b_sub GND {18.3*scale_r}
C_p2a_ox P2_P _p2a_sub {1f*scale_c}
R_p2a_sub _p2a_sub GND {18.3*scale_r}
C_p2b_ox P2_N _p2b_sub {1f*scale_c}
R_p2b_sub _p2b_sub GND {18.3*scale_r}
.ends BroadsideTransformer_GENERIC_2L_10U_1U
