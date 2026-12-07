* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_TappedSpiral (GENERIC_2L_10U_1U)
* Topology kind: tapped | Cell: 2000.0x2000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_TappedSpiral_GENERIC_2L_10U_1U P1 P2 P3 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {1.73035*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {100*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {2.71835n*scale_l}
L_h1 _h1_sk1 P3 {2.87248n*scale_l}
R_h2_dc P3 _h2_dc {1.73035*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {100*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {2.71835n*scale_l}
L_h2 _h2_sk1 P2 {2.87248n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {6.8f*scale_c}
C_p1_ox P1 GND {25.45f*scale_c}
C_p2_ox P2 GND {25.45f*scale_c}
C_ct_ox P3 GND {12.725f*scale_c}
.ends Abutted_2x2_TappedSpiral_GENERIC_2L_10U_1U
