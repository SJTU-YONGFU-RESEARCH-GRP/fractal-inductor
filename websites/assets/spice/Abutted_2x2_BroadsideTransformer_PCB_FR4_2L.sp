* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_BroadsideTransformer (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 12000.0x12000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_BroadsideTransformer_PCB_FR4_2L P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {0.0072*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.3845*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {1.6095n*scale_l}
L_pri _pri_sk1 P2 {33.1321n*scale_l}
R_sec_dc P3 _sec_dc {0.0072*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.3845*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {1.6777n*scale_l}
L_sec _sec_sk1 P4 {34.4955n*scale_l}
K_pri_sec L_pri L_sec 0.614
Cp1 P1 P2 {103.54f*scale_c}
Cp2 P3 P4 {165.83f*scale_c}
Ciw_p P1 P3 {530.54f*scale_c}
Ciw_n P2 P4 {530.54f*scale_c}
C_p1a_ox P1 GND {133.49f*scale_c}
C_p1b_ox P2 GND {133.49f*scale_c}
C_p2a_ox P3 GND {95.95f*scale_c}
C_p2b_ox P4 GND {95.95f*scale_c}
.ends Abutted_2x2_BroadsideTransformer_PCB_FR4_2L
