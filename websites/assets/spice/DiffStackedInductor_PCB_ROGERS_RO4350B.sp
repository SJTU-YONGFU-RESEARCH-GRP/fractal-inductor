* Sizing-aware lumped SPICE subcircuit for DiffStackedInductor_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: tapped | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DiffStackedInductor_PCB_ROGERS_RO4350B P1 P2 CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.01615*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {0.0827*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.0033n*scale_l}
R_h1_sk2 _h1_sk1 _h1_sk2 {0.3102*scale_r}
L_h1_sk2 _h1_sk1 _h1_sk2 {0.0031n*scale_l}
L_h1 _h1_sk2 CT {5.11541n*scale_l}
R_h2_dc CT _h2_dc {0.01615*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {0.0827*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.0033n*scale_l}
R_h2_sk2 _h2_sk1 _h2_sk2 {0.3102*scale_r}
L_h2_sk2 _h2_sk1 _h2_sk2 {0.0031n*scale_l}
L_h2 _h2_sk2 P2 {5.11541n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {435.81f*scale_c}
C_p1_ox P1 GND {128.18f*scale_c}
C_p2_ox P2 GND {128.18f*scale_c}
C_ct_ox CT GND {64.09f*scale_c}
.ends DiffStackedInductor_PCB_ROGERS_RO4350B
