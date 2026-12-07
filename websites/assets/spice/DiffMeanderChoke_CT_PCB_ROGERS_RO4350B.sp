* Sizing-aware lumped SPICE subcircuit for DiffMeanderChoke_CT_manhattan (PCB_ROGERS_RO4350B)
* Topology kind: tapped | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DiffMeanderChoke_CT_PCB_ROGERS_RO4350B P1 P2 CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.0746*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {0.4365*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.00075n*scale_l}
R_h1_sk2 _h1_sk1 _h1_sk2 {1.63695*scale_r}
L_h1_sk2 _h1_sk1 _h1_sk2 {0.0005n*scale_l}
L_h1 _h1_sk2 CT {0.0037037n*scale_l}
R_h2_dc CT _h2_dc {0.0746*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {0.4365*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.00075n*scale_l}
R_h2_sk2 _h2_sk1 _h2_sk2 {1.63695*scale_r}
L_h2_sk2 _h2_sk1 _h2_sk2 {0.0005n*scale_l}
L_h2 _h2_sk2 P2 {0.0037037n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {57590.6f*scale_c}
C_p1_ox P1 GND {16938.4f*scale_c}
C_p2_ox P2 GND {16938.4f*scale_c}
C_ct_ox CT GND {8469.2f*scale_c}
.ends DiffMeanderChoke_CT_PCB_ROGERS_RO4350B
