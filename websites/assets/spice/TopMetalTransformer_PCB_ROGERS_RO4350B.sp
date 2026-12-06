* Sizing-aware lumped SPICE subcircuit for TopMetalTransformer_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt TopMetalTransformer_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0137*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.0804*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0032n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.3016*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.003n*scale_l}
L_pri _pri_sk2 P1_N {5.8997n*scale_l}
R_sec_dc P2_P _sec_dc {0.0195*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.0672*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0027n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.2519*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0025n*scale_l}
L_sec _sec_sk2 P2_N {3.7969n*scale_l}
K_pri_sec L_pri L_sec 0.256
Cp1 P1_P P1_N {210.78f*scale_c}
Cp2 P2_P P2_N {176.28f*scale_c}
Ciw_p P1_P P2_P {77.59f*scale_c}
Ciw_n P1_N P2_N {77.59f*scale_c}
C_p1a_ox P1_P GND {62f*scale_c}
C_p1b_ox P1_N GND {62f*scale_c}
C_p2a_ox P2_P GND {51.85f*scale_c}
C_p2b_ox P2_N GND {51.85f*scale_c}
.ends TopMetalTransformer_PCB_ROGERS_RO4350B
