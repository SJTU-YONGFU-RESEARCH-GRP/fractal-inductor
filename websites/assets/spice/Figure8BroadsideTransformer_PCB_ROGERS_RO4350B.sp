* Sizing-aware lumped SPICE subcircuit for Figure8BroadsideTransformer_manhattan (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Figure8BroadsideTransformer_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0118*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {99.3614*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0376n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {17.5013*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0065n*scale_l}
L_pri _pri_sk2 P1_N {5.261n*scale_l}
R_sec_dc P2_P _sec_dc {0.009*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {2.8721*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.4127n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {2.0594*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.2965n*scale_l}
L_sec _sec_sk2 P2_N {2.0693n*scale_l}
K_pri_sec L_pri L_sec 0.066
Cp1 P1_P P1_N {90.07f*scale_c}
Cp2 P2_P P2_N {99.37f*scale_c}
Ciw_p P1_P P2_P {49.06f*scale_c}
Ciw_n P1_N P2_N {49.06f*scale_c}
C_p1a_ox P1_P _p1a_sub {248.34f*scale_c}
R_p1a_sub _p1a_sub GND {5203.7*scale_r}
C_p1b_ox P1_N _p1b_sub {248.34f*scale_c}
R_p1b_sub _p1b_sub GND {5203.7*scale_r}
C_p2a_ox P2_P _p2a_sub {247.81f*scale_c}
R_p2a_sub _p2a_sub GND {5203.7*scale_r}
C_p2b_ox P2_N _p2b_sub {247.81f*scale_c}
R_p2b_sub _p2b_sub GND {5203.7*scale_r}
.ends Figure8BroadsideTransformer_PCB_ROGERS_RO4350B
