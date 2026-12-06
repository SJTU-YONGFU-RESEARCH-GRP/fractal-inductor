* Sizing-aware lumped SPICE subcircuit for AsymmetricTransformer_1to2_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt AsymmetricTransformer_1to2_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0032*scale_r}
L_pri _pri_dc P1_N {6.6026n*scale_l}
R_sec_dc P2_P _sec_dc {0.0046*scale_r}
L_sec _sec_dc P2_N {6.7913n*scale_l}
K_pri_sec L_pri L_sec 0.487
Cp1 P1_P P1_N {126.27f*scale_c}
Cp2 P2_P P2_N {426.29f*scale_c}
Ciw_p P1_P P2_P {1f*scale_c}
Ciw_n P1_N P2_N {1f*scale_c}
C_p1a_ox P1_P _p1a_sub {1.02f*scale_c}
R_p1a_sub _p1a_sub GND {218.8*scale_r}
C_p1b_ox P1_N _p1b_sub {1.02f*scale_c}
R_p1b_sub _p1b_sub GND {218.8*scale_r}
C_p2a_ox P2_P _p2a_sub {16116.3f*scale_c}
R_p2a_sub _p2a_sub GND {218.8*scale_r}
C_p2b_ox P2_N _p2b_sub {16116.3f*scale_c}
R_p2b_sub _p2b_sub GND {218.8*scale_r}
.ends AsymmetricTransformer_1to2_PCB_ROGERS_RO4350B
