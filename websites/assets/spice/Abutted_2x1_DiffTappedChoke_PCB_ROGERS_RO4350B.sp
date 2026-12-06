* Sizing-aware lumped SPICE subcircuit for Abutted_2x1_DiffTappedChoke (PCB_ROGERS_RO4350B)
* Topology kind: tapped | Cell: 8000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x1_DiffTappedChoke_PCB_ROGERS_RO4350B P1 P2 P3 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.01395*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {0.0756*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.003n*scale_l}
R_h1_sk2 _h1_sk1 _h1_sk2 {0.28355*scale_r}
L_h1_sk2 _h1_sk1 _h1_sk2 {0.0028n*scale_l}
L_h1 _h1_sk2 P2 {4.63544n*scale_l}
R_h2_dc P2 _h2_dc {0.01395*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {0.0756*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.003n*scale_l}
R_h2_sk2 _h2_sk1 _h2_sk2 {0.28355*scale_r}
L_h2_sk2 _h2_sk1 _h2_sk2 {0.0028n*scale_l}
L_h2 _h2_sk2 P3 {4.63544n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P3 {397.64f*scale_c}
C_p1_ox P1 GND {116.95f*scale_c}
C_p2_ox P3 GND {116.95f*scale_c}
C_ct_ox P2 GND {58.475f*scale_c}
.ends Abutted_2x1_DiffTappedChoke_PCB_ROGERS_RO4350B
