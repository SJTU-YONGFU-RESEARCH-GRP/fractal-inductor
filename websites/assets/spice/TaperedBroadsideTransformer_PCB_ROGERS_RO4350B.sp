* Sizing-aware lumped SPICE subcircuit for TaperedBroadsideTransformer_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt TaperedBroadsideTransformer_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0582*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.3404*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0135n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {1.2767*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0127n*scale_l}
L_pri _pri_sk2 P1_N {263.236n*scale_l}
R_sec_dc P2_P _sec_dc {0.0727*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.4256*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0169n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {1.5958*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0159n*scale_l}
L_sec _sec_sk2 P2_N {275.952n*scale_l}
K_pri_sec L_pri L_sec 0.874
Cp1 P1_P P1_N {35089.7f*scale_c}
Cp2 P2_P P2_N {28071.8f*scale_c}
Ciw_p P1_P P2_P {12355.4f*scale_c}
Ciw_n P1_N P2_N {12355.4f*scale_c}
C_p1a_ox P1_P GND {10320.5f*scale_c}
C_p1b_ox P1_N GND {10320.5f*scale_c}
C_p2a_ox P2_P GND {8256.41f*scale_c}
C_p2b_ox P2_N GND {8256.41f*scale_c}
.ends TaperedBroadsideTransformer_PCB_ROGERS_RO4350B
