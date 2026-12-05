* Sizing-aware lumped SPICE subcircuit for FractalMeanderTile_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt FractalMeanderTile_PCB_ROGERS_RO4350B W E GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc W _s_dc {0.0157*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.0919*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0037n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.3446*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0034n*scale_l}
L_s _s_sk2 E {5.4742n*scale_l}
Cp W E {240.63f*scale_c}
C_p1_ox W GND {70.77f*scale_c}
C_p2_ox E GND {70.77f*scale_c}
.ends FractalMeanderTile_PCB_ROGERS_RO4350B
