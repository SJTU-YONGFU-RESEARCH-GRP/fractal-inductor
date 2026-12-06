* Sizing-aware lumped SPICE subcircuit for InterleavedQuarterTile_closed (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt InterleavedQuarterTile_PCB_ROGERS_RO4350B PRI_N PRI_E SEC_N SEC_E GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc PRI_N _s_dc {0.0488*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.2853*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0114n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {1.07*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0106n*scale_l}
L_s _s_sk2 PRI_E {198.128n*scale_l}
Cp PRI_N PRI_E {18816.8f*scale_c}
C_p1_ox PRI_N GND {5534.37f*scale_c}
C_p2_ox PRI_E GND {5534.37f*scale_c}
.ends InterleavedQuarterTile_PCB_ROGERS_RO4350B
