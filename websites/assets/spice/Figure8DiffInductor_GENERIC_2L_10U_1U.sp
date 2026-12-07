* Sizing-aware lumped SPICE subcircuit for Figure8DiffInductor_octagonal (GENERIC_2L_10U_1U)
* Topology kind: tapped | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Figure8DiffInductor_GENERIC_2L_10U_1U P1 P2 CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {1.1178*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {12.5013*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.36755n*scale_l}
L_h1 _h1_sk1 CT {1.13626n*scale_l}
R_h2_dc CT _h2_dc {1.1178*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {12.5013*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.36755n*scale_l}
L_h2 _h2_sk1 P2 {1.13626n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {226.86f*scale_c}
C_p1_ox P1 GND {0.05f*scale_c}
C_p2_ox P2 GND {0.05f*scale_c}
C_ct_ox CT GND {0.025f*scale_c}
.ends Figure8DiffInductor_GENERIC_2L_10U_1U
