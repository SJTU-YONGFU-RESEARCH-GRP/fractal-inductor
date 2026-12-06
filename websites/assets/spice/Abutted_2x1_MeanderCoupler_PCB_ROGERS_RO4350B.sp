* Sizing-aware lumped SPICE subcircuit for Abutted_2x1_MeanderCoupler (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 200000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x1_MeanderCoupler_PCB_ROGERS_RO4350B P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {0.1434*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.8386*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0334n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {3.1448*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0313n*scale_l}
L_pri _pri_sk2 P3 {467.157n*scale_l}
R_sec_dc P2 _sec_dc {0.1434*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.8386*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0334n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {3.1448*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0313n*scale_l}
L_sec _sec_sk2 P4 {467.157n*scale_l}
K_pri_sec L_pri L_sec 0.95
Cp1 P1 P3 {55249.1f*scale_c}
Cp2 P2 P4 {55249.1f*scale_c}
Ciw_p P1 P2 {24317f*scale_c}
Ciw_n P3 P4 {24317f*scale_c}
C_p1a_ox P1 GND {16249.7f*scale_c}
C_p1b_ox P3 GND {16249.7f*scale_c}
C_p2a_ox P2 GND {16249.7f*scale_c}
C_p2b_ox P4 GND {16249.7f*scale_c}
.ends Abutted_2x1_MeanderCoupler_PCB_ROGERS_RO4350B
