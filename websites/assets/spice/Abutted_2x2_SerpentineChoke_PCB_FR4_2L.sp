* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_SerpentineChoke (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 12000.0x12000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_SerpentineChoke_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.0436*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.2553*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0102n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.9573*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0095n*scale_l}
L_s _s_sk2 P2 {30.6155n*scale_l}
Cp P1 P2 {1239.19f*scale_c}
C_p1_ox P1 GND {364.47f*scale_c}
C_p2_ox P2 GND {364.47f*scale_c}
.ends Abutted_2x2_SerpentineChoke_PCB_FR4_2L
