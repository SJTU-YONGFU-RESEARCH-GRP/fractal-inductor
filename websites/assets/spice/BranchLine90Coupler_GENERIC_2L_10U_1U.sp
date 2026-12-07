* Sizing-aware lumped SPICE subcircuit for BranchLine90Coupler_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BranchLine90Coupler_GENERIC_2L_10U_1U P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1_P _s_dc {0.7416*scale_r}
R_s_sk1 _s_dc _s_sk1 {66.8056*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0001n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {197.859*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0001n*scale_l}
L_s _s_sk2 P1_N {0.06n*scale_l}
Cp P1_P P1_N {0.6f*scale_c}
C_p1_ox P1_P _p1_sub {1411.23f*scale_c}
R_p1_sub _p1_sub GND {6255.6*scale_r}
C_p2_ox P1_N _p2_sub {1411.23f*scale_c}
R_p2_sub _p2_sub GND {6255.6*scale_r}
.ends BranchLine90Coupler_GENERIC_2L_10U_1U
