* Sizing-aware lumped SPICE subcircuit for StackedDualBand_2L_octagonal (IHP_SG13G2_THICK)
* Topology kind: tapped | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StackedDualBand_2L_IHP_SG13G2_THICK P1 P2 TAP GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {1.3762*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {245.314*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.00425n*scale_l}
R_h1_sk2 _h1_sk1 _h1_sk2 {607.158*scale_r}
L_h1_sk2 _h1_sk1 _h1_sk2 {0.0045n*scale_l}
L_h1 _h1_sk2 TAP {0.0209259n*scale_l}
R_h2_dc TAP _h2_dc {1.3762*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {245.314*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.00425n*scale_l}
R_h2_sk2 _h2_sk1 _h2_sk2 {607.158*scale_r}
L_h2_sk2 _h2_sk1 _h2_sk2 {0.0045n*scale_l}
L_h2 _h2_sk2 P2 {0.0209259n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {3.01f*scale_c}
C_p1_ox P1 _p1_sub {2115.68f*scale_c}
R_p1_sub _p1_sub GND {1127.4*scale_r}
C_p2_ox P2 _p2_sub {2115.68f*scale_c}
R_p2_sub _p2_sub GND {1127.4*scale_r}
C_ct_ox TAP _ct_sub {1057.84f*scale_c}
R_ct_sub _ct_sub GND {1127.4*scale_r}
.ends StackedDualBand_2L_IHP_SG13G2_THICK
