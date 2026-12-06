* Sizing-aware lumped SPICE subcircuit for Solenoid_3Turn_2L_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Solenoid_3Turn_2L_GENERIC_2L_10U_1U P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.7211*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.3351*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0174n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.6157*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0107n*scale_l}
L_s _s_sk2 P2 {0.1262n*scale_l}
Cp P1 P2 {4f*scale_c}
C_p1_ox P1 _p1_sub {19.08f*scale_c}
R_p1_sub _p1_sub GND {2510.2*scale_r}
C_p2_ox P2 _p2_sub {19.08f*scale_c}
R_p2_sub _p2_sub GND {2510.2*scale_r}
.ends Solenoid_3Turn_2L_GENERIC_2L_10U_1U
