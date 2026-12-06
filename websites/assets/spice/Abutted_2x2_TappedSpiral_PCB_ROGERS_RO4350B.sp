* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_TappedSpiral (PCB_ROGERS_RO4350B)
* Topology kind: tapped | Cell: 8000.0x8000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_TappedSpiral_PCB_ROGERS_RO4350B P1 P2 P3 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.0199*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {6.5694*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.508n*scale_l}
L_h1 _h1_sk1 P3 {7.61767n*scale_l}
R_h2_dc P3 _h2_dc {0.0199*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {6.5694*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.508n*scale_l}
L_h2 _h2_sk1 P2 {7.61767n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {99.38f*scale_c}
C_p1_ox P1 GND {63.2f*scale_c}
C_p2_ox P2 GND {63.2f*scale_c}
C_ct_ox P3 GND {31.6f*scale_c}
.ends Abutted_2x2_TappedSpiral_PCB_ROGERS_RO4350B
