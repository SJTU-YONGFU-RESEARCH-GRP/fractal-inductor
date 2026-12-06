* Sizing-aware lumped SPICE subcircuit for Spiral_3T_CT_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: tapped | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Spiral_3T_CT_PCB_ROGERS_RO4350B P1 P2 CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.0192*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {0.1007*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.004n*scale_l}
R_h1_sk2 _h1_sk1 _h1_sk2 {0.37755*scale_r}
L_h1_sk2 _h1_sk1 _h1_sk2 {0.00375n*scale_l}
L_h1 _h1_sk2 CT {6.83641n*scale_l}
R_h2_dc CT _h2_dc {0.0192*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {0.1007*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.004n*scale_l}
R_h2_sk2 _h2_sk1 _h2_sk2 {0.37755*scale_r}
L_h2_sk2 _h2_sk1 _h2_sk2 {0.00375n*scale_l}
L_h2 _h2_sk2 P2 {6.83641n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {531.34f*scale_c}
C_p1_ox P1 GND {156.28f*scale_c}
C_p2_ox P2 GND {156.28f*scale_c}
C_ct_ox CT GND {78.14f*scale_c}
.ends Spiral_3T_CT_PCB_ROGERS_RO4350B
