* Sizing-aware lumped SPICE subcircuit for ParallelDoubleLoopInductor_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt ParallelDoubleLoopInductor_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.0464*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {48.1158*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {17.2965n*scale_l}
L_sa _sa_sk1 _mid {51.9676n*scale_l}
R_sb_dc _mid _sb_dc {0.0464*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {48.1158*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {17.2965n*scale_l}
L_sb _sb_sk1 P2 {207.997n*scale_l}
Cp1 P1 _mid {564.26f*scale_c}
Cp2 _mid P2 {564.26f*scale_c}
C_mid _mid GND {361.38f*scale_c}
C_p1_ox P1 GND {271.95f*scale_c}
C_p2_ox P2 GND {271.95f*scale_c}
.ends ParallelDoubleLoopInductor_PCB_ROGERS_RO4350B
