* Sizing-aware lumped SPICE subcircuit for FractalMeanderTile_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt FractalMeanderTile_PCB_FR4_2L W E GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc W _s_dc {0.0158*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.0927*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0037n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.3476*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0035n*scale_l}
L_s _s_sk2 E {8.3631n*scale_l}
Cp W E {449.06f*scale_c}
C_p1_ox W GND {132.08f*scale_c}
C_p2_ox E GND {132.08f*scale_c}
.ends FractalMeanderTile_PCB_FR4_2L
