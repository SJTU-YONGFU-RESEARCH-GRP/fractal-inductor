* Sizing-aware lumped SPICE subcircuit for Broadside_2to1_CT_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Broadside_2to1_CT_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0205*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.1199*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0048n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.4497*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0045n*scale_l}
L_pri _pri_sk2 P1_N {9.4252n*scale_l}
R_sec_dc P2_P _sec_dc {0.0115*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.0673*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0027n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.2523*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0025n*scale_l}
L_sec _sec_sk2 P2_N {4.3356n*scale_l}
K_pri_sec L_pri L_sec 0.239
Cp1 P1_P P1_N {316.41f*scale_c}
Cp2 P2_P P2_N {177.5f*scale_c}
Ciw_p P1_P P2_P {78.12f*scale_c}
Ciw_n P1_N P2_N {78.12f*scale_c}
C_p1a_ox P1_P GND {93.06f*scale_c}
C_p1b_ox P1_N GND {93.06f*scale_c}
C_p2a_ox P2_P GND {52.21f*scale_c}
C_p2b_ox P2_N GND {52.21f*scale_c}
.ends Broadside_2to1_CT_PCB_ROGERS_RO4350B
