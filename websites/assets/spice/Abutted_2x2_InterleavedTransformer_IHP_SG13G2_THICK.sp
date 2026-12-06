* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_InterleavedTransformer (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 200.0x200.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_InterleavedTransformer_IHP_SG13G2_THICK P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {0.7939*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.6628*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0514n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {1.9035*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0472n*scale_l}
L_pri _pri_sk2 P2 {0.4938n*scale_l}
R_sec_dc P3 _sec_dc {0.7584*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {4.0606*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {3.2363n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {55.9648*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0631n*scale_l}
L_sec _sec_sk2 P4 {0.4177n*scale_l}
K_pri_sec L_pri L_sec 0.895
Cp1 P1 P2 {9f*scale_c}
Cp2 P3 P4 {9.22f*scale_c}
Ciw_p P1 P3 {2.02f*scale_c}
Ciw_n P2 P4 {2.02f*scale_c}
C_p1a_ox P1 GND {0.05f*scale_c}
C_p1b_ox P2 GND {0.05f*scale_c}
C_p2a_ox P3 GND {0.05f*scale_c}
C_p2b_ox P4 GND {0.05f*scale_c}
.ends Abutted_2x2_InterleavedTransformer_IHP_SG13G2_THICK
