* Sizing-aware lumped SPICE subcircuit for QuadrupoleDiffInductor_octagonal (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt QuadrupoleDiffInductor_IHP_SG13G2_THICK P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {1.82*scale_r}
R_s_sk1 _s_dc _s_sk1 {194.529*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0006n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {956.249*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0022n*scale_l}
L_s _s_sk2 P2 {0.1613n*scale_l}
Cp P1 P2 {0.17f*scale_c}
C_p1_ox P1 _p1_sub {19580.2f*scale_c}
R_p1_sub _p1_sub GND {10324.5*scale_r}
C_p2_ox P2 _p2_sub {19580.2f*scale_c}
R_p2_sub _p2_sub GND {10324.5*scale_r}
.ends QuadrupoleDiffInductor_IHP_SG13G2_THICK
