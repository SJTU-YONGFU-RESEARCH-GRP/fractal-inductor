* Sizing-aware lumped SPICE subcircuit for TapJunctionTile (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt TapJunctionTile_PCB_ROGERS_RO4350B TAP GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc TAP _s_dc {0.0376*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.2194*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0087n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.8226*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0082n*scale_l}
L_s _s_sk2 TAP_ret {145.877n*scale_l}
Cp TAP TAP_ret {14470f*scale_c}
C_p1_ox TAP GND {4255.88f*scale_c}
C_p2_ox TAP_ret GND {4255.88f*scale_c}
.ends TapJunctionTile_PCB_ROGERS_RO4350B
