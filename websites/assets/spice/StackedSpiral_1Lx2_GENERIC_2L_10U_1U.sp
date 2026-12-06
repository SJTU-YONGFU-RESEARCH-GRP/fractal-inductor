* Sizing-aware lumped SPICE subcircuit for StackedSpiral_1Lx2_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StackedSpiral_1Lx2_GENERIC_2L_10U_1U P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {3.6733*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.3524*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.014n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {1.3216*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0131n*scale_l}
L_s _s_sk2 P2 {11.7338n*scale_l}
Cp P1 P2 {162.34f*scale_c}
C_p1_ox P1 _p1_sub {649.37f*scale_c}
R_p1_sub _p1_sub GND {250*scale_r}
C_p2_ox P2 _p2_sub {649.37f*scale_c}
R_p2_sub _p2_sub GND {250*scale_r}
.ends StackedSpiral_1Lx2_GENERIC_2L_10U_1U
