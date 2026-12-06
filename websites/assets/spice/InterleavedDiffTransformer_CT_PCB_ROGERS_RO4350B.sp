* Sizing-aware lumped SPICE subcircuit for InterleavedDiffTransformer_CT_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt InterleavedDiffTransformer_CT_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0148*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.0864*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0034n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.3242*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0032n*scale_l}
L_pri _pri_sk2 P1_N {6.6205n*scale_l}
R_sec_dc P2_P _sec_dc {0.0213*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.0893*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0036n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {0.3349*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0033n*scale_l}
L_sec _sec_sk2 P2_N {6.4354n*scale_l}
K_pri_sec L_pri L_sec 0.221
Cp1 P1_P P1_N {226.7f*scale_c}
Cp2 P2_P P2_N {234.69f*scale_c}
Ciw_p P1_P P2_P {99.78f*scale_c}
Ciw_n P1_N P2_N {99.78f*scale_c}
C_p1a_ox P1_P GND {66.68f*scale_c}
C_p1b_ox P1_N GND {66.68f*scale_c}
C_p2a_ox P2_P GND {69.03f*scale_c}
C_p2b_ox P2_N GND {69.03f*scale_c}
.ends InterleavedDiffTransformer_CT_PCB_ROGERS_RO4350B
