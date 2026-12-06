* Sizing-aware lumped SPICE subcircuit for StackedDiffSymInductor_octagonal (PCB_FR4_2L)
* Topology kind: tapped | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StackedDiffSymInductor_PCB_FR4_2L P1 P2 CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.0005*scale_r}
L_h1 _h1_dc CT {7.58241n*scale_l}
R_h2_dc CT _h2_dc {0.0005*scale_r}
L_h2 _h2_dc P2 {7.58241n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {0.05f*scale_c}
C_p1_ox P1 GND {32.36f*scale_c}
C_p2_ox P2 GND {32.36f*scale_c}
C_ct_ox CT GND {16.18f*scale_c}
.ends StackedDiffSymInductor_PCB_FR4_2L
