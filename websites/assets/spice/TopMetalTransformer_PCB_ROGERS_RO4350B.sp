* Sizing-aware lumped SPICE subcircuit for TopMetalTransformer_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt TopMetalTransformer_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0931*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.5447*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0217n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {2.0425*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0203n*scale_l}
L_pri _pri_sk2 P1_N {336.372n*scale_l}
R_sec_dc P2_P _sec_dc {0.091*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.5302*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0211n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {1.9884*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0198n*scale_l}
L_sec _sec_sk2 P2_N {314.838n*scale_l}
K_pri_sec L_pri L_sec 0.74
Cp1 P1_P P1_N {35893.7f*scale_c}
Cp2 P2_P P2_N {34954f*scale_c}
Ciw_p P1_P P2_P {15384.4f*scale_c}
Ciw_n P1_N P2_N {15384.4f*scale_c}
C_p1a_ox P1_P GND {10557f*scale_c}
C_p1b_ox P1_N GND {10557f*scale_c}
C_p2a_ox P2_P GND {10280.6f*scale_c}
C_p2b_ox P2_N GND {10280.6f*scale_c}
.ends TopMetalTransformer_PCB_ROGERS_RO4350B
