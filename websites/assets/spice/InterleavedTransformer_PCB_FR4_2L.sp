* Sizing-aware lumped SPICE subcircuit for InterleavedTransformer_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt InterleavedTransformer_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {1.2988*scale_r}
L_pri _pri_dc P1_N {305.862n*scale_l}
R_sec_dc P2_P _sec_dc {0.0182*scale_r}
L_sec _sec_dc P2_N {203.453n*scale_l}
K_pri_sec L_pri L_sec 0.727
Cp1 P1_P P1_N {1554.5f*scale_c}
Cp2 P2_P P2_N {3074.65f*scale_c}
Ciw_p P1_P P2_P {1f*scale_c}
Ciw_n P1_N P2_N {1f*scale_c}
C_p1a_ox P1_P GND {1805.41f*scale_c}
C_p1b_ox P1_N GND {1805.41f*scale_c}
C_p2a_ox P2_P GND {2536.76f*scale_c}
C_p2b_ox P2_N GND {2536.76f*scale_c}
.ends InterleavedTransformer_PCB_FR4_2L
