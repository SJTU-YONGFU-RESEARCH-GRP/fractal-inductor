* Sizing-aware lumped SPICE subcircuit for DualLayerSolenoid_manhattan (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DualLayerSolenoid_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.03245*scale_r}
L_sa _sa_dc _mid {3.5765n*scale_l}
R_sb_dc _mid _sb_dc {0.03245*scale_r}
L_sb _sb_dc P2 {7.3781n*scale_l}
Cp1 P1 _mid {0.05f*scale_c}
Cp2 _mid P2 {0.05f*scale_c}
C_mid _mid GND {34.67f*scale_c}
C_p1_ox P1 GND {0.05f*scale_c}
C_p2_ox P2 GND {0.05f*scale_c}
.ends DualLayerSolenoid_PCB_ROGERS_RO4350B
