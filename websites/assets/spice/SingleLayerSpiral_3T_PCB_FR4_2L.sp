* Sizing-aware lumped SPICE subcircuit for SingleLayerSpiral_3T_octagonal (PCB_FR4_2L)
* Topology kind: 1-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt SingleLayerSpiral_3T_PCB_FR4_2L P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1 _sa_dc {0.00885*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {0.1301*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {0.14665n*scale_l}
L_sa _sa_sk1 _mid {8.9696n*scale_l}
R_sb_dc _mid _sb_dc {0.00885*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {0.1301*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {0.14665n*scale_l}
L_sb _sb_sk1 P2 {20.5075n*scale_l}
Cp1 P1 _mid {662.03f*scale_c}
Cp2 _mid P2 {662.03f*scale_c}
C_mid _mid GND {6.42f*scale_c}
C_p1_ox P1 GND {106.63f*scale_c}
C_p2_ox P2 GND {106.63f*scale_c}
.ends SingleLayerSpiral_3T_PCB_FR4_2L
