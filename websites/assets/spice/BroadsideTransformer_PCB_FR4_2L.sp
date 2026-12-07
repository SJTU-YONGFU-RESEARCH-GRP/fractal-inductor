* Sizing-aware lumped SPICE subcircuit for BroadsideTransformer_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BroadsideTransformer_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {1.15*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {4.702*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {14.0543n*scale_l}
L_pri _pri_sk1 P1_N {291.086n*scale_l}
R_sec_dc P2_P _sec_dc {0.019*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {4.702*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {10.5796n*scale_l}
L_sec _sec_sk1 P2_N {221.593n*scale_l}
K_pri_sec L_pri L_sec 0.963
Cp1 P1_P P1_N {1291.51f*scale_c}
Cp2 P2_P P2_N {1414.86f*scale_c}
Ciw_p P1_P P2_P {38563.7f*scale_c}
Ciw_n P1_N P2_N {38563.7f*scale_c}
C_p1a_ox P1_P GND {1154.01f*scale_c}
C_p1b_ox P1_N GND {1154.01f*scale_c}
C_p2a_ox P2_P GND {1f*scale_c}
C_p2b_ox P2_N GND {1f*scale_c}
.ends BroadsideTransformer_PCB_FR4_2L
