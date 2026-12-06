* Sizing-aware lumped SPICE subcircuit for MeanderedDiffTile_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt MeanderedDiffTile_PCB_ROGERS_RO4350B P GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P _s_dc {0.0981*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.5736*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0228n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {2.1511*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0214n*scale_l}
L_s _s_sk2 P_ret {323.599n*scale_l}
Cp P P_ret {37799f*scale_c}
C_p1_ox P GND {11117.3f*scale_c}
C_p2_ox P_ret GND {11117.3f*scale_c}
.ends MeanderedDiffTile_PCB_ROGERS_RO4350B
