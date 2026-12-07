* Sizing-aware lumped SPICE subcircuit for DualBandNestedInductor_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: tapped | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DualBandNestedInductor_PCB_ROGERS_RO4350B P1 P2 TAP_MID GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {8.1997*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {44.5307*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {25n*scale_l}
L_h1 _h1_sk1 TAP_MID {185.185n*scale_l}
R_h2_dc TAP_MID _h2_dc {8.1997*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {44.5307*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {25n*scale_l}
L_h2 _h2_sk1 P2 {185.185n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {0.05f*scale_c}
C_p1_ox P1 GND {0.05f*scale_c}
C_p2_ox P2 GND {0.05f*scale_c}
C_ct_ox TAP_MID GND {0.025f*scale_c}
.ends DualBandNestedInductor_PCB_ROGERS_RO4350B
