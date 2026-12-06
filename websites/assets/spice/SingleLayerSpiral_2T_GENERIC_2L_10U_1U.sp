* Sizing-aware lumped SPICE subcircuit for SingleLayerSpiral_2T_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt SingleLayerSpiral_2T_GENERIC_2L_10U_1U P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {2.6419*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {5e-05*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {18.5513n*scale_l}
L_sa _sa_sk1 _mid {0.5773n*scale_l}
R_sb_dc _mid _sb_dc {2.6419*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {5e-05*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {18.5513n*scale_l}
L_sb _sb_sk1 P2 {16.591n*scale_l}
Cp1 P1 _mid {0.05f*scale_c}
Cp2 _mid P2 {0.05f*scale_c}
C_mid _mid GND {669.94f*scale_c}
C_p1_ox P1 GND {48.73f*scale_c}
C_p2_ox P2 GND {48.73f*scale_c}
.ends SingleLayerSpiral_2T_GENERIC_2L_10U_1U
