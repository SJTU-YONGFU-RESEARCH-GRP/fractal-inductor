* Sizing-aware lumped SPICE subcircuit for SingleLayerSpiral_2T_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt SingleLayerSpiral_2T_GENERIC_2L_10U_1U P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {1.4875*scale_r}
R_s_sk1 _s_dc _s_sk1 {276.287*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0001n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {1.0377*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0124n*scale_l}
L_s _s_sk2 P2 {0.3851n*scale_l}
Cp P1 P2 {24.54f*scale_c}
C_p1_ox P1 _p1_sub {49997.5f*scale_c}
R_p1_sub _p1_sub GND {12694*scale_r}
C_p2_ox P2 _p2_sub {49997.5f*scale_c}
R_p2_sub _p2_sub GND {12694*scale_r}
.ends SingleLayerSpiral_2T_GENERIC_2L_10U_1U
