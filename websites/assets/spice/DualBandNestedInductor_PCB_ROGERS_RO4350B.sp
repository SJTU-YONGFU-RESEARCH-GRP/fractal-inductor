* Sizing-aware lumped SPICE subcircuit for DualBandNestedInductor_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: tapped | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DualBandNestedInductor_PCB_ROGERS_RO4350B P1 P2 TAP_MID GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.01745*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {0.0903*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.0036n*scale_l}
R_h1_sk2 _h1_sk1 _h1_sk2 {0.33865*scale_r}
L_h1_sk2 _h1_sk1 _h1_sk2 {0.00335n*scale_l}
L_h1 _h1_sk2 TAP_MID {5.2647n*scale_l}
R_h2_dc TAP_MID _h2_dc {0.01745*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {0.0903*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.0036n*scale_l}
R_h2_sk2 _h2_sk1 _h2_sk2 {0.33865*scale_r}
L_h2_sk2 _h2_sk1 _h2_sk2 {0.00335n*scale_l}
L_h2 _h2_sk2 P2 {5.2647n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {476.55f*scale_c}
C_p1_ox P1 GND {140.16f*scale_c}
C_p2_ox P2 GND {140.16f*scale_c}
C_ct_ox TAP_MID GND {70.08f*scale_c}
.ends DualBandNestedInductor_PCB_ROGERS_RO4350B
