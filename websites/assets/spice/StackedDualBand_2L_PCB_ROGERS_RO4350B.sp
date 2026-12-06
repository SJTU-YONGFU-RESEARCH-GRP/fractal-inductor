* Sizing-aware lumped SPICE subcircuit for StackedDualBand_2L_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: tapped | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StackedDualBand_2L_PCB_ROGERS_RO4350B P1 P2 TAP GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.12565*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {0.73485*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.02925n*scale_l}
R_h1_sk2 _h1_sk1 _h1_sk2 {2.75565*scale_r}
L_h1_sk2 _h1_sk1 _h1_sk2 {0.0274n*scale_l}
L_h1 _h1_sk2 TAP {703.528n*scale_l}
R_h2_dc TAP _h2_dc {0.12565*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {0.73485*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.02925n*scale_l}
R_h2_sk2 _h2_sk1 _h2_sk2 {2.75565*scale_r}
L_h2_sk2 _h2_sk1 _h2_sk2 {0.0274n*scale_l}
L_h2 _h2_sk2 P2 {703.528n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {96948.9f*scale_c}
C_p1_ox P1 GND {28514.4f*scale_c}
C_p2_ox P2 GND {28514.4f*scale_c}
C_ct_ox TAP GND {14257.2f*scale_c}
.ends StackedDualBand_2L_PCB_ROGERS_RO4350B
