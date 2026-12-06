* Sizing-aware lumped SPICE subcircuit for WilkinsonMeanderDivider_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt WilkinsonMeanderDivider_PCB_ROGERS_RO4350B P_IN P_OUT1 P_OUT2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P_IN _s_dc {0.0915*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.5354*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0213n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {2.0077*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.02n*scale_l}
L_s _s_sk2 P_OUT1 {155.73n*scale_l}
Cp P_IN P_OUT1 {35316.4f*scale_c}
C_p1_ox P_IN GND {10387.2f*scale_c}
C_p2_ox P_OUT1 GND {10387.2f*scale_c}
.ends WilkinsonMeanderDivider_PCB_ROGERS_RO4350B
