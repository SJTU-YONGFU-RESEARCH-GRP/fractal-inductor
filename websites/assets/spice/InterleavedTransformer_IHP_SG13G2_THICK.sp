* Sizing-aware lumped SPICE subcircuit for InterleavedTransformer_octagonal (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 100.0x100.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt InterleavedTransformer_IHP_SG13G2_THICK P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.3851*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {1.0172*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0105n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.7477*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0268n*scale_l}
L_pri _pri_sk2 P1_N {0.1376n*scale_l}
R_sec_dc P2_P _sec_dc {0.3389*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {2.7656*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {100n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {1.4125*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0824n*scale_l}
L_sec _sec_sk2 P2_N {0.0896n*scale_l}
K_pri_sec L_pri L_sec 0.743
Cp1 P1_P P1_N {8.69f*scale_c}
Cp2 P2_P P2_N {8.72f*scale_c}
Ciw_p P1_P P2_P {0.05f*scale_c}
Ciw_n P1_N P2_N {0.05f*scale_c}
C_p1a_ox P1_P GND {0.15f*scale_c}
C_p1b_ox P1_N GND {0.15f*scale_c}
C_p2a_ox P2_P GND {0.15f*scale_c}
C_p2b_ox P2_N GND {0.15f*scale_c}
.ends InterleavedTransformer_IHP_SG13G2_THICK
