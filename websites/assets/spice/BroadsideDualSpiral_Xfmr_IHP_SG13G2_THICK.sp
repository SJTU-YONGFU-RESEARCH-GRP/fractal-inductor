* Sizing-aware lumped SPICE subcircuit for BroadsideDualSpiral_Xfmr_octagonal (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BroadsideDualSpiral_Xfmr_IHP_SG13G2_THICK P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.9095*scale_r}
L_pri _pri_dc P1_N {1.148n*scale_l}
R_sec_dc P2_P _sec_dc {1.2725*scale_r}
L_sec _sec_dc P2_N {14.0285n*scale_l}
K_pri_sec L_pri L_sec 0.995
Cp1 P1_P P1_N {18197.9f*scale_c}
Cp2 P2_P P2_N {164.1f*scale_c}
Ciw_p P1_P P2_P {719.06f*scale_c}
Ciw_n P1_N P2_N {719.06f*scale_c}
C_p1a_ox P1_P _p1a_sub {315.26f*scale_c}
R_p1a_sub _p1a_sub GND {1425.1*scale_r}
C_p1b_ox P1_N _p1b_sub {315.26f*scale_c}
R_p1b_sub _p1b_sub GND {1425.1*scale_r}
C_p2a_ox P2_P _p2a_sub {357.44f*scale_c}
R_p2a_sub _p2a_sub GND {1425.1*scale_r}
C_p2b_ox P2_N _p2b_sub {357.44f*scale_c}
R_p2b_sub _p2b_sub GND {1425.1*scale_r}
.ends BroadsideDualSpiral_Xfmr_IHP_SG13G2_THICK
