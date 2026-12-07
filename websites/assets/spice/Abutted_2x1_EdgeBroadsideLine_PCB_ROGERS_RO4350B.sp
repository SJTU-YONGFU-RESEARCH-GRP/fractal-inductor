* Sizing-aware lumped SPICE subcircuit for Abutted_2x1_EdgeBroadsideLine (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 200000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x1_EdgeBroadsideLine_PCB_ROGERS_RO4350B P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {0.0501*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.2929*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0117n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {1.0982*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0109n*scale_l}
L_pri _pri_sk2 P3 {230.546n*scale_l}
R_sec_dc P2 _sec_dc {0.0514*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.2995*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0119n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {1.1231*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0112n*scale_l}
L_sec _sec_sk2 P4 {231.529n*scale_l}
K_pri_sec L_pri L_sec 0.703
Cp1 P1 P3 {19318.9f*scale_c}
Cp2 P2 P4 {19756.4f*scale_c}
Ciw_p P1 P2 {8502.93f*scale_c}
Ciw_n P3 P4 {8502.93f*scale_c}
C_p1a_ox P1 GND {5682.04f*scale_c}
C_p1b_ox P3 GND {5682.04f*scale_c}
C_p2a_ox P2 GND {5810.7f*scale_c}
C_p2b_ox P4 GND {5810.7f*scale_c}
.ends Abutted_2x1_EdgeBroadsideLine_PCB_ROGERS_RO4350B
