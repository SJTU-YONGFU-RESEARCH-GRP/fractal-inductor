* Sizing-aware lumped SPICE subcircuit for CoupledSplitRingResonator_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt CoupledSplitRingResonator_GENERIC_2L_10U_1U P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.6133*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {38.7166*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.5767n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {22.6328*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.3336n*scale_l}
L_pri _pri_sk2 P1_N {2.1158n*scale_l}
R_sec_dc P2_P _sec_dc {0.6168*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {15.8534*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {57.437n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {66.1275*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {2.337n*scale_l}
L_sec _sec_sk2 P2_N {1.2872n*scale_l}
K_pri_sec L_pri L_sec 0.268
Cp1 P1_P P1_N {12.92f*scale_c}
Cp2 P2_P P2_N {50.01f*scale_c}
Ciw_p P1_P P2_P {26.84f*scale_c}
Ciw_n P1_N P2_N {26.84f*scale_c}
C_p1a_ox P1_P _p1a_sub {367.62f*scale_c}
R_p1a_sub _p1a_sub GND {5387.4*scale_r}
C_p1b_ox P1_N _p1b_sub {367.62f*scale_c}
R_p1b_sub _p1b_sub GND {5387.4*scale_r}
C_p2a_ox P2_P _p2a_sub {370.46f*scale_c}
R_p2a_sub _p2a_sub GND {5387.4*scale_r}
C_p2b_ox P2_N _p2b_sub {370.46f*scale_c}
R_p2b_sub _p2b_sub GND {5387.4*scale_r}
.ends CoupledSplitRingResonator_GENERIC_2L_10U_1U
