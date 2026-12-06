* Sizing-aware lumped SPICE subcircuit for PlanarEdgeCoupler_90_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt PlanarEdgeCoupler_90_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0068*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {123.963*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0989n*scale_l}
L_pri _pri_sk1 P1_N {5.697n*scale_l}
R_sec_dc P2_P _sec_dc {0.0068*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {11.7821*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {54.135n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {68.9209*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {4.0589n*scale_l}
L_sec _sec_sk2 P2_N {1.253n*scale_l}
K_pri_sec L_pri L_sec 0.146
Cp1 P1_P P1_N {52.45f*scale_c}
Cp2 P2_P P2_N {182.25f*scale_c}
Ciw_p P1_P P2_P {58.74f*scale_c}
Ciw_n P1_N P2_N {58.74f*scale_c}
C_p1a_ox P1_P _p1a_sub {2359.83f*scale_c}
R_p1a_sub _p1a_sub GND {7876.3*scale_r}
C_p1b_ox P1_N _p1b_sub {2359.83f*scale_c}
R_p1b_sub _p1b_sub GND {7876.3*scale_r}
C_p2a_ox P2_P _p2a_sub {2362.14f*scale_c}
R_p2a_sub _p2a_sub GND {7876.3*scale_r}
C_p2b_ox P2_N _p2b_sub {2362.14f*scale_c}
R_p2b_sub _p2b_sub GND {7876.3*scale_r}
.ends PlanarEdgeCoupler_90_PCB_FR4_2L
