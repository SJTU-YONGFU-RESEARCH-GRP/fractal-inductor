* Sizing-aware lumped SPICE subcircuit for MeanderBroadsideTile_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt MeanderBroadsideTile_PCB_FR4_2L PRI_W PRI_E SEC_W SEC_E GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc PRI_W _s_dc {0.0717*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.4193*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0167n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {1.5724*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0156n*scale_l}
L_s _s_sk2 PRI_E {221.622n*scale_l}
Cp PRI_W PRI_E {22713.4f*scale_c}
C_p1_ox PRI_W GND {6680.41f*scale_c}
C_p2_ox PRI_E GND {6680.41f*scale_c}
.ends MeanderBroadsideTile_PCB_FR4_2L
