* Sizing-aware lumped SPICE subcircuit for InterleavedDiffTransformer_CT_octagonal (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt InterleavedDiffTransformer_CT_IHP_SG13G2_THICK P1_P P1_N P2_P P2_N CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {2.7085*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.0962*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.2374n*scale_l}
L_pri _pri_sk1 P1_N {4.9522n*scale_l}
R_sec_dc P2_P _sec_dc {2.7499*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.0962*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.232n*scale_l}
L_sec _sec_sk1 P2_N {4.8437n*scale_l}
K_pri_sec L_pri L_sec 0.893
Cp1 P1_P P1_N {62.13f*scale_c}
Cp2 P2_P P2_N {106.94f*scale_c}
Ciw_p P1_P P2_P {1f*scale_c}
Ciw_n P1_N P2_N {1f*scale_c}
C_p1a_ox P1_P GND {35.41f*scale_c}
C_p1b_ox P1_N GND {35.41f*scale_c}
C_p2a_ox P2_P GND {68.76f*scale_c}
C_p2b_ox P2_N GND {68.76f*scale_c}
.ends InterleavedDiffTransformer_CT_IHP_SG13G2_THICK
