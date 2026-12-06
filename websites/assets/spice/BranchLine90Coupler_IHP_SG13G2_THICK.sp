* Sizing-aware lumped SPICE subcircuit for BranchLine90Coupler_octagonal (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BranchLine90Coupler_IHP_SG13G2_THICK P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1_P _s_dc {0.8444*scale_r}
R_s_sk1 _s_dc _s_sk1 {263.853*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0001n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {434.652*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0002n*scale_l}
L_s _s_sk2 P1_N {0.0596n*scale_l}
Cp P1_P P1_N {0.31f*scale_c}
C_p1_ox P1_P _p1_sub {3844.96f*scale_c}
R_p1_sub _p1_sub GND {18367.4*scale_r}
C_p2_ox P1_N _p2_sub {3844.96f*scale_c}
R_p2_sub _p2_sub GND {18367.4*scale_r}
.ends BranchLine90Coupler_IHP_SG13G2_THICK
