* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_InterleavedTransformer (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 200000.0x200000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_InterleavedTransformer_PCB_FR4_2L P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {0.5462*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.2222*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {16.4617n*scale_l}
L_pri _pri_sk1 P2 {332.432n*scale_l}
R_sec_dc P3 _sec_dc {0.0383*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.2222*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {43.1971n*scale_l}
L_sec _sec_sk1 P4 {867.139n*scale_l}
K_pri_sec L_pri L_sec 0.978
Cp1 P1 P2 {199.79f*scale_c}
Cp2 P3 P4 {109.27f*scale_c}
Ciw_p P1 P3 {216.86f*scale_c}
Ciw_n P2 P4 {216.86f*scale_c}
C_p1a_ox P1 GND {19.01f*scale_c}
C_p1b_ox P2 GND {19.01f*scale_c}
C_p2a_ox P3 GND {8.55f*scale_c}
C_p2b_ox P4 GND {8.55f*scale_c}
.ends Abutted_2x2_InterleavedTransformer_PCB_FR4_2L
