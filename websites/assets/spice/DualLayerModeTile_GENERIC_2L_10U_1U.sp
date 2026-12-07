* Sizing-aware lumped SPICE subcircuit for DualLayerModeTile_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DualLayerModeTile_GENERIC_2L_10U_1U PRI_W SEC_W PRI_E SEC_E GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc PRI_W _s_dc {0.4005*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.05*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.002n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.1442*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0014n*scale_l}
L_s _s_sk2 SEC_W {0.9521n*scale_l}
Cp PRI_W SEC_W {18.47f*scale_c}
C_p1_ox PRI_W _p1_sub {73.88f*scale_c}
R_p1_sub _p1_sub GND {250*scale_r}
C_p2_ox SEC_W _p2_sub {73.88f*scale_c}
R_p2_sub _p2_sub GND {250*scale_r}
.ends DualLayerModeTile_GENERIC_2L_10U_1U
