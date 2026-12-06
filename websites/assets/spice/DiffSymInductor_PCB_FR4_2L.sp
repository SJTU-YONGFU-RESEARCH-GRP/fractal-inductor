* Sizing-aware lumped SPICE subcircuit for DiffSymInductor_octagonal (PCB_FR4_2L)
* Topology kind: tapped | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DiffSymInductor_PCB_FR4_2L P1 P2 CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.0005*scale_r}
L_h1 _h1_dc CT {8.82689n*scale_l}
R_h2_dc CT _h2_dc {0.0005*scale_r}
L_h2 _h2_dc P2 {8.82689n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {0.05f*scale_c}
C_p1_ox P1 GND {82.89f*scale_c}
C_p2_ox P2 GND {82.89f*scale_c}
C_ct_ox CT GND {41.445f*scale_c}
.ends DiffSymInductor_PCB_FR4_2L
