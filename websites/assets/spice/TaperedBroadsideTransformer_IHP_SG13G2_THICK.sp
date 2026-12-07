* Sizing-aware lumped SPICE subcircuit for TaperedBroadsideTransformer_octagonal (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt TaperedBroadsideTransformer_IHP_SG13G2_THICK P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {2.4553*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.0656*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.2281n*scale_l}
L_pri _pri_sk1 P1_N {5.0521n*scale_l}
R_sec_dc P2_P _sec_dc {0.417*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.0656*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.2365n*scale_l}
L_sec _sec_sk1 P2_N {5.2211n*scale_l}
K_pri_sec L_pri L_sec 0.959
Cp1 P1_P P1_N {122.57f*scale_c}
Cp2 P2_P P2_N {139.87f*scale_c}
Ciw_p P1_P P2_P {1f*scale_c}
Ciw_n P1_N P2_N {1f*scale_c}
C_p1a_ox P1_P GND {65.02f*scale_c}
C_p1b_ox P1_N GND {65.02f*scale_c}
C_p2a_ox P2_P GND {26.03f*scale_c}
C_p2b_ox P2_N GND {26.03f*scale_c}
.ends TaperedBroadsideTransformer_IHP_SG13G2_THICK
