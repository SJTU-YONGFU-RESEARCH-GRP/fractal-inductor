* Sizing-aware lumped SPICE subcircuit for AsymmetricTransformer_2to3_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt AsymmetricTransformer_2to3_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.491*scale_r}
L_pri _pri_dc P1_N {260.007n*scale_l}
R_sec_dc P2_P _sec_dc {0.0524*scale_r}
L_sec _sec_dc P2_N {1252.16n*scale_l}
K_pri_sec L_pri L_sec 0.733
Ciw_p P1_P P2_P {15138.5f*scale_c}
Ciw_n P1_N P2_N {15138.5f*scale_c}
C_p1a_ox P1_P GND {7293.86f*scale_c}
C_p1b_ox P1_N GND {7293.86f*scale_c}
C_p2a_ox P2_P GND {15708.5f*scale_c}
C_p2b_ox P2_N GND {15708.5f*scale_c}
.ends AsymmetricTransformer_2to3_PCB_ROGERS_RO4350B
