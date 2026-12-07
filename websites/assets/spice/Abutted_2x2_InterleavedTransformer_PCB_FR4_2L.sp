* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_InterleavedTransformer (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 200000.0x200000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_InterleavedTransformer_PCB_FR4_2L P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {11.3477*scale_r}
L_pri _pri_dc P2 {743.746n*scale_l}
R_sec_dc P3 _sec_dc {0.0383*scale_r}
L_sec _sec_dc P4 {622.672n*scale_l}
K_pri_sec L_pri L_sec 0.748
Cp2 P3 P4 {5663.08f*scale_c}
Ciw_p P1 P3 {7201.88f*scale_c}
Ciw_n P2 P4 {7201.88f*scale_c}
C_p1a_ox P1 _p1a_sub {2779.69f*scale_c}
R_p1a_sub _p1a_sub GND {17.5*scale_r}
C_p1b_ox P2 _p1b_sub {2779.69f*scale_c}
R_p1b_sub _p1b_sub GND {17.5*scale_r}
C_p2a_ox P3 _p2a_sub {894.59f*scale_c}
R_p2a_sub _p2a_sub GND {17.5*scale_r}
C_p2b_ox P4 _p2b_sub {894.59f*scale_c}
R_p2b_sub _p2b_sub GND {17.5*scale_r}
.ends Abutted_2x2_InterleavedTransformer_PCB_FR4_2L
