* Sizing-aware lumped SPICE subcircuit for EdgeBroadsideHybrid_Xfmr_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt EdgeBroadsideHybrid_Xfmr_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {1.4218*scale_r}
L_pri _pri_dc P1_N {291.84n*scale_l}
R_sec_dc P2_P _sec_dc {0.0368*scale_r}
L_sec _sec_dc P2_N {210.818n*scale_l}
K_pri_sec L_pri L_sec 0.979
Cp1 P1_P P1_N {1381.49f*scale_c}
Cp2 P2_P P2_N {9276.51f*scale_c}
Ciw_p P1_P P2_P {12862.1f*scale_c}
Ciw_n P1_N P2_N {12862.1f*scale_c}
C_p1a_ox P1_P GND {275.49f*scale_c}
C_p1b_ox P1_N GND {275.49f*scale_c}
C_p2a_ox P2_P GND {3640.54f*scale_c}
C_p2b_ox P2_N GND {3640.54f*scale_c}
.ends EdgeBroadsideHybrid_Xfmr_PCB_ROGERS_RO4350B
