* Sizing-aware lumped SPICE subcircuit for Abutted_4x4_FractalCoil (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_4x4_FractalCoil_IHP_SG13G2_THICK P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {12.1759*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.218*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0001n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {1745.3*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0001n*scale_l}
L_s _s_sk2 P2 {0.01n*scale_l}
Cp P1 P2 {50000f*scale_c}
C_p1_ox P1 GND {49999.9f*scale_c}
C_p2_ox P2 GND {49999.9f*scale_c}
.ends Abutted_4x4_FractalCoil_IHP_SG13G2_THICK
