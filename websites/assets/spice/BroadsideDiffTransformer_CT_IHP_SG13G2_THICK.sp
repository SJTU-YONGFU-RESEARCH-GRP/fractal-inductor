* Sizing-aware lumped SPICE subcircuit for BroadsideDiffTransformer_CT_octagonal (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BroadsideDiffTransformer_CT_IHP_SG13G2_THICK P1_P P1_N P2_P P2_N CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.8296*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {2.7552*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0447n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.4304*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.1383n*scale_l}
L_pri _pri_sk2 P1_N {0.0478n*scale_l}
R_sec_dc P2_P _sec_dc {1.3729*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {500*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {100n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {1999.73*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {100n*scale_l}
L_sec _sec_sk2 P2_N {0.0544n*scale_l}
K_pri_sec L_pri L_sec 0.995
Cp1 P1_P P1_N {76.65f*scale_c}
Cp2 P2_P P2_N {649.52f*scale_c}
Ciw_p P1_P P2_P {1094.94f*scale_c}
Ciw_n P1_N P2_N {1094.94f*scale_c}
C_p1a_ox P1_P _p1a_sub {41812.3f*scale_c}
R_p1a_sub _p1a_sub GND {19146.3*scale_r}
C_p1b_ox P1_N _p1b_sub {41812.3f*scale_c}
R_p1b_sub _p1b_sub GND {19146.3*scale_r}
C_p2a_ox P2_P _p2a_sub {41623.4f*scale_c}
R_p2a_sub _p2a_sub GND {19146.3*scale_r}
C_p2b_ox P2_N _p2b_sub {41623.4f*scale_c}
R_p2b_sub _p2b_sub GND {19146.3*scale_r}
.ends BroadsideDiffTransformer_CT_IHP_SG13G2_THICK
