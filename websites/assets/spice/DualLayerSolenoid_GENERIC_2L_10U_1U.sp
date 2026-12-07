* Sizing-aware lumped SPICE subcircuit for DualLayerSolenoid_manhattan (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DualLayerSolenoid_GENERIC_2L_10U_1U P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {2.4885*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.0003*scale_r}
L_s_sk1 _s_dc _s_sk1 {25.7757n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {36.7599*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.6125n*scale_l}
L_s _s_sk2 P2 {2.7453n*scale_l}
Cp P1 P2 {19.32f*scale_c}
C_p1_ox P1 _p1_sub {159.34f*scale_c}
R_p1_sub _p1_sub GND {20000*scale_r}
C_p2_ox P2 _p2_sub {159.34f*scale_c}
R_p2_sub _p2_sub GND {20000*scale_r}
.ends DualLayerSolenoid_GENERIC_2L_10U_1U
