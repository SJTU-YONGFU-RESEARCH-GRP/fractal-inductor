* Sizing-aware lumped SPICE subcircuit for MeanderedDiffTile_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt MeanderedDiffTile_PCB_FR4_2L P GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P _s_dc {0.0166*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.097*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0039n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.3638*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0036n*scale_l}
L_s _s_sk2 P_ret {10.011n*scale_l}
Cp P P_ret {470.52f*scale_c}
C_p1_ox P GND {138.39f*scale_c}
C_p2_ox P_ret GND {138.39f*scale_c}
.ends MeanderedDiffTile_PCB_FR4_2L
