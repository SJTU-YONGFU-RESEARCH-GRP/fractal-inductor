* Sizing-aware lumped SPICE subcircuit for ParallelDiffTank_octagonal (IHP_SG13G2_THICK)
* Topology kind: tapped | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt ParallelDiffTank_2L_IHP_SG13G2_THICK P1 P2 CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.52915*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {0.05005*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.002n*scale_l}
R_h1_sk2 _h1_sk1 _h1_sk2 {0.1876*scale_r}
L_h1_sk2 _h1_sk1 _h1_sk2 {0.00185n*scale_l}
L_h1 _h1_sk2 CT {0.060037n*scale_l}
R_h2_dc CT _h2_dc {0.52915*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {0.05005*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.002n*scale_l}
R_h2_sk2 _h2_sk1 _h2_sk2 {0.1876*scale_r}
L_h2_sk2 _h2_sk1 _h2_sk2 {0.00185n*scale_l}
L_h2 _h2_sk2 P2 {0.060037n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {6.62f*scale_c}
C_p1_ox P1 _p1_sub {26.46f*scale_c}
R_p1_sub _p1_sub GND {1250*scale_r}
C_p2_ox P2 _p2_sub {26.46f*scale_c}
R_p2_sub _p2_sub GND {1250*scale_r}
C_ct_ox CT _ct_sub {13.23f*scale_c}
R_ct_sub _ct_sub GND {1250*scale_r}
.ends ParallelDiffTank_2L_IHP_SG13G2_THICK
