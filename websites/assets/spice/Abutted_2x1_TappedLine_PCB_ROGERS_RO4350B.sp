* Sizing-aware lumped SPICE subcircuit for Abutted_2x1_TappedLine (PCB_ROGERS_RO4350B)
* Topology kind: tapped | Cell: 8000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x1_TappedLine_PCB_ROGERS_RO4350B P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.0095*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {0.04385*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.00175n*scale_l}
R_h1_sk2 _h1_sk1 _h1_sk2 {0.1645*scale_r}
L_h1_sk2 _h1_sk1 _h1_sk2 {0.00165n*scale_l}
L_h1 _h1_sk2 P2 {2.43363n*scale_l}
R_h2_dc P2 _h2_dc {0.0095*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {0.04385*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.00175n*scale_l}
R_h2_sk2 _h2_sk1 _h2_sk2 {0.1645*scale_r}
L_h2_sk2 _h2_sk1 _h2_sk2 {0.00165n*scale_l}
L_h2 _h2_sk2 P3 {2.43363n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P3 {231.52f*scale_c}
C_p1_ox P1 GND {68.09f*scale_c}
C_p2_ox P3 GND {68.09f*scale_c}
C_ct_ox P2 GND {34.045f*scale_c}
R_tap2 P2 P4 {0.05*scale_r}
.ends Abutted_2x1_TappedLine_PCB_ROGERS_RO4350B
