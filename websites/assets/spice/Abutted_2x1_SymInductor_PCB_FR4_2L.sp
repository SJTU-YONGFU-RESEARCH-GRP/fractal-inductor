* Sizing-aware lumped SPICE subcircuit for Abutted_2x1_SymInductor (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 200000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x1_SymInductor_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {2.10605*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {98.5952*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {25n*scale_l}
L_sa _sa_sk1 _mid {250n*scale_l}
R_sb_dc _mid _sb_dc {2.10605*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {98.5952*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {25n*scale_l}
L_sb _sb_sk1 P2 {116.671n*scale_l}
K_sec L_sa L_sb 0.358
Cp1 P1 _mid {1432.42f*scale_c}
Cp2 _mid P2 {1432.42f*scale_c}
C_mid _mid GND {298.35f*scale_c}
C_p1_ox P1 GND {419.31f*scale_c}
C_p2_ox P2 GND {419.31f*scale_c}
.ends Abutted_2x1_SymInductor_PCB_FR4_2L
