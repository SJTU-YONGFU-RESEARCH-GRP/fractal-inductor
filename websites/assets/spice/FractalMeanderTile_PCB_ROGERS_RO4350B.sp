* Sizing-aware lumped SPICE subcircuit for FractalMeanderTile_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt FractalMeanderTile_PCB_ROGERS_RO4350B W E GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc W _s_dc {0.0952*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.5571*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0222n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {2.0892*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0208n*scale_l}
L_s _s_sk2 E {204.669n*scale_l}
Cp W E {36704.1f*scale_c}
C_p1_ox W GND {10795.3f*scale_c}
C_p2_ox E GND {10795.3f*scale_c}
.ends FractalMeanderTile_PCB_ROGERS_RO4350B
