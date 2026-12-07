* Sizing-aware lumped SPICE subcircuit for RatRace180Hybrid_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt RatRace180Hybrid_PCB_ROGERS_RO4350B P_SUM P_OUT1 P_DIFF P_OUT2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P_SUM _sa_dc {25*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {47.1794*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {25n*scale_l}
L_sa _sa_sk1 _mid {250n*scale_l}
R_sb_dc _mid _sb_dc {25*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {47.1794*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {25n*scale_l}
L_sb _sb_sk1 P_OUT1 {250n*scale_l}
K_sec L_sa L_sb 0.9
Cp1 P_SUM _mid {130.33f*scale_c}
Cp2 _mid P_OUT1 {130.33f*scale_c}
C_mid _mid GND {66.74f*scale_c}
C_p1_ox P_SUM GND {19.55f*scale_c}
C_p2_ox P_OUT1 GND {19.55f*scale_c}
.ends RatRace180Hybrid_PCB_ROGERS_RO4350B
