* Sizing-aware lumped SPICE subcircuit for DiffStackedInductor_octagonal (GENERIC_2L_10U_1U)
* Topology kind: tapped | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DiffStackedInductor_GENERIC_2L_10U_1U P1 P2 CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {2.6491*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {1.88495*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.23785n*scale_l}
L_h1 _h1_sk1 CT {6.35844n*scale_l}
R_h2_dc CT _h2_dc {2.6491*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {1.88495*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.23785n*scale_l}
L_h2 _h2_sk1 P2 {6.35844n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {0.05f*scale_c}
C_p1_ox P1 GND {35.62f*scale_c}
C_p2_ox P2 GND {35.62f*scale_c}
C_ct_ox CT GND {17.81f*scale_c}
.ends DiffStackedInductor_GENERIC_2L_10U_1U
