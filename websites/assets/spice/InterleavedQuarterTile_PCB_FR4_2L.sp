* Sizing-aware lumped SPICE subcircuit for InterleavedQuarterTile_closed (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt InterleavedQuarterTile_PCB_FR4_2L PRI_N PRI_E SEC_N SEC_E GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc PRI_N _s_dc {0.0089*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.0523*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0021n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.1963*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.002n*scale_l}
L_s _s_sk2 PRI_E {7.3771n*scale_l}
Cp PRI_N PRI_E {255.04f*scale_c}
C_p1_ox PRI_N GND {75.01f*scale_c}
C_p2_ox PRI_E GND {75.01f*scale_c}
.ends InterleavedQuarterTile_PCB_FR4_2L
