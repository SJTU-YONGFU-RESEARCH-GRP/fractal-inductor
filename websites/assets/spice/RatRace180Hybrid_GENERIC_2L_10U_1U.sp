* Sizing-aware lumped SPICE subcircuit for RatRace180Hybrid_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt RatRace180Hybrid_GENERIC_2L_10U_1U P_SUM P_OUT1 P_DIFF P_OUT2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P_SUM _s_dc {1.5992*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.1535*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0061n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.5757*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0057n*scale_l}
L_s _s_sk2 P_OUT1 {3.2859n*scale_l}
Cp P_SUM P_OUT1 {73.75f*scale_c}
C_p1_ox P_SUM _p1_sub {294.99f*scale_c}
R_p1_sub _p1_sub GND {250*scale_r}
C_p2_ox P_OUT1 _p2_sub {294.99f*scale_c}
R_p2_sub _p2_sub GND {250*scale_r}
.ends RatRace180Hybrid_GENERIC_2L_10U_1U
