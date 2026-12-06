* Sizing-aware lumped SPICE subcircuit for StepUpTransformer_1to3_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StepUpTransformer_1to3_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0475*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.2779*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0111n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {1.0419*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0104n*scale_l}
L_pri _pri_sk2 P1_N {174.105n*scale_l}
R_sec_dc P2_P _sec_dc {0.2621*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {1.5326*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.061n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {5.7471*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0572n*scale_l}
L_sec _sec_sk2 P2_N {2125.96n*scale_l}
K_pri_sec L_pri L_sec 0.252
Cp1 P1_P P1_N {18328.7f*scale_c}
Cp2 P2_P P2_N {101097f*scale_c}
Ciw_p P1_P P2_P {8067.07f*scale_c}
Ciw_n P1_N P2_N {8067.07f*scale_c}
C_p1a_ox P1_P GND {5390.78f*scale_c}
C_p1b_ox P1_N GND {5390.78f*scale_c}
C_p2a_ox P2_P GND {29734.4f*scale_c}
C_p2b_ox P2_N GND {29734.4f*scale_c}
.ends StepUpTransformer_1to3_PCB_ROGERS_RO4350B
