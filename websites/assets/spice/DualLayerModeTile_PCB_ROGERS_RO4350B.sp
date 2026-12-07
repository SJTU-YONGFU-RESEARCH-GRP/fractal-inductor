* Sizing-aware lumped SPICE subcircuit for DualLayerModeTile_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DualLayerModeTile_PCB_ROGERS_RO4350B PRI_W SEC_W PRI_E SEC_E GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc PRI_W _s_dc {0.025*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.1464*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0058n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.5491*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0055n*scale_l}
L_s _s_sk2 SEC_W {101.593n*scale_l}
Cp PRI_W SEC_W {9659.47f*scale_c}
C_p1_ox PRI_W GND {2841.02f*scale_c}
C_p2_ox SEC_W GND {2841.02f*scale_c}
.ends DualLayerModeTile_PCB_ROGERS_RO4350B
