* Sizing-aware lumped SPICE subcircuit for OctagonalTaperedSpiral_octagonal (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt OctagonalTaperedSpiral_IHP_SG13G2_THICK P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {2.7883*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.2676*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0106n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {1.0035*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.01n*scale_l}
L_s _s_sk2 P2 {2.1508n*scale_l}
Cp P1 P2 {125.13f*scale_c}
C_p1_ox P1 _p1_sub {500.53f*scale_c}
R_p1_sub _p1_sub GND {1250*scale_r}
C_p2_ox P2 _p2_sub {500.53f*scale_c}
R_p2_sub _p2_sub GND {1250*scale_r}
.ends OctagonalTaperedSpiral_IHP_SG13G2_THICK
