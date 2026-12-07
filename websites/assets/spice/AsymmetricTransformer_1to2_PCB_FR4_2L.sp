* Sizing-aware lumped SPICE subcircuit for AsymmetricTransformer_1to2_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt AsymmetricTransformer_1to2_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.019*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {12.5462*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {15.3762n*scale_l}
L_pri _pri_sk1 P1_N {317.523n*scale_l}
R_sec_dc P2_P _sec_dc {20*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {12.5462*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {46.1151n*scale_l}
L_sec _sec_sk1 P2_N {932.302n*scale_l}
K_pri_sec L_pri L_sec 0.668
Cp1 P1_P P1_N {518.22f*scale_c}
Cp2 P2_P P2_N {3398.29f*scale_c}
Ciw_p P1_P P2_P {9525.41f*scale_c}
Ciw_n P1_N P2_N {9525.41f*scale_c}
C_p1a_ox P1_P GND {1f*scale_c}
C_p1b_ox P1_N GND {1f*scale_c}
C_p2a_ox P2_P GND {2457.84f*scale_c}
C_p2b_ox P2_N GND {2457.84f*scale_c}
.ends AsymmetricTransformer_1to2_PCB_FR4_2L
