* Sizing-aware lumped SPICE subcircuit for MeanderedSerpentineInductor_manhattan (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt MeanderedSerpentineInductor_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.05125*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {0.42315*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {0.21505n*scale_l}
L_sa _sa_sk1 _mid {35.0829n*scale_l}
R_sb_dc _mid _sb_dc {0.05125*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {0.42315*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {0.21505n*scale_l}
L_sb _sb_sk1 P2 {56.3673n*scale_l}
Cp1 P1 _mid {1185.14f*scale_c}
Cp2 _mid P2 {1185.14f*scale_c}
C_mid _mid GND {1496.36f*scale_c}
C_p1_ox P1 GND {0.05f*scale_c}
C_p2_ox P2 GND {0.05f*scale_c}
.ends MeanderedSerpentineInductor_PCB_FR4_2L
