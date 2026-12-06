* Sizing-aware lumped SPICE subcircuit for Figure8_2L_Stacked_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Figure8_2L_Stacked_GENERIC_2L_10U_1U P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {50*scale_r}
R_s_sk1 _s_dc _s_sk1 {500*scale_r}
L_s_sk1 _s_dc _s_sk1 {100n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {2000*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {100n*scale_l}
L_s _s_sk2 P2 {500n*scale_l}
Cp P1 P2 {4.44f*scale_c}
C_p1_ox P1 _p1_sub {6.64f*scale_c}
R_p1_sub _p1_sub GND {11674.8*scale_r}
C_p2_ox P2 _p2_sub {6.64f*scale_c}
R_p2_sub _p2_sub GND {11674.8*scale_r}
.ends Figure8_2L_Stacked_GENERIC_2L_10U_1U
