* Sizing-aware lumped SPICE subcircuit for Quadrature4PortCoupler90_manhattan (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Quadrature4PortCoupler90_PCB_ROGERS_RO4350B P_IN P_ISO P_THRU P_COUPLED GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P_IN _s_dc {0.101*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.5908*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0235n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {2.2155*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.022n*scale_l}
L_s _s_sk2 P_ISO {352.029n*scale_l}
Cp P_IN P_ISO {38972.5f*scale_c}
C_p1_ox P_IN GND {11462.5f*scale_c}
C_p2_ox P_ISO GND {11462.5f*scale_c}
.ends Quadrature4PortCoupler90_PCB_ROGERS_RO4350B
