* Sizing-aware lumped SPICE subcircuit for Symmetric3PortSplitter_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Symmetric3PortSplitter_GENERIC_2L_10U_1U P_IN P_OUT1 P_OUT2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P_IN _s_dc {0.3461*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.05*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.002n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.1246*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0012n*scale_l}
L_s _s_sk2 P_OUT1 {0.09n*scale_l}
Cp P_IN P_OUT1 {2.53f*scale_c}
C_p1_ox P_IN _p1_sub {10.12f*scale_c}
R_p1_sub _p1_sub GND {250*scale_r}
C_p2_ox P_OUT1 _p2_sub {10.12f*scale_c}
R_p2_sub _p2_sub GND {250*scale_r}
.ends Symmetric3PortSplitter_GENERIC_2L_10U_1U
