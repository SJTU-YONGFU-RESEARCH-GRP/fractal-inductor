* Sizing-aware lumped SPICE subcircuit for FoldedDipole_1P_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt FoldedDipole_1P_GENERIC_2L_10U_1U P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.7699*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.3132*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0677n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {75.2675*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.5201n*scale_l}
L_s _s_sk2 P2 {1.24n*scale_l}
Cp P1 P2 {29.76f*scale_c}
C_p1_ox P1 _p1_sub {1.97f*scale_c}
R_p1_sub _p1_sub GND {11587.8*scale_r}
C_p2_ox P2 _p2_sub {1.97f*scale_c}
R_p2_sub _p2_sub GND {11587.8*scale_r}
.ends FoldedDipole_1P_GENERIC_2L_10U_1U
