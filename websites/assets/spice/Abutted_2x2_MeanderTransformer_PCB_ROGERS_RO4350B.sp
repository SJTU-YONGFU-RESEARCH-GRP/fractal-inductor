* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_MeanderTransformer (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 200000.0x200000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_MeanderTransformer_PCB_ROGERS_RO4350B P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {0.1942*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {1.1357*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0452n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {4.2589*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0424n*scale_l}
L_pri _pri_sk2 P2 {756.762n*scale_l}
R_sec_dc P3 _sec_dc {0.1942*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {1.1357*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0452n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {4.2589*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0424n*scale_l}
L_sec _sec_sk2 P4 {756.762n*scale_l}
K_pri_sec L_pri L_sec 0.95
Cp1 P1 P2 {74859.7f*scale_c}
Cp2 P3 P4 {74859.7f*scale_c}
Ciw_p P1 P3 {32948.3f*scale_c}
Ciw_n P2 P4 {32948.3f*scale_c}
C_p1a_ox P1 GND {22017.6f*scale_c}
C_p1b_ox P2 GND {22017.6f*scale_c}
C_p2a_ox P3 GND {22017.6f*scale_c}
C_p2b_ox P4 GND {22017.6f*scale_c}
.ends Abutted_2x2_MeanderTransformer_PCB_ROGERS_RO4350B
