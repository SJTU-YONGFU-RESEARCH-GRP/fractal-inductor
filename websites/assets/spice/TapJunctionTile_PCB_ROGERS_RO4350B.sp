* Sizing-aware lumped SPICE subcircuit for TapJunctionTile (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt TapJunctionTile_PCB_ROGERS_RO4350B TAP GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc TAP _s_dc {0.0095*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.05*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.002n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.1645*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0016n*scale_l}
L_s _s_sk2 TAP_ret {3.854n*scale_l}
Cp TAP TAP_ret {115.76f*scale_c}
C_p1_ox TAP GND {34.05f*scale_c}
C_p2_ox TAP_ret GND {34.05f*scale_c}
.ends TapJunctionTile_PCB_ROGERS_RO4350B
