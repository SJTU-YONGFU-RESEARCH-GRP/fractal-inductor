* Sizing-aware lumped SPICE subcircuit for HybridSeriesParallel_2L_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt HybridSeriesParallel_2L_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {1.22485*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {12.8098*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {25n*scale_l}
L_sa _sa_sk1 _mid {199.367n*scale_l}
R_sb_dc _mid _sb_dc {1.22485*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {12.8098*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {25n*scale_l}
L_sb _sb_sk1 P2 {167.646n*scale_l}
Cp1 P1 _mid {1050.52f*scale_c}
Cp2 _mid P2 {1050.52f*scale_c}
C_mid _mid GND {6673.17f*scale_c}
C_p1_ox P1 GND {0.15f*scale_c}
C_p2_ox P2 GND {0.15f*scale_c}
.ends HybridSeriesParallel_2L_PCB_FR4_2L
