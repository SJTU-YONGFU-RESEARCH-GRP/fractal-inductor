* Sizing-aware lumped SPICE subcircuit for MeanderedDiffTile_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt MeanderedDiffTile_PCB_ROGERS_RO4350B P GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P _s_dc {0.0165*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.0963*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0038n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.3609*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0036n*scale_l}
L_s _s_sk2 P_ret {6.5333n*scale_l}
Cp P P_ret {252.33f*scale_c}
C_p1_ox P GND {74.21f*scale_c}
C_p2_ox P_ret GND {74.21f*scale_c}
.ends MeanderedDiffTile_PCB_ROGERS_RO4350B
