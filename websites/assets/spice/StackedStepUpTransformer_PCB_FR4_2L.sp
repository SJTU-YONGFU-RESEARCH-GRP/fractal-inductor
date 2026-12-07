* Sizing-aware lumped SPICE subcircuit for StackedStepUpTransformer_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StackedStepUpTransformer_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.019*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {6.5845*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {16.7989n*scale_l}
L_pri _pri_sk1 P1_N {345.977n*scale_l}
R_sec_dc P2_P _sec_dc {9.2484*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {6.5845*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {21.2679n*scale_l}
L_sec _sec_sk1 P2_N {435.358n*scale_l}
K_pri_sec L_pri L_sec 0.927
Cp1 P1_P P1_N {258.58f*scale_c}
Cp2 P2_P P2_N {3619.45f*scale_c}
Ciw_p P1_P P2_P {39988.6f*scale_c}
Ciw_n P1_N P2_N {39988.6f*scale_c}
C_p1a_ox P1_P GND {1.02f*scale_c}
C_p1b_ox P1_N GND {1.02f*scale_c}
C_p2a_ox P2_P GND {7132.49f*scale_c}
C_p2b_ox P2_N GND {7132.49f*scale_c}
.ends StackedStepUpTransformer_PCB_FR4_2L
