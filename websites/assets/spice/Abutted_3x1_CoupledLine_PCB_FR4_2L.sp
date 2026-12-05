* Sizing-aware lumped SPICE subcircuit for Abutted_3x1_CoupledLine (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 18000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_3x1_CoupledLine_PCB_FR4_2L P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {0.015*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.0877*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0035n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.329*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0033n*scale_l}
L_pri _pri_sk2 P3 {16.3194n*scale_l}
R_sec_dc P2 _sec_dc {0.015*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.0877*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0035n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.329*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0033n*scale_l}
L_sec _sec_sk2 P4 {16.3194n*scale_l}
K_pri_sec L_pri L_sec 0.636
Cp1 P1 P3 {428.31f*scale_c}
Cp2 P2 P4 {428.31f*scale_c}
Ciw_p P1 P2 {184.08f*scale_c}
Ciw_n P3 P4 {184.08f*scale_c}
C_p1a_ox P1 GND {125.97f*scale_c}
C_p1b_ox P3 GND {125.97f*scale_c}
C_p2a_ox P2 GND {125.97f*scale_c}
C_p2b_ox P4 GND {125.97f*scale_c}
.ends Abutted_3x1_CoupledLine_PCB_FR4_2L
