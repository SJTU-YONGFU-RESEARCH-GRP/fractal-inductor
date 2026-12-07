* Sizing-aware lumped SPICE subcircuit for CompactCoplanarBalun_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt CompactCoplanarBalun_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0609*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.3559*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0142n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {1.3348*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0133n*scale_l}
L_pri _pri_sk2 P1_N {175.321n*scale_l}
R_sec_dc P2_P _sec_dc {0.057*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.3325*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0132n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {1.247*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0124n*scale_l}
L_sec _sec_sk2 P2_N {186.749n*scale_l}
K_pri_sec L_pri L_sec 0.443
Cp1 P1_P P1_N {23480f*scale_c}
Cp2 P2_P P2_N {21936.5f*scale_c}
Ciw_p P1_P P2_P {9655.01f*scale_c}
Ciw_n P1_N P2_N {9655.01f*scale_c}
C_p1a_ox P1_P GND {6905.88f*scale_c}
C_p1b_ox P1_N GND {6905.88f*scale_c}
C_p2a_ox P2_P GND {6451.91f*scale_c}
C_p2b_ox P2_N GND {6451.91f*scale_c}
.ends CompactCoplanarBalun_PCB_ROGERS_RO4350B
