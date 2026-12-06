* Sizing-aware lumped SPICE subcircuit for SlowWaveStubTile_octagonal (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt SlowWaveStubTile_IHP_SG13G2_THICK N0 E0 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc N0 _s_dc {0.32*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.05*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.002n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.114*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0011n*scale_l}
L_s _s_sk2 E0 {0.1315n*scale_l}
Cp N0 E0 {2.04f*scale_c}
C_p1_ox N0 _p1_sub {8.15f*scale_c}
R_p1_sub _p1_sub GND {1250*scale_r}
C_p2_ox E0 _p2_sub {8.15f*scale_c}
R_p2_sub _p2_sub GND {1250*scale_r}
.ends SlowWaveStubTile_IHP_SG13G2_THICK
