* Sizing-aware lumped SPICE subcircuit for DualLayerSolenoid_manhattan (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DualLayerSolenoid_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.0398*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.1511*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.006n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.5664*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0056n*scale_l}
L_s _s_sk2 P2 {13.6371n*scale_l}
Cp P1 P2 {737.36f*scale_c}
C_p1_ox P1 GND {216.87f*scale_c}
C_p2_ox P2 GND {216.87f*scale_c}
.ends DualLayerSolenoid_PCB_FR4_2L
