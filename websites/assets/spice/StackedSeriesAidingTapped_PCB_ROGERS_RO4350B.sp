* Sizing-aware lumped SPICE subcircuit for StackedSeriesAidingTapped_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: tapped | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StackedSeriesAidingTapped_PCB_ROGERS_RO4350B P1 P2 TAP_MID GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.09565*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {0.55935*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.02225n*scale_l}
R_h1_sk2 _h1_sk1 _h1_sk2 {2.0976*scale_r}
L_h1_sk2 _h1_sk1 _h1_sk2 {0.02085n*scale_l}
L_h1 _h1_sk2 TAP_MID {1339.35n*scale_l}
R_h2_dc TAP_MID _h2_dc {0.09565*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {0.55935*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.02225n*scale_l}
R_h2_sk2 _h2_sk1 _h2_sk2 {2.0976*scale_r}
L_h2_sk2 _h2_sk1 _h2_sk2 {0.02085n*scale_l}
L_h2 _h2_sk2 P2 {1339.35n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {73797f*scale_c}
C_p1_ox P1 GND {21705f*scale_c}
C_p2_ox P2 GND {21705f*scale_c}
C_ct_ox TAP_MID GND {10852.5f*scale_c}
.ends StackedSeriesAidingTapped_PCB_ROGERS_RO4350B
