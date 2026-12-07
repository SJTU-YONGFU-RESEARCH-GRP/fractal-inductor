* Sizing-aware lumped SPICE subcircuit for Spiral_3T_CT_octagonal (IHP_SG13G2_THICK)
* Topology kind: tapped | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Spiral_3T_CT_IHP_SG13G2_THICK P1 P2 CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {5.72655*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {2.54075*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.73075n*scale_l}
L_h1 _h1_sk1 CT {11.6111n*scale_l}
R_h2_dc CT _h2_dc {5.72655*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {2.54075*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.73075n*scale_l}
L_h2 _h2_sk1 P2 {11.6111n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {0.05f*scale_c}
C_p1_ox P1 GND {92.38f*scale_c}
C_p2_ox P2 GND {92.38f*scale_c}
C_ct_ox CT GND {46.19f*scale_c}
.ends Spiral_3T_CT_IHP_SG13G2_THICK
