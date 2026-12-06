* Sizing-aware lumped SPICE subcircuit for Broadside2TurnTransformer_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BroadsideTransformer_2T_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {50*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {429.191*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {100n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {1434.22*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {100n*scale_l}
L_pri _pri_sk2 P1_N {500n*scale_l}
R_sec_dc P2_P _sec_dc {0.0506*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {365.292*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {56.0863n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {904.908*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.6722n*scale_l}
L_sec _sec_sk2 P2_N {35.2652n*scale_l}
K_pri_sec L_pri L_sec 0.642
Cp1 P1_P P1_N {49847.4f*scale_c}
Cp2 P2_P P2_N {20.11f*scale_c}
Ciw_p P1_P P2_P {47929.8f*scale_c}
Ciw_n P1_N P2_N {47929.8f*scale_c}
C_p1a_ox P1_P _p1a_sub {49338f*scale_c}
R_p1a_sub _p1a_sub GND {12.3*scale_r}
C_p1b_ox P1_N _p1b_sub {49338f*scale_c}
R_p1b_sub _p1b_sub GND {12.3*scale_r}
C_p2a_ox P2_P _p2a_sub {42365f*scale_c}
R_p2a_sub _p2a_sub GND {12.3*scale_r}
C_p2b_ox P2_N _p2b_sub {42365f*scale_c}
R_p2b_sub _p2b_sub GND {12.3*scale_r}
.ends BroadsideTransformer_2T_PCB_ROGERS_RO4350B
