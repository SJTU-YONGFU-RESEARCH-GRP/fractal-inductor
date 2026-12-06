* Sizing-aware lumped SPICE subcircuit for SingleLayerSpiral_3T_octagonal (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt SingleLayerSpiral_3T_IHP_SG13G2_THICK P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {5.6674*scale_r}
L_sa _sa_dc _mid {0.7719n*scale_l}
R_sb_dc _mid _sb_dc {5.6674*scale_r}
L_sb _sb_dc P2 {32.2433n*scale_l}
Cp1 P1 _mid {0.05f*scale_c}
Cp2 _mid P2 {0.05f*scale_c}
C_mid _mid GND {103.33f*scale_c}
C_p1_ox P1 GND {52.22f*scale_c}
C_p2_ox P2 GND {52.22f*scale_c}
.ends SingleLayerSpiral_3T_IHP_SG13G2_THICK
