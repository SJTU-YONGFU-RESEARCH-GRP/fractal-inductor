* Sizing-aware lumped SPICE subcircuit for InterleavedTransformer_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt InterleavedTransformer_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0081*scale_r}
L_pri _pri_dc P1_N {11.2092n*scale_l}
R_sec_dc P2_P _sec_dc {0.0082*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {17.8072*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {1.6814n*scale_l}
L_sec _sec_sk1 P2_N {5.3939n*scale_l}
K_pri_sec L_pri L_sec 0.585
Cp1 P1_P P1_N {136.23f*scale_c}
Cp2 P2_P P2_N {172.54f*scale_c}
Ciw_p P1_P P2_P {0.05f*scale_c}
Ciw_n P1_N P2_N {0.05f*scale_c}
C_p1a_ox P1_P GND {0.05f*scale_c}
C_p1b_ox P1_N GND {0.05f*scale_c}
C_p2a_ox P2_P GND {0.05f*scale_c}
C_p2b_ox P2_N GND {0.05f*scale_c}
.ends InterleavedTransformer_PCB_FR4_2L
