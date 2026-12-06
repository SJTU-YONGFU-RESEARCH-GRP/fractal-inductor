* Sizing-aware lumped SPICE subcircuit for BroadsideDualSpiral_Xfmr_octagonal (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BroadsideDualSpiral_Xfmr_IHP_SG13G2_THICK P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.9518*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.2319*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.1253n*scale_l}
L_pri _pri_sk1 P1_N {3.0949n*scale_l}
R_sec_dc P2_P _sec_dc {15.8014*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.2319*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.1366n*scale_l}
L_sec _sec_sk1 P2_N {3.3218n*scale_l}
K_pri_sec L_pri L_sec 0.661
Cp2 P2_P P2_N {95.04f*scale_c}
Ciw_p P1_P P2_P {48.74f*scale_c}
Ciw_n P1_N P2_N {48.74f*scale_c}
C_p1a_ox P1_P GND {98.38f*scale_c}
C_p1b_ox P1_N GND {98.38f*scale_c}
C_p2a_ox P2_P GND {1f*scale_c}
C_p2b_ox P2_N GND {1f*scale_c}
.ends BroadsideDualSpiral_Xfmr_IHP_SG13G2_THICK
