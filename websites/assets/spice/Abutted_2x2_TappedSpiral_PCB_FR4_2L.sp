* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_TappedSpiral (PCB_FR4_2L)
* Topology kind: tapped | Cell: 200000.0x200000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_TappedSpiral_PCB_FR4_2L P1 P2 P3 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {5.7109*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {8.00365*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {25n*scale_l}
L_h1 _h1_sk1 P3 {222.222n*scale_l}
R_h2_dc P3 _h2_dc {5.7109*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {8.00365*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {25n*scale_l}
L_h2 _h2_sk1 P2 {222.222n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {35.28f*scale_c}
C_p1_ox P1 GND {1117.67f*scale_c}
C_p2_ox P2 GND {1117.67f*scale_c}
C_ct_ox P3 GND {558.835f*scale_c}
.ends Abutted_2x2_TappedSpiral_PCB_FR4_2L
