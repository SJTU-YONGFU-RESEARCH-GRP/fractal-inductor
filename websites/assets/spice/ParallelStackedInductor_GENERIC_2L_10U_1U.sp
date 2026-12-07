* Sizing-aware lumped SPICE subcircuit for ParallelStackedInductor_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt ParallelStackedInductor_GENERIC_2L_10U_1U P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.95115*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {4.66455*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {0.197n*scale_l}
L_sa _sa_sk1 _mid {0.05n*scale_l}
R_sb_dc _mid _sb_dc {0.95115*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {4.66455*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {0.197n*scale_l}
L_sb _sb_sk1 P2 {4.112n*scale_l}
K_sec L_sa L_sb 0.549
Cp1 P1 _mid {3421.28f*scale_c}
Cp2 _mid P2 {3421.28f*scale_c}
C_mid _mid GND {33.71f*scale_c}
C_p1_ox P1 GND {0.05f*scale_c}
C_p2_ox P2 GND {0.05f*scale_c}
.ends ParallelStackedInductor_GENERIC_2L_10U_1U
