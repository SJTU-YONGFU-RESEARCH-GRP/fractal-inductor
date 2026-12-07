* Sizing-aware lumped SPICE subcircuit for Abutted_2x1_DiffMeander (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 200000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x1_DiffMeander_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {1.68485*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {5.0218*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {13.9169n*scale_l}
L_sa _sa_sk1 _mid {124.508n*scale_l}
R_sb_dc _mid _sb_dc {1.68485*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {5.0218*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {13.9169n*scale_l}
L_sb _sb_sk1 P2 {250n*scale_l}
K_sec L_sa L_sb 0.561
Cp1 P1 _mid {1065.61f*scale_c}
Cp2 _mid P2 {1065.61f*scale_c}
C_mid _mid GND {1352.11f*scale_c}
C_p1_ox P1 GND {0.05f*scale_c}
C_p2_ox P2 GND {0.05f*scale_c}
.ends Abutted_2x1_DiffMeander_PCB_FR4_2L
