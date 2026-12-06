* Sizing-aware lumped SPICE subcircuit for StackedSpiral_2Lx2_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StackedSpiral_2Lx2_GENERIC_2L_10U_1U P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.77125*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {2.48435*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {0.1021n*scale_l}
L_sa _sa_sk1 _mid {0.6923n*scale_l}
R_sb_dc _mid _sb_dc {0.77125*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {2.48435*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {0.1021n*scale_l}
L_sb _sb_sk1 P2 {0.1956n*scale_l}
K_sec L_sa L_sb 0.311
Cp1 P1 _mid {0.05f*scale_c}
Cp2 _mid P2 {0.05f*scale_c}
C_mid _mid GND {46.69f*scale_c}
C_p1_ox P1 GND {40.34f*scale_c}
C_p2_ox P2 GND {40.34f*scale_c}
.ends StackedSpiral_2Lx2_GENERIC_2L_10U_1U
