* Sizing-aware lumped SPICE subcircuit for OctagonalTaperedSpiral_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt OctagonalTaperedSpiral_GENERIC_2L_10U_1U P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.4774*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.05*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.002n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.1647*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0016n*scale_l}
L_s _s_sk2 P2 {0.1439n*scale_l}
Cp P1 P2 {4.19f*scale_c}
C_p1_ox P1 _p1_sub {16.76f*scale_c}
R_p1_sub _p1_sub GND {250*scale_r}
C_p2_ox P2 _p2_sub {16.76f*scale_c}
R_p2_sub _p2_sub GND {250*scale_r}
.ends OctagonalTaperedSpiral_GENERIC_2L_10U_1U
