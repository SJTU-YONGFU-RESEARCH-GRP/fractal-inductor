* Sizing-aware lumped SPICE subcircuit for HybridSeriesParallel_2L_octagonal (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt HybridSeriesParallel_2L_IHP_SG13G2_THICK P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {2.3417*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {12.1445*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {0.4859n*scale_l}
L_sa _sa_sk1 _mid {3.4042n*scale_l}
R_sb_dc _mid _sb_dc {2.3417*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {12.1445*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {0.4859n*scale_l}
L_sb _sb_sk1 P2 {0.4853n*scale_l}
K_sec L_sa L_sb 0.177
Cp1 P1 _mid {25.01f*scale_c}
Cp2 _mid P2 {25.01f*scale_c}
C_mid _mid GND {207.44f*scale_c}
C_p1_ox P1 GND {0.05f*scale_c}
C_p2_ox P2 GND {0.05f*scale_c}
.ends HybridSeriesParallel_2L_IHP_SG13G2_THICK
