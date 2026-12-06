* Sizing-aware lumped SPICE subcircuit for DualLayerSolenoid_manhattan (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DualLayerSolenoid_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.0005*scale_r}
L_sa _sa_dc _mid {3.4226n*scale_l}
R_sb_dc _mid _sb_dc {0.0005*scale_r}
L_sb _sb_dc P2 {13.3809n*scale_l}
Cp1 P1 _mid {0.06f*scale_c}
Cp2 _mid P2 {0.06f*scale_c}
C_mid _mid GND {143.02f*scale_c}
C_p1_ox P1 GND {1.66f*scale_c}
C_p2_ox P2 GND {1.66f*scale_c}
.ends DualLayerSolenoid_PCB_FR4_2L
