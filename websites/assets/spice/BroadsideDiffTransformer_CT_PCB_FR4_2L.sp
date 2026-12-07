* Sizing-aware lumped SPICE subcircuit for BroadsideDiffTransformer_CT_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BroadsideDiffTransformer_CT_PCB_FR4_2L P1_P P1_N P2_P P2_N CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {1.2647*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {4.3426*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {13.9327n*scale_l}
L_pri _pri_sk1 P1_N {288.653n*scale_l}
R_sec_dc P2_P _sec_dc {0.0189*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {4.3426*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {9.9948n*scale_l}
L_sec _sec_sk1 P2_N {209.896n*scale_l}
K_pri_sec L_pri L_sec 0.964
Cp1 P1_P P1_N {1204.51f*scale_c}
Cp2 P2_P P2_N {1121.43f*scale_c}
Ciw_p P1_P P2_P {42121f*scale_c}
Ciw_n P1_N P2_N {42121f*scale_c}
C_p1a_ox P1_P GND {1365.64f*scale_c}
C_p1b_ox P1_N GND {1365.64f*scale_c}
C_p2a_ox P2_P GND {1f*scale_c}
C_p2b_ox P2_N GND {1f*scale_c}
.ends BroadsideDiffTransformer_CT_PCB_FR4_2L
