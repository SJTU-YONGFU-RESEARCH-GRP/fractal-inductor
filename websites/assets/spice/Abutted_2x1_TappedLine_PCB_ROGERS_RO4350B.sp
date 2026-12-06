* Sizing-aware lumped SPICE subcircuit for Abutted_2x1_TappedLine (PCB_ROGERS_RO4350B)
* Topology kind: tapped | Cell: 200000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x1_TappedLine_PCB_ROGERS_RO4350B P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.0075*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {18.5125*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.1356n*scale_l}
L_h1 _h1_sk1 P2 {1.69137n*scale_l}
R_h2_dc P2 _h2_dc {0.0075*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {18.5125*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.1356n*scale_l}
L_h2 _h2_sk1 P3 {1.69137n*scale_l}
K_sym L_h1 L_h2 0.35
R_tap2 P2 P4 {0.05*scale_r}
.ends Abutted_2x1_TappedLine_PCB_ROGERS_RO4350B
