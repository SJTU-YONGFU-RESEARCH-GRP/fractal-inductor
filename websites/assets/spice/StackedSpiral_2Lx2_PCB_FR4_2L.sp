* Sizing-aware lumped SPICE subcircuit for StackedSpiral_2Lx2_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt StackedSpiral_2Lx2_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {20.1048*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {0.6369*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {24.9088n*scale_l}
L_sa _sa_sk1 _mid {26.9651n*scale_l}
R_sb_dc _mid _sb_dc {20.1048*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {0.6369*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {24.9088n*scale_l}
L_sb _sb_sk1 P2 {240.245n*scale_l}
Cp1 P1 _mid {18365f*scale_c}
Cp2 _mid P2 {18365f*scale_c}
C_mid _mid GND {52483.7f*scale_c}
C_p1_ox P1 GND {0.06f*scale_c}
C_p2_ox P2 GND {0.06f*scale_c}
.ends StackedSpiral_2Lx2_PCB_FR4_2L
