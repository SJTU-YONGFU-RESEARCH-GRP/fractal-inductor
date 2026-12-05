* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_BroadsideTransformer (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 8000.0x8000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_BroadsideTransformer_PCB_ROGERS_RO4350B P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {0.018*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {3.1766*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {2.187n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {13.0464*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.3108n*scale_l}
L_pri _pri_sk2 P2 {18.5507n*scale_l}
R_sec_dc P3 _sec_dc {0.018*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {684.225*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {25.419n*scale_l}
L_sec _sec_sk1 P4 {15.4083n*scale_l}
K_pri_sec L_pri L_sec 0.842
Cp1 P1 P2 {214.18f*scale_c}
Cp2 P3 P4 {0.05f*scale_c}
Ciw_p P1 P3 {0.05f*scale_c}
Ciw_n P2 P4 {0.05f*scale_c}
C_p1a_ox P1 _p1a_sub {0.07f*scale_c}
R_p1a_sub _p1a_sub GND {2.7*scale_r}
C_p1b_ox P2 _p1b_sub {0.07f*scale_c}
R_p1b_sub _p1b_sub GND {2.7*scale_r}
C_p2a_ox P3 _p2a_sub {0.06f*scale_c}
R_p2a_sub _p2a_sub GND {2.7*scale_r}
C_p2b_ox P4 _p2b_sub {0.06f*scale_c}
R_p2b_sub _p2b_sub GND {2.7*scale_r}
.ends Abutted_2x2_BroadsideTransformer_PCB_ROGERS_RO4350B
