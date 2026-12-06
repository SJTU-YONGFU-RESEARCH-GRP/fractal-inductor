* Sizing-aware lumped SPICE subcircuit for DiffStackedInductor_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: tapped | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DiffStackedInductor_PCB_ROGERS_RO4350B P1 P2 CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.03455*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {0.7259*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.0961n*scale_l}
L_h1 _h1_sk1 CT {5.43967n*scale_l}
R_h2_dc CT _h2_dc {0.03455*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {0.7259*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.0961n*scale_l}
L_h2 _h2_sk1 P2 {5.43967n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {40.53f*scale_c}
C_p1_ox P1 GND {32.11f*scale_c}
C_p2_ox P2 GND {32.11f*scale_c}
C_ct_ox CT GND {16.055f*scale_c}
.ends DiffStackedInductor_PCB_ROGERS_RO4350B
