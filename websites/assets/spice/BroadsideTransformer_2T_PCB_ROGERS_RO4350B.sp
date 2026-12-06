* Sizing-aware lumped SPICE subcircuit for Broadside2TurnTransformer_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BroadsideTransformer_2T_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0096*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {477.846*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0241n*scale_l}
L_pri _pri_sk1 P1_N {3.8257n*scale_l}
R_sec_dc P2_P _sec_dc {0.0096*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {13.2295*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {3.4139n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {3.9022*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {1.0068n*scale_l}
L_sec _sec_sk2 P2_N {1.3204n*scale_l}
K_pri_sec L_pri L_sec 0.449
Cp1 P1_P P1_N {280.47f*scale_c}
Cp2 P2_P P2_N {2747.34f*scale_c}
Ciw_p P1_P P2_P {0.05f*scale_c}
Ciw_n P1_N P2_N {0.05f*scale_c}
C_p1a_ox P1_P GND {7.71f*scale_c}
C_p1b_ox P1_N GND {7.71f*scale_c}
C_p2a_ox P2_P GND {11.98f*scale_c}
C_p2b_ox P2_N GND {11.98f*scale_c}
.ends BroadsideTransformer_2T_PCB_ROGERS_RO4350B
