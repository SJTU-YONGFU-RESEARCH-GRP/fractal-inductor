* Sizing-aware lumped SPICE subcircuit for InterleavedTransformer_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt InterleavedTransformer_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.019*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {7.5138*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {12.4505n*scale_l}
L_pri _pri_sk1 P1_N {259.009n*scale_l}
R_sec_dc P2_P _sec_dc {18.9098*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {7.5138*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {6.4156n*scale_l}
L_sec _sec_sk1 P2_N {138.313n*scale_l}
K_pri_sec L_pri L_sec 0.766
Cp2 P2_P P2_N {2265.07f*scale_c}
Ciw_p P1_P P2_P {4746.6f*scale_c}
Ciw_n P1_N P2_N {4746.6f*scale_c}
C_p1a_ox P1_P GND {1f*scale_c}
C_p1b_ox P1_N GND {1f*scale_c}
C_p2a_ox P2_P GND {5158.85f*scale_c}
C_p2b_ox P2_N GND {5158.85f*scale_c}
.ends InterleavedTransformer_PCB_ROGERS_RO4350B
