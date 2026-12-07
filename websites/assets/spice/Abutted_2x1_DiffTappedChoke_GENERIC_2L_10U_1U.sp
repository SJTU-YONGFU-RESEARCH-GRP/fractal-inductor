* Sizing-aware lumped SPICE subcircuit for Abutted_2x1_DiffTappedChoke (GENERIC_2L_10U_1U)
* Topology kind: tapped | Cell: 2000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x1_DiffTappedChoke_GENERIC_2L_10U_1U P1 P2 P3 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {1.1456*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {100*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {1.6674n*scale_l}
L_h1 _h1_sk1 P2 {1.7243n*scale_l}
R_h2_dc P2 _h2_dc {1.1456*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {100*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {1.6674n*scale_l}
L_h2 _h2_sk1 P3 {1.7243n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P3 {0.05f*scale_c}
C_p1_ox P1 GND {26.29f*scale_c}
C_p2_ox P3 GND {26.29f*scale_c}
C_ct_ox P2 GND {13.145f*scale_c}
.ends Abutted_2x1_DiffTappedChoke_GENERIC_2L_10U_1U
