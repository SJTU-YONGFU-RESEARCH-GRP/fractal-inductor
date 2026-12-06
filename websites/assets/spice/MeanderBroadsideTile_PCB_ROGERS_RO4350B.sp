* Sizing-aware lumped SPICE subcircuit for MeanderBroadsideTile_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt MeanderBroadsideTile_PCB_ROGERS_RO4350B PRI_W PRI_E SEC_W SEC_E GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc PRI_W _s_dc {0.0119*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.0698*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0028n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.2617*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0026n*scale_l}
L_s _s_sk2 PRI_E {4.618n*scale_l}
Cp PRI_W PRI_E {182.76f*scale_c}
C_p1_ox PRI_W GND {53.75f*scale_c}
C_p2_ox PRI_E GND {53.75f*scale_c}
.ends MeanderBroadsideTile_PCB_ROGERS_RO4350B
