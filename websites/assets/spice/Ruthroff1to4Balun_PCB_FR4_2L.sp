* Sizing-aware lumped SPICE subcircuit for Ruthroff1to4Balun_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Ruthroff1to4Balun_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.073*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.427*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.017n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {1.6013*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0159n*scale_l}
L_pri _pri_sk2 P1_N {277.16n*scale_l}
R_sec_dc P2_P _sec_dc {0.163*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.9535*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0379n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {3.5755*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0356n*scale_l}
L_sec _sec_sk2 P2_N {1002.68n*scale_l}
K_pri_sec L_pri L_sec 0.838
Cp1 P1_P P1_N {23160.4f*scale_c}
Cp2 P2_P P2_N {51714.4f*scale_c}
Ciw_p P1_P P2_P {9953.88f*scale_c}
Ciw_n P1_N P2_N {9953.88f*scale_c}
C_p1a_ox P1_P GND {6811.89f*scale_c}
C_p1b_ox P1_N GND {6811.89f*scale_c}
C_p2a_ox P2_P GND {15210.1f*scale_c}
C_p2b_ox P2_N GND {15210.1f*scale_c}
.ends Ruthroff1to4Balun_PCB_FR4_2L
