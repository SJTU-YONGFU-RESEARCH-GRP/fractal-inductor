* Sizing-aware lumped SPICE subcircuit for CrossCoupledQuadTile_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt CrossCoupledQuadTile_PCB_ROGERS_RO4350B N0 E0 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc N0 _s_dc {0.0127*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.0508*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.002n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.1905*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0019n*scale_l}
L_s _s_sk2 E0 {4.3219n*scale_l}
Cp N0 E0 {133.59f*scale_c}
C_p1_ox N0 GND {39.29f*scale_c}
C_p2_ox E0 GND {39.29f*scale_c}
.ends CrossCoupledQuadTile_PCB_ROGERS_RO4350B
