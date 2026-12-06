* Sizing-aware lumped SPICE subcircuit for RatRace180Hybrid_octagonal (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt RatRace180Hybrid_IHP_SG13G2_THICK P_SUM P_OUT1 P_DIFF P_OUT2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P_SUM _s_dc {0.4391*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.05*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.002n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.1581*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0016n*scale_l}
L_s _s_sk2 P_OUT1 {0.185n*scale_l}
Cp P_SUM P_OUT1 {2.96f*scale_c}
C_p1_ox P_SUM _p1_sub {11.85f*scale_c}
R_p1_sub _p1_sub GND {1250*scale_r}
C_p2_ox P_OUT1 _p2_sub {11.85f*scale_c}
R_p2_sub _p2_sub GND {1250*scale_r}
.ends RatRace180Hybrid_IHP_SG13G2_THICK
