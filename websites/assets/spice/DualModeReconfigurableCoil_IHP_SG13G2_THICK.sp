* Sizing-aware lumped SPICE subcircuit for DualModeReconfigurableCoil_octagonal (IHP_SG13G2_THICK)
* Topology kind: tapped | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt DualModeReconfigurableCoil_IHP_SG13G2_THICK P1 P2 TAP_MODE GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {1.10995*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {13.7837*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.40725n*scale_l}
L_h1 _h1_sk1 TAP_MODE {1.54156n*scale_l}
R_h2_dc TAP_MODE _h2_dc {1.10995*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {13.7837*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.40725n*scale_l}
L_h2 _h2_sk1 P2 {1.54156n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {7.54f*scale_c}
C_p1_ox P1 GND {16.16f*scale_c}
C_p2_ox P2 GND {16.16f*scale_c}
C_ct_ox TAP_MODE GND {8.08f*scale_c}
.ends DualModeReconfigurableCoil_IHP_SG13G2_THICK
