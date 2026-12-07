* Sizing-aware lumped SPICE subcircuit for DualModeReconfigurableCoil_octagonal (PCB_FR4_2L)
* Topology kind: tapped | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DualModeReconfigurableCoil_PCB_FR4_2L P1 P2 TAP_MODE GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.0432*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {29.8927*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {14.5726n*scale_l}
L_h1 _h1_sk1 TAP_MODE {117.771n*scale_l}
R_h2_dc TAP_MODE _h2_dc {0.0432*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {29.8927*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {14.5726n*scale_l}
L_h2 _h2_sk1 P2 {117.771n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {605.13f*scale_c}
C_p1_ox P1 GND {377.3f*scale_c}
C_p2_ox P2 GND {377.3f*scale_c}
C_ct_ox TAP_MODE GND {188.65f*scale_c}
.ends DualModeReconfigurableCoil_PCB_FR4_2L
