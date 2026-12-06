* Sizing-aware lumped SPICE subcircuit for StackedTapered_2L_octagonal (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StackedTapered_2L_IHP_SG13G2_THICK P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.00355*scale_r}
L_sa _sa_dc _mid {7.4339n*scale_l}
R_sb_dc _mid _sb_dc {0.00355*scale_r}
L_sb _sb_dc P2 {35.0915n*scale_l}
Cp1 P1 _mid {2397.25f*scale_c}
Cp2 _mid P2 {2397.25f*scale_c}
C_mid _mid GND {99886.6f*scale_c}
C_p1_ox P1 GND {3774.04f*scale_c}
C_p2_ox P2 GND {3774.04f*scale_c}
.ends StackedTapered_2L_IHP_SG13G2_THICK
