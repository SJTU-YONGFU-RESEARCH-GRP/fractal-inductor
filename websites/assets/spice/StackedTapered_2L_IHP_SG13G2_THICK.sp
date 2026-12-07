* Sizing-aware lumped SPICE subcircuit for StackedTapered_2L_octagonal (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StackedTapered_2L_IHP_SG13G2_THICK P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {3.2417*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.3111*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0124n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {1.1666*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0116n*scale_l}
L_s _s_sk2 P2 {6.6788n*scale_l}
Cp P1 P2 {169.23f*scale_c}
C_p1_ox P1 _p1_sub {676.94f*scale_c}
R_p1_sub _p1_sub GND {1250*scale_r}
C_p2_ox P2 _p2_sub {676.94f*scale_c}
R_p2_sub _p2_sub GND {1250*scale_r}
.ends StackedTapered_2L_IHP_SG13G2_THICK
