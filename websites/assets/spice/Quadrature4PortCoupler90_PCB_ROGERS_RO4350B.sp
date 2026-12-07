* Sizing-aware lumped SPICE subcircuit for Quadrature4PortCoupler90_manhattan (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Quadrature4PortCoupler90_PCB_ROGERS_RO4350B P_IN P_ISO P_THRU P_COUPLED GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P_IN _sa_dc {25*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {36.0662*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {25n*scale_l}
L_sa _sa_sk1 _mid {250n*scale_l}
R_sb_dc _mid _sb_dc {25*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {36.0662*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {25n*scale_l}
L_sb _sb_sk1 P_ISO {250n*scale_l}
K_sec L_sa L_sb 0.9
Cp1 P_IN _mid {0.05f*scale_c}
Cp2 _mid P_ISO {0.05f*scale_c}
C_mid _mid GND {249.45f*scale_c}
C_p1_ox P_IN GND {0.05f*scale_c}
C_p2_ox P_ISO GND {0.05f*scale_c}
.ends Quadrature4PortCoupler90_PCB_ROGERS_RO4350B
