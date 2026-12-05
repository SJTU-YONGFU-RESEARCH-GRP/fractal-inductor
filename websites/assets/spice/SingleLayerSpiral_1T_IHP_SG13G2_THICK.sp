* Sizing-aware lumped SPICE subcircuit for SingleLayerSpiral_1T_octagonal (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt SingleLayerSpiral_1T_IHP_SG13G2_THICK P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.3726*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.3298*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0108n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.2489*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0027n*scale_l}
L_s _s_sk2 P2 {0.1608n*scale_l}
Cp P1 P2 {5.23f*scale_c}
C_p1_ox P1 _p1_sub {8.25f*scale_c}
R_p1_sub _p1_sub GND {3539.5*scale_r}
C_p2_ox P2 _p2_sub {8.25f*scale_c}
R_p2_sub _p2_sub GND {3539.5*scale_r}
.ends SingleLayerSpiral_1T_IHP_SG13G2_THICK
