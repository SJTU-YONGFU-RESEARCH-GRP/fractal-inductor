* Sizing-aware lumped SPICE subcircuit for MeanderBroadsideTile_octagonal (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt MeanderBroadsideTile_IHP_SG13G2_THICK PRI_W PRI_E SEC_W SEC_E GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc PRI_W _s_dc {0.2702*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.05*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.002n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.1*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.001n*scale_l}
L_s _s_sk2 PRI_E {0.1091n*scale_l}
Cp PRI_W PRI_E {1.81f*scale_c}
C_p1_ox PRI_W _p1_sub {7.24f*scale_c}
R_p1_sub _p1_sub GND {1250*scale_r}
C_p2_ox PRI_E _p2_sub {7.24f*scale_c}
R_p2_sub _p2_sub GND {1250*scale_r}
.ends MeanderBroadsideTile_IHP_SG13G2_THICK
