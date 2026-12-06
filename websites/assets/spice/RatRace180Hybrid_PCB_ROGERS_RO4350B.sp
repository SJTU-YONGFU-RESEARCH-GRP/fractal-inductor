* Sizing-aware lumped SPICE subcircuit for RatRace180Hybrid_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt RatRace180Hybrid_PCB_ROGERS_RO4350B P_SUM P_OUT1 P_DIFF P_OUT2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P_SUM _s_dc {0.0999*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.5844*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0233n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {2.1914*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0218n*scale_l}
L_s _s_sk2 P_OUT1 {352.387n*scale_l}
Cp P_SUM P_OUT1 {38548.1f*scale_c}
C_p1_ox P_SUM GND {11337.7f*scale_c}
C_p2_ox P_OUT1 GND {11337.7f*scale_c}
.ends RatRace180Hybrid_PCB_ROGERS_RO4350B
