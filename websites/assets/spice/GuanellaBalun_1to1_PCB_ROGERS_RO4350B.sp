* Sizing-aware lumped SPICE subcircuit for GuanellaBalun_1to1_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt GuanellaBalun_1to1_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0272*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.0665*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {92.5321n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.0733*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {92.9349n*scale_l}
L_pri _pri_sk2 P1_N {54.7493n*scale_l}
R_sec_dc P2_P _sec_dc {0.0268*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {313.424*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {99.9938n*scale_l}
L_sec _sec_sk1 P2_N {319.699n*scale_l}
K_pri_sec L_pri L_sec 0.377
Cp1 P1_P P1_N {19565.8f*scale_c}
Cp2 P2_P P2_N {2.16f*scale_c}
Ciw_p P1_P P2_P {45204.2f*scale_c}
Ciw_n P1_N P2_N {45204.2f*scale_c}
C_p1a_ox P1_P _p1a_sub {49998.8f*scale_c}
R_p1a_sub _p1a_sub GND {8.5*scale_r}
C_p1b_ox P1_N _p1b_sub {49998.8f*scale_c}
R_p1b_sub _p1b_sub GND {8.5*scale_r}
C_p2a_ox P2_P _p2a_sub {49951.9f*scale_c}
R_p2a_sub _p2a_sub GND {8.5*scale_r}
C_p2b_ox P2_N _p2b_sub {49951.9f*scale_c}
R_p2b_sub _p2b_sub GND {8.5*scale_r}
.ends GuanellaBalun_1to1_PCB_ROGERS_RO4350B
