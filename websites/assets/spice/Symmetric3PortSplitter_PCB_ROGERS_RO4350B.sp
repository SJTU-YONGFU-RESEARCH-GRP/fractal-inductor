* Sizing-aware lumped SPICE subcircuit for Symmetric3PortSplitter_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Symmetric3PortSplitter_PCB_ROGERS_RO4350B P_IN P_OUT1 P_OUT2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P_IN _s_dc {0.0188*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.1098*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0044n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.4118*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0041n*scale_l}
L_s _s_sk2 P_OUT1 {3.8223n*scale_l}
Cp P_IN P_OUT1 {289.79f*scale_c}
C_p1_ox P_IN GND {85.23f*scale_c}
C_p2_ox P_OUT1 GND {85.23f*scale_c}
.ends Symmetric3PortSplitter_PCB_ROGERS_RO4350B
