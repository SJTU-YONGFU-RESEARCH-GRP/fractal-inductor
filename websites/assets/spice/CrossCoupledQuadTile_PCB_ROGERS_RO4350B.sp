* Sizing-aware lumped SPICE subcircuit for CrossCoupledQuadTile_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt CrossCoupledQuadTile_PCB_ROGERS_RO4350B N0 E0 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc N0 _s_dc {0.0487*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.2841*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0113n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {1.0652*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0106n*scale_l}
L_s _s_sk2 E0 {184.323n*scale_l}
Cp N0 E0 {18726.2f*scale_c}
C_p1_ox N0 GND {5507.71f*scale_c}
C_p2_ox E0 GND {5507.71f*scale_c}
.ends CrossCoupledQuadTile_PCB_ROGERS_RO4350B
