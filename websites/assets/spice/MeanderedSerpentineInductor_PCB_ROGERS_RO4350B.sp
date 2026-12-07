* Sizing-aware lumped SPICE subcircuit for MeanderedSerpentineInductor_manhattan (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt MeanderedSerpentineInductor_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.0511*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {0.01355*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {0.0238n*scale_l}
L_sa _sa_sk1 _mid {34.631n*scale_l}
R_sb_dc _mid _sb_dc {0.0511*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {0.01355*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {0.0238n*scale_l}
L_sb _sb_sk1 P2 {57.7243n*scale_l}
Cp1 P1 _mid {783.58f*scale_c}
Cp2 _mid P2 {783.58f*scale_c}
C_mid _mid GND {1032.32f*scale_c}
C_p1_ox P1 GND {0.05f*scale_c}
C_p2_ox P2 GND {0.05f*scale_c}
.ends MeanderedSerpentineInductor_PCB_ROGERS_RO4350B
