* Sizing-aware lumped SPICE subcircuit for AsymmetricTransformer_1to2_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt AsymmetricTransformer_1to2_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0162*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.0946*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0038n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.3546*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0035n*scale_l}
L_pri _pri_sk2 P1_N {11.1425n*scale_l}
R_sec_dc P2_P _sec_dc {0.0239*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.1162*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0046n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.4358*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0043n*scale_l}
L_sec _sec_sk2 P2_N {12.0163n*scale_l}
K_pri_sec L_pri L_sec 0.309
Cp1 P1_P P1_N {458.98f*scale_c}
Cp2 P2_P P2_N {567.27f*scale_c}
Ciw_p P1_P P2_P {197.26f*scale_c}
Ciw_n P1_N P2_N {197.26f*scale_c}
C_p1a_ox P1_P GND {134.99f*scale_c}
C_p1b_ox P1_N GND {134.99f*scale_c}
C_p2a_ox P2_P GND {166.84f*scale_c}
C_p2b_ox P2_N GND {166.84f*scale_c}
.ends AsymmetricTransformer_1to2_PCB_FR4_2L
