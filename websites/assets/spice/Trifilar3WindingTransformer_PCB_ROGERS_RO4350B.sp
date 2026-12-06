* Sizing-aware lumped SPICE subcircuit for Trifilar3WindingTransformer_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: n-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Trifilar3WindingTransformer_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N P3_P P3_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_l0_dc P1_P _l0_dc {0.0243333*scale_r}
R_l0_sk1 _l0_dc _l0_sk1 {0.142333*scale_r}
L_l0_sk1 _l0_dc _l0_sk1 {0.00566667n*scale_l}
R_l0_sk2 _l0_sk1 _l0_sk2 {0.533767*scale_r}
L_l0_sk2 _l0_sk1 _l0_sk2 {0.0053n*scale_l}
L_l0 _l0_sk2 P1_N {92.3865n*scale_l}
Cp_0 P1_P P1_N {9389.42f*scale_c}
C_p0a_ox P1_P GND {2761.59f*scale_c}
C_p0b_ox P1_N GND {2761.59f*scale_c}
R_l1_dc P2_P _l1_dc {0.0243333*scale_r}
R_l1_sk1 _l1_dc _l1_sk1 {0.142333*scale_r}
L_l1_sk1 _l1_dc _l1_sk1 {0.00566667n*scale_l}
R_l1_sk2 _l1_sk1 _l1_sk2 {0.533767*scale_r}
L_l1_sk2 _l1_sk1 _l1_sk2 {0.0053n*scale_l}
L_l1 _l1_sk2 P2_N {92.3865n*scale_l}
Cp_1 P2_P P2_N {9389.42f*scale_c}
C_p1a_ox P2_P GND {2761.59f*scale_c}
C_p1b_ox P2_N GND {2761.59f*scale_c}
R_l2_dc P3_P _l2_dc {0.0243333*scale_r}
R_l2_sk1 _l2_dc _l2_sk1 {0.142333*scale_r}
L_l2_sk1 _l2_dc _l2_sk1 {0.00566667n*scale_l}
R_l2_sk2 _l2_sk1 _l2_sk2 {0.533767*scale_r}
L_l2_sk2 _l2_sk1 _l2_sk2 {0.0053n*scale_l}
L_l2 _l2_sk2 P3_N {92.3865n*scale_l}
Cp_2 P3_P P3_N {9389.42f*scale_c}
C_p2a_ox P3_P GND {2761.59f*scale_c}
C_p2b_ox P3_N GND {2761.59f*scale_c}
K_0_1 L_l0 L_l1 0.95
Ciw_0_1a P1_P P2_P {1877.88f*scale_c}
Ciw_0_1b P1_N P2_N {1877.88f*scale_c}
K_1_2 L_l1 L_l2 0.95
Ciw_1_2a P2_P P3_P {1877.88f*scale_c}
Ciw_1_2b P2_N P3_N {1877.88f*scale_c}
.ends Trifilar3WindingTransformer_PCB_ROGERS_RO4350B
