* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_BroadsideTransformer (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 8000.0x8000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_BroadsideTransformer_PCB_ROGERS_RO4350B P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {0.001*scale_r}
L_pri _pri_dc P2 {22.7535n*scale_l}
R_sec_dc P3 _sec_dc {12.6806*scale_r}
L_sec _sec_dc P4 {24.5487n*scale_l}
K_pri_sec L_pri L_sec 0.67
Cp1 P1 P2 {51.8f*scale_c}
Cp2 P3 P4 {0.05f*scale_c}
Ciw_p P1 P3 {227.34f*scale_c}
Ciw_n P2 P4 {227.34f*scale_c}
C_p1a_ox P1 GND {81.16f*scale_c}
C_p1b_ox P2 GND {81.16f*scale_c}
C_p2a_ox P3 GND {395.78f*scale_c}
C_p2b_ox P4 GND {395.78f*scale_c}
.ends Abutted_2x2_BroadsideTransformer_PCB_ROGERS_RO4350B
