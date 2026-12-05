* Sizing-aware lumped SPICE subcircuit for TapJunctionTile (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt TapJunctionTile_PCB_FR4_2L TAP GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc TAP _s_dc {0.0095*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.05*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.002n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.1645*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0016n*scale_l}
L_s _s_sk2 TAP_ret {5.8293n*scale_l}
Cp TAP TAP_ret {214.15f*scale_c}
C_p1_ox TAP GND {62.99f*scale_c}
C_p2_ox TAP_ret GND {62.99f*scale_c}
.ends TapJunctionTile_PCB_FR4_2L
