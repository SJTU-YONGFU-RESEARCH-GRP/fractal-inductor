* Sizing-aware lumped SPICE subcircuit for StackedSpiral_1Lx2_octagonal (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StackedSpiral_1Lx2_IHP_SG13G2_THICK P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {4.2551*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.4084*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0163n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {1.5316*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0152n*scale_l}
L_s _s_sk2 P2 {11.7161n*scale_l}
Cp P1 P2 {169.11f*scale_c}
C_p1_ox P1 _p1_sub {676.46f*scale_c}
R_p1_sub _p1_sub GND {1250*scale_r}
C_p2_ox P2 _p2_sub {676.46f*scale_c}
R_p2_sub _p2_sub GND {1250*scale_r}
.ends StackedSpiral_1Lx2_IHP_SG13G2_THICK
