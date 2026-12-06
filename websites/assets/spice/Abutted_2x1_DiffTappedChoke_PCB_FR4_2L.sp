* Sizing-aware lumped SPICE subcircuit for Abutted_2x1_DiffTappedChoke (PCB_FR4_2L)
* Topology kind: tapped | Cell: 12000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x1_DiffTappedChoke_PCB_FR4_2L P1 P2 P3 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.0311*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {0.5244*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.11015n*scale_l}
L_h1 _h1_sk1 P2 {6.90704n*scale_l}
R_h2_dc P2 _h2_dc {0.0311*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {0.5244*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.11015n*scale_l}
L_h2 _h2_sk1 P3 {6.90704n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P3 {11.02f*scale_c}
C_p1_ox P1 GND {50f*scale_c}
C_p2_ox P3 GND {50f*scale_c}
C_ct_ox P2 GND {25f*scale_c}
.ends Abutted_2x1_DiffTappedChoke_PCB_FR4_2L
