* Sizing-aware lumped SPICE subcircuit for Quadrature4PortCoupler90_manhattan (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Quadrature4PortCoupler90_IHP_SG13G2_THICK P_IN P_ISO P_THRU P_COUPLED GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P_IN _s_dc {1.2685*scale_r}
R_s_sk1 _s_dc _s_sk1 {295.748*scale_r}
L_s_sk1 _s_dc _s_sk1 {1.9942n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {948.758*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {6.4099n*scale_l}
L_s _s_sk2 P_ISO {21.4769n*scale_l}
Cp P_IN P_ISO {0.05f*scale_c}
C_p1_ox P_IN _p1_sub {407.94f*scale_c}
R_p1_sub _p1_sub GND {5717.7*scale_r}
C_p2_ox P_ISO _p2_sub {407.94f*scale_c}
R_p2_sub _p2_sub GND {5717.7*scale_r}
.ends Quadrature4PortCoupler90_IHP_SG13G2_THICK
