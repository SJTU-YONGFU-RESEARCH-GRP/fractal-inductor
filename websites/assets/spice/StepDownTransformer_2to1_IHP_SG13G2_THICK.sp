* Sizing-aware lumped SPICE subcircuit for StepDownTransformer_2to1_octagonal (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StepDownTransformer_2to1_IHP_SG13G2_THICK P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.554*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.0001*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {9.9974n*scale_l}
L_pri _pri_sk1 P1_N {209.949n*scale_l}
R_sec_dc P2_P _sec_dc {19.9743*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.0001*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {7.6941n*scale_l}
L_sec _sec_sk1 P2_N {163.883n*scale_l}
K_pri_sec L_pri L_sec 0.679
Ciw_p P1_P P2_P {217.37f*scale_c}
Ciw_n P1_N P2_N {217.37f*scale_c}
C_p1a_ox P1_P _p1a_sub {1.23f*scale_c}
R_p1a_sub _p1a_sub GND {498.4*scale_r}
C_p1b_ox P1_N _p1b_sub {1.23f*scale_c}
R_p1b_sub _p1b_sub GND {498.4*scale_r}
C_p2a_ox P2_P _p2a_sub {182.33f*scale_c}
R_p2a_sub _p2a_sub GND {498.4*scale_r}
C_p2b_ox P2_N _p2b_sub {182.33f*scale_c}
R_p2b_sub _p2b_sub GND {498.4*scale_r}
.ends StepDownTransformer_2to1_IHP_SG13G2_THICK
