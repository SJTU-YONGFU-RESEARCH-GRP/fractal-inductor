* Sizing-aware lumped SPICE subcircuit for Symmetric3PortSplitter_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Symmetric3PortSplitter_PCB_FR4_2L P_IN P_OUT1 P_OUT2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P_IN _s_dc {0.019*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.1109*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0044n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.416*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0041n*scale_l}
L_s _s_sk2 P_OUT1 {5.8369n*scale_l}
Cp P_IN P_OUT1 {541.57f*scale_c}
C_p1_ox P_IN GND {159.29f*scale_c}
C_p2_ox P_OUT1 GND {159.29f*scale_c}
.ends Symmetric3PortSplitter_PCB_FR4_2L
