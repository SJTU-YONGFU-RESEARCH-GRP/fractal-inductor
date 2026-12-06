* Sizing-aware lumped SPICE subcircuit for BroadsideMeanderXfmr_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BroadsideMeanderXfmr_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0202*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.1181*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0047n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.4427*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0044n*scale_l}
L_pri _pri_sk2 P1_N {7.3201n*scale_l}
R_sec_dc P2_P _sec_dc {0.0122*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.0712*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0028n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.2669*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0027n*scale_l}
L_sec _sec_sk2 P2_N {4.7681n*scale_l}
K_pri_sec L_pri L_sec 0.177
Cp1 P1_P P1_N {310.1f*scale_c}
Cp2 P2_P P2_N {186.38f*scale_c}
Ciw_p P1_P P2_P {82.03f*scale_c}
Ciw_n P1_N P2_N {82.03f*scale_c}
C_p1a_ox P1_P GND {91.21f*scale_c}
C_p1b_ox P1_N GND {91.21f*scale_c}
C_p2a_ox P2_P GND {54.82f*scale_c}
C_p2b_ox P2_N GND {54.82f*scale_c}
.ends BroadsideMeanderXfmr_PCB_ROGERS_RO4350B
