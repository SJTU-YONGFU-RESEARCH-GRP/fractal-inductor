* Sizing-aware lumped SPICE subcircuit for OctagonalTaperedSpiral_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 1-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt OctagonalTaperedSpiral_PCB_ROGERS_RO4350B P1 P2 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_s_dc P1 _s_dc {0.1579*scale_r}
R_s_sk1 _s_dc _s_sk1 {0.9229*scale_r}
L_s_sk1 _s_dc _s_sk1 {0.0367n*scale_l}
R_s_sk2 _s_sk1 _s_sk2 {3.461*scale_r}
L_s_sk2 _s_sk1 _s_sk2 {0.0344n*scale_l}
L_s _s_sk2 P2 {200.894n*scale_l}
Cp P1 P2 {65179.6f*scale_c}
C_p1_ox P1 GND {19170.5f*scale_c}
C_p2_ox P2 GND {19170.5f*scale_c}
.ends OctagonalTaperedSpiral_PCB_ROGERS_RO4350B
