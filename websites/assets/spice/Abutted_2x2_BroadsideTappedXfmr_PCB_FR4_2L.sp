* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_BroadsideTappedXfmr (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 200000.0x200000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_BroadsideTappedXfmr_PCB_FR4_2L P1 P2 P3 P4 P5 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {5.9485*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.7464*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {31.4176n*scale_l}
L_pri _pri_sk1 P2 {638.352n*scale_l}
R_sec_dc P3 _sec_dc {0.0392*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.7464*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {31.6211n*scale_l}
L_sec _sec_sk1 P4 {642.423n*scale_l}
K_pri_sec L_pri L_sec 0.854
Cp1 P1 P2 {649.2f*scale_c}
Ciw_p P1 P3 {28282.4f*scale_c}
Ciw_n P2 P4 {28282.4f*scale_c}
C_p1a_ox P1 _p1a_sub {496.19f*scale_c}
R_p1a_sub _p1a_sub GND {5.7*scale_r}
C_p1b_ox P2 _p1b_sub {496.19f*scale_c}
R_p1b_sub _p1b_sub GND {5.7*scale_r}
C_p2a_ox P3 _p2a_sub {2268.58f*scale_c}
R_p2a_sub _p2a_sub GND {5.7*scale_r}
C_p2b_ox P4 _p2b_sub {2268.58f*scale_c}
R_p2b_sub _p2b_sub GND {5.7*scale_r}
.ends Abutted_2x2_BroadsideTappedXfmr_PCB_FR4_2L
