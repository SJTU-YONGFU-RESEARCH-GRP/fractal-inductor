* Sizing-aware lumped SPICE subcircuit for AsymmetricTransformer_1to2_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt AsymmetricTransformer_1to2_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0161*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.094*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0037n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.3526*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0035n*scale_l}
L_pri _pri_sk2 P1_N {7.308n*scale_l}
R_sec_dc P2_P _sec_dc {0.0232*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.1125*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0045n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.422*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0042n*scale_l}
L_sec _sec_sk2 P2_N {7.5344n*scale_l}
K_pri_sec L_pri L_sec 0.301
Cp1 P1_P P1_N {246.67f*scale_c}
Cp2 P2_P P2_N {296.92f*scale_c}
Ciw_p P1_P P2_P {108.57f*scale_c}
Ciw_n P1_N P2_N {108.57f*scale_c}
C_p1a_ox P1_P GND {72.55f*scale_c}
C_p1b_ox P1_N GND {72.55f*scale_c}
C_p2a_ox P2_P GND {87.33f*scale_c}
C_p2b_ox P2_N GND {87.33f*scale_c}
.ends AsymmetricTransformer_1to2_PCB_ROGERS_RO4350B
