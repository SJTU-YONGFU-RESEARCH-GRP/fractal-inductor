* Sizing-aware lumped SPICE subcircuit for MeanderBroadsideTile_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt MeanderBroadsideTile_PCB_FR4_2L PRI_W PRI_E SEC_W SEC_E GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc PRI_W _s_dc {0.012*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.0703*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0028n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.2636*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0026n*scale_l}
L_s _s_sk2 PRI_E {7.037n*scale_l}
Cp PRI_W PRI_E {340.49f*scale_c}
C_p1_ox PRI_W GND {100.14f*scale_c}
C_p2_ox PRI_E GND {100.14f*scale_c}
.ends MeanderBroadsideTile_PCB_FR4_2L
