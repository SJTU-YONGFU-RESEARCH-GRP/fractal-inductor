* Sizing-aware lumped SPICE subcircuit for BroadsideTransformer_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BroadsideTransformer_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0078*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {28.2202*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0262n*scale_l}
L_pri _pri_sk1 P1_N {11.2368n*scale_l}
R_sec_dc P2_P _sec_dc {0.0078*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {15.7011*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {1.4366n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {19.5525*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {1.7888n*scale_l}
L_sec _sec_sk2 P2_N {7.532n*scale_l}
K_pri_sec L_pri L_sec 0.619
Cp1 P1_P P1_N {74.98f*scale_c}
Cp2 P2_P P2_N {79.53f*scale_c}
Ciw_p P1_P P2_P {0.05f*scale_c}
Ciw_n P1_N P2_N {0.05f*scale_c}
C_p1a_ox P1_P GND {163.76f*scale_c}
C_p1b_ox P1_N GND {163.76f*scale_c}
C_p2a_ox P2_P GND {174.46f*scale_c}
C_p2b_ox P2_N GND {174.46f*scale_c}
.ends BroadsideTransformer_PCB_FR4_2L
