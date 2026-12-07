* Sizing-aware lumped SPICE subcircuit for DiffMeanderChoke_CT_manhattan (PCB_FR4_2L)
* Topology kind: tapped | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DiffMeanderChoke_CT_PCB_FR4_2L P1 P2 CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.0956*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {0.31575*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.41525n*scale_l}
L_h1 _h1_sk1 CT {50.4174n*scale_l}
R_h2_dc CT _h2_dc {0.0956*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {0.31575*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.41525n*scale_l}
L_h2 _h2_sk1 P2 {50.4174n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {33278.5f*scale_c}
C_p1_ox P1 GND {593.14f*scale_c}
C_p2_ox P2 GND {593.14f*scale_c}
C_ct_ox CT GND {296.57f*scale_c}
.ends DiffMeanderChoke_CT_PCB_FR4_2L
