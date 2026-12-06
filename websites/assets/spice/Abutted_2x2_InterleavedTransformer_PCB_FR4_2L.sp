* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_InterleavedTransformer (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 200000.0x200000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_InterleavedTransformer_PCB_FR4_2L P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {0.0391*scale_r}
L_pri _pri_dc P2 {332.403n*scale_l}
R_sec_dc P3 _sec_dc {0.0383*scale_r}
L_sec _sec_dc P4 {844.874n*scale_l}
K_pri_sec L_pri L_sec 0.978
Cp1 P1 P2 {196.7f*scale_c}
Cp2 P3 P4 {107.75f*scale_c}
Ciw_p P1 P3 {219.74f*scale_c}
Ciw_n P2 P4 {219.74f*scale_c}
C_p1a_ox P1 GND {19.12f*scale_c}
C_p1b_ox P2 GND {19.12f*scale_c}
C_p2a_ox P3 GND {8.8f*scale_c}
C_p2b_ox P4 GND {8.8f*scale_c}
.ends Abutted_2x2_InterleavedTransformer_PCB_FR4_2L
