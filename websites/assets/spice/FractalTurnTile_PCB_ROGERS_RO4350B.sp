* Sizing-aware lumped SPICE subcircuit for FractalTurnTile_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt FractalTurnTile_PCB_ROGERS_RO4350B W S GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc W _s_dc {0.0122*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.0714*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0028n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.2678*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0027n*scale_l}
L_s _s_sk2 S {5.1147n*scale_l}
Cp W S {187.29f*scale_c}
C_p1_ox W GND {55.09f*scale_c}
C_p2_ox S GND {55.09f*scale_c}
.ends FractalTurnTile_PCB_ROGERS_RO4350B
