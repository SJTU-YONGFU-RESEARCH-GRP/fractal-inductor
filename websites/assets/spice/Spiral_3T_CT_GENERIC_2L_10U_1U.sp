* Sizing-aware lumped SPICE subcircuit for Spiral_3T_CT_octagonal (GENERIC_2L_10U_1U)
* Topology kind: tapped | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Spiral_3T_CT_GENERIC_2L_10U_1U P1 P2 CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {7.6209*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {0.0001*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {20.7132n*scale_l}
L_h1 _h1_sk1 CT {11.9703n*scale_l}
R_h2_dc CT _h2_dc {7.6209*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {0.0001*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {20.7132n*scale_l}
L_h2 _h2_sk1 P2 {11.9703n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {3875.46f*scale_c}
C_p1_ox P1 GND {0.06f*scale_c}
C_p2_ox P2 GND {0.06f*scale_c}
C_ct_ox CT GND {0.03f*scale_c}
.ends Spiral_3T_CT_GENERIC_2L_10U_1U
