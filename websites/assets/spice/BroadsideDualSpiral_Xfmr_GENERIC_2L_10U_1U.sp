* Sizing-aware lumped SPICE subcircuit for BroadsideDualSpiral_Xfmr_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BroadsideDualSpiral_Xfmr_GENERIC_2L_10U_1U P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.4034*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.5523*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.1097n*scale_l}
L_pri _pri_sk1 P1_N {3.0423n*scale_l}
R_sec_dc P2_P _sec_dc {11.8245*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.5523*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.1499n*scale_l}
L_sec _sec_sk1 P2_N {3.8466n*scale_l}
K_pri_sec L_pri L_sec 0.905
Cp1 P1_P P1_N {304.23f*scale_c}
Cp2 P2_P P2_N {71.02f*scale_c}
Ciw_p P1_P P2_P {4261.96f*scale_c}
Ciw_n P1_N P2_N {4261.96f*scale_c}
C_p1a_ox P1_P _p1a_sub {1f*scale_c}
R_p1a_sub _p1a_sub GND {2.2*scale_r}
C_p1b_ox P1_N _p1b_sub {1f*scale_c}
R_p1b_sub _p1b_sub GND {2.2*scale_r}
C_p2a_ox P2_P _p2a_sub {387.83f*scale_c}
R_p2a_sub _p2a_sub GND {2.2*scale_r}
C_p2b_ox P2_N _p2b_sub {387.83f*scale_c}
R_p2b_sub _p2b_sub GND {2.2*scale_r}
.ends BroadsideDualSpiral_Xfmr_GENERIC_2L_10U_1U
