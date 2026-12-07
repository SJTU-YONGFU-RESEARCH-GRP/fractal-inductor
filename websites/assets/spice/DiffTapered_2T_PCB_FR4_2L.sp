* Sizing-aware lumped SPICE subcircuit for DiffTapered_2T_octagonal (PCB_FR4_2L)
* Topology kind: tapped | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DiffTapered_2T_PCB_FR4_2L P1 P2 CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.0771*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {0.44895*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.01785n*scale_l}
R_h1_sk2 _h1_sk1 _h1_sk2 {1.6836*scale_r}
L_h1_sk2 _h1_sk1 _h1_sk2 {0.01675n*scale_l}
L_h1 _h1_sk2 CT {367.874n*scale_l}
R_h2_dc CT _h2_dc {0.0771*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {0.44895*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.01785n*scale_l}
R_h2_sk2 _h2_sk1 _h2_sk2 {1.6836*scale_r}
L_h2_sk2 _h2_sk1 _h2_sk2 {0.01675n*scale_l}
L_h2 _h2_sk2 P2 {367.874n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {65362.8f*scale_c}
C_p1_ox P1 GND {19224.3f*scale_c}
C_p2_ox P2 GND {19224.3f*scale_c}
C_ct_ox CT GND {9612.17f*scale_c}
.ends DiffTapered_2T_PCB_FR4_2L
