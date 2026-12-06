* Sizing-aware lumped SPICE subcircuit for AlternatingLayerXfmr_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt AlternatingLayerXfmr_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0194*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.0898*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0036n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.3369*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0034n*scale_l}
L_pri _pri_sk2 P1_N {10.2191n*scale_l}
R_sec_dc P2_P _sec_dc {0.0231*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.1117*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0044n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.419*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0042n*scale_l}
L_sec _sec_sk2 P2_N {9.9545n*scale_l}
K_pri_sec L_pri L_sec 0.35
Cp1 P1_P P1_N {435.97f*scale_c}
Cp2 P2_P P2_N {545.38f*scale_c}
Ciw_p P1_P P2_P {53.53f*scale_c}
Ciw_n P1_N P2_N {53.53f*scale_c}
C_p1a_ox P1_P GND {128.23f*scale_c}
C_p1b_ox P1_N GND {128.23f*scale_c}
C_p2a_ox P2_P GND {160.41f*scale_c}
C_p2b_ox P2_N GND {160.41f*scale_c}
.ends AlternatingLayerXfmr_PCB_FR4_2L
