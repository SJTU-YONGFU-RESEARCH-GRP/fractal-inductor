* Sizing-aware lumped SPICE subcircuit for Symmetric3PortSplitter_octagonal (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Symmetric3PortSplitter_IHP_SG13G2_THICK P_IN P_OUT1 P_OUT2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P_IN _s_dc {0.3807*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.05*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.002n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.137*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0014n*scale_l}
L_s _s_sk2 P_OUT1 {0.09n*scale_l}
Cp P_IN P_OUT1 {2.55f*scale_c}
C_p1_ox P_IN _p1_sub {10.18f*scale_c}
R_p1_sub _p1_sub GND {1250*scale_r}
C_p2_ox P_OUT1 _p2_sub {10.18f*scale_c}
R_p2_sub _p2_sub GND {1250*scale_r}
.ends Symmetric3PortSplitter_IHP_SG13G2_THICK
