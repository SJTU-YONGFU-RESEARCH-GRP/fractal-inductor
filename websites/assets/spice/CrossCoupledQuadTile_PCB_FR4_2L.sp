* Sizing-aware lumped SPICE subcircuit for CrossCoupledQuadTile_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt CrossCoupledQuadTile_PCB_FR4_2L N0 E0 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc N0 _s_dc {0.049*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.2841*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0113n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {1.0652*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0106n*scale_l}
L_s _s_sk2 E0 {184.304n*scale_l}
Cp N0 E0 {15397f*scale_c}
C_p1_ox N0 GND {4528.54f*scale_c}
C_p2_ox E0 GND {4528.54f*scale_c}
.ends CrossCoupledQuadTile_PCB_FR4_2L
