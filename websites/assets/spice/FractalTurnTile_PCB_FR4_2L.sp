* Sizing-aware lumped SPICE subcircuit for FractalTurnTile_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt FractalTurnTile_PCB_FR4_2L W S GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc W _s_dc {0.0719*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.4206*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0167n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {1.5772*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0157n*scale_l}
L_s _s_sk2 S {242.273n*scale_l}
Cp W S {22787.9f*scale_c}
C_p1_ox W GND {6702.33f*scale_c}
C_p2_ox S GND {6702.33f*scale_c}
.ends FractalTurnTile_PCB_FR4_2L
