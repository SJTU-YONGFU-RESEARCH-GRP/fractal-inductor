* Sizing-aware lumped SPICE subcircuit for OctagonalTaperedSpiral_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt OctagonalTaperedSpiral_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.0245*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.1315*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0052n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {0.4933*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0049n*scale_l}
L_s _s_sk2 P2 {6.6447n*scale_l}
Cp P1 P2 {376.41f*scale_c}
C_p1_ox P1 GND {110.71f*scale_c}
C_p2_ox P2 GND {110.71f*scale_c}
.ends OctagonalTaperedSpiral_PCB_ROGERS_RO4350B
