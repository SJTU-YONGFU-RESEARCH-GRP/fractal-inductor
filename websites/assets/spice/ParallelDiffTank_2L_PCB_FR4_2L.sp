* Sizing-aware lumped SPICE subcircuit for ParallelDiffTank_octagonal (PCB_FR4_2L)
* Topology kind: tapped | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt ParallelDiffTank_2L_PCB_FR4_2L P1 P2 CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.0109*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {20.1949*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.4808n*scale_l}
L_h1 _h1_sk1 CT {2.98815n*scale_l}
R_h2_dc CT _h2_dc {0.0109*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {20.1949*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.4808n*scale_l}
L_h2 _h2_sk1 P2 {2.98815n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {68.94f*scale_c}
C_p1_ox P1 GND {17.12f*scale_c}
C_p2_ox P2 GND {17.12f*scale_c}
C_ct_ox CT GND {8.56f*scale_c}
.ends ParallelDiffTank_2L_PCB_FR4_2L
