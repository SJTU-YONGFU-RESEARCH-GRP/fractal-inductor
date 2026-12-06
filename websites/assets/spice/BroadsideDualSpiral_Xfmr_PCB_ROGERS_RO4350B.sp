* Sizing-aware lumped SPICE subcircuit for BroadsideDualSpiral_Xfmr_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BroadsideDualSpiral_Xfmr_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.021*scale_r}
L_pri _pri_dc P1_N {297.928n*scale_l}
R_sec_dc P2_P _sec_dc {0.021*scale_r}
L_sec _sec_dc P2_N {215.602n*scale_l}
K_pri_sec L_pri L_sec 0.638
Cp2 P2_P P2_N {0.02f*scale_c}
Ciw_p P1_P P2_P {2516.36f*scale_c}
Ciw_n P1_N P2_N {2516.36f*scale_c}
C_p1a_ox P1_P GND {2721.85f*scale_c}
C_p1b_ox P1_N GND {2721.85f*scale_c}
C_p2a_ox P2_P GND {4601.28f*scale_c}
C_p2b_ox P2_N GND {4601.28f*scale_c}
.ends BroadsideDualSpiral_Xfmr_PCB_ROGERS_RO4350B
