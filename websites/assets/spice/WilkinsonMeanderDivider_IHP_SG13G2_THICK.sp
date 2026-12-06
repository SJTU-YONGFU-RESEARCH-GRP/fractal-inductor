* Sizing-aware lumped SPICE subcircuit for WilkinsonMeanderDivider_octagonal (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt WilkinsonMeanderDivider_IHP_SG13G2_THICK P_IN P_OUT1 P_OUT2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P_IN _s_dc {1.5726*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.151*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.006n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.5662*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0056n*scale_l}
L_s _s_sk2 P_OUT1 {1.4253n*scale_l}
Cp P_IN P_OUT1 {66.17f*scale_c}
C_p1_ox P_IN _p1_sub {264.67f*scale_c}
R_p1_sub _p1_sub GND {1250*scale_r}
C_p2_ox P_OUT1 _p2_sub {264.67f*scale_c}
R_p2_sub _p2_sub GND {1250*scale_r}
.ends WilkinsonMeanderDivider_IHP_SG13G2_THICK
