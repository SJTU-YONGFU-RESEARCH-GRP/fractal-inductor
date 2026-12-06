* Sizing-aware lumped SPICE subcircuit for Quadrature4PortCoupler90_manhattan (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Quadrature4PortCoupler90_GENERIC_2L_10U_1U P_IN P_ISO P_THRU P_COUPLED GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P_IN _s_dc {1.622*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.1557*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0062n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.5839*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0058n*scale_l}
L_s _s_sk2 P_ISO {3.2777n*scale_l}
Cp P_IN P_ISO {74.8f*scale_c}
C_p1_ox P_IN _p1_sub {299.2f*scale_c}
R_p1_sub _p1_sub GND {250*scale_r}
C_p2_ox P_ISO _p2_sub {299.2f*scale_c}
R_p2_sub _p2_sub GND {250*scale_r}
.ends Quadrature4PortCoupler90_GENERIC_2L_10U_1U
