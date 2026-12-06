* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_BroadsideTransformer (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 2000.0x2000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_BroadsideTransformer_IHP_SG13G2_THICK P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {0.6889*scale_r}
L_pri _pri_dc P2 {11.5819n*scale_l}
R_sec_dc P3 _sec_dc {12.83*scale_r}
L_sec _sec_dc P4 {11.4636n*scale_l}
K_pri_sec L_pri L_sec 0.968
Cp1 P1 P2 {13.7f*scale_c}
Cp2 P3 P4 {0.01f*scale_c}
Ciw_p P1 P3 {925.21f*scale_c}
Ciw_n P2 P4 {925.21f*scale_c}
C_p1a_ox P1 GND {1f*scale_c}
C_p1b_ox P2 GND {1f*scale_c}
C_p2a_ox P3 GND {67.31f*scale_c}
C_p2b_ox P4 GND {67.31f*scale_c}
.ends Abutted_2x2_BroadsideTransformer_IHP_SG13G2_THICK
