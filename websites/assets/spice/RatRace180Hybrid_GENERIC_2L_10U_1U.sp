* Sizing-aware lumped SPICE subcircuit for RatRace180Hybrid_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt RatRace180Hybrid_GENERIC_2L_10U_1U P_SUM P_OUT1 P_DIFF P_OUT2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P_SUM _s_dc {1.1705*scale_r}
R_s_sk1 _s_dc _s_sk1 {167.127*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0037n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {756.136*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {7.4896n*scale_l}
L_s _s_sk2 P_OUT1 {20.2377n*scale_l}
Cp P_SUM P_OUT1 {0.05f*scale_c}
C_p1_ox P_SUM _p1_sub {3.4f*scale_c}
R_p1_sub _p1_sub GND {11257.4*scale_r}
C_p2_ox P_OUT1 _p2_sub {3.4f*scale_c}
R_p2_sub _p2_sub GND {11257.4*scale_r}
.ends RatRace180Hybrid_GENERIC_2L_10U_1U
