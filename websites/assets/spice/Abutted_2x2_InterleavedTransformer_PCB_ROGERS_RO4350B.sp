* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_InterleavedTransformer (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 8000.0x8000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_InterleavedTransformer_PCB_ROGERS_RO4350B P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {0.1354*scale_r}
L_pri _pri_dc P2 {19.9434n*scale_l}
R_sec_dc P3 _sec_dc {1.3299*scale_r}
L_sec _sec_dc P4 {17.0022n*scale_l}
K_pri_sec L_pri L_sec 0.695
Cp1 P1 P2 {64.24f*scale_c}
Cp2 P3 P4 {49.67f*scale_c}
Ciw_p P1 P3 {329.07f*scale_c}
Ciw_n P2 P4 {329.07f*scale_c}
C_p1a_ox P1 GND {104.83f*scale_c}
C_p1b_ox P2 GND {104.83f*scale_c}
C_p2a_ox P3 GND {216.18f*scale_c}
C_p2b_ox P4 GND {216.18f*scale_c}
.ends Abutted_2x2_InterleavedTransformer_PCB_ROGERS_RO4350B
