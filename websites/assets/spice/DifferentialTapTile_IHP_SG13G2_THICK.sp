* Sizing-aware lumped SPICE subcircuit for DifferentialTapTile_octagonal (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DifferentialTapTile_IHP_SG13G2_THICK P CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P _s_dc {1.2909*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.1239*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0049n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.4645*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0046n*scale_l}
L_s _s_sk2 CT {2.5763n*scale_l}
Cp P CT {54.28f*scale_c}
C_p1_ox P _p1_sub {217.13f*scale_c}
R_p1_sub _p1_sub GND {1250*scale_r}
C_p2_ox CT _p2_sub {217.13f*scale_c}
R_p2_sub _p2_sub GND {1250*scale_r}
.ends DifferentialTapTile_IHP_SG13G2_THICK
