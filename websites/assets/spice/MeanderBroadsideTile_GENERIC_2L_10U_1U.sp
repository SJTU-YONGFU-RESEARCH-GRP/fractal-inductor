* Sizing-aware lumped SPICE subcircuit for MeanderBroadsideTile_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt MeanderBroadsideTile_GENERIC_2L_10U_1U PRI_W PRI_E SEC_W SEC_E GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc PRI_W _s_dc {1.1456*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.11*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0044n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.4124*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0041n*scale_l}
L_s _s_sk2 PRI_E {2.036n*scale_l}
Cp PRI_W PRI_E {52.75f*scale_c}
C_p1_ox PRI_W _p1_sub {210.99f*scale_c}
R_p1_sub _p1_sub GND {250*scale_r}
C_p2_ox PRI_E _p2_sub {210.99f*scale_c}
R_p2_sub _p2_sub GND {250*scale_r}
.ends MeanderBroadsideTile_GENERIC_2L_10U_1U
