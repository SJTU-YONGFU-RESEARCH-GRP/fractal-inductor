* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_BroadsideTappedXfmr (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 200000.0x200000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_BroadsideTappedXfmr_PCB_ROGERS_RO4350B P1 P2 P3 P4 P5 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {0.1955*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {1.1434*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0455n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {4.2878*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0427n*scale_l}
L_pri _pri_sk2 P2 {823.085n*scale_l}
R_sec_dc P3 _sec_dc {0.196*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {1.1463*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0456n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {4.2988*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0428n*scale_l}
L_sec _sec_sk2 P4 {823.084n*scale_l}
K_pri_sec L_pri L_sec 0.95
Cp1 P1 P2 {75403.4f*scale_c}
Cp2 P3 P4 {75596.3f*scale_c}
Ciw_p P1 P3 {33187.6f*scale_c}
Ciw_n P2 P4 {33187.6f*scale_c}
C_p1a_ox P1 GND {22177.5f*scale_c}
C_p1b_ox P2 GND {22177.5f*scale_c}
C_p2a_ox P3 GND {22234.2f*scale_c}
C_p2b_ox P4 GND {22234.2f*scale_c}
.ends Abutted_2x2_BroadsideTappedXfmr_PCB_ROGERS_RO4350B
