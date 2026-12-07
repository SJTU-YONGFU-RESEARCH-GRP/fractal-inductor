* Sizing-aware lumped SPICE subcircuit for Figure8DiffInductor_octagonal (IHP_SG13G2_THICK)
* Topology kind: tapped | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Figure8DiffInductor_IHP_SG13G2_THICK P1 P2 CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {0.7471*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {97.5016*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {5.61525n*scale_l}
L_h1 _h1_sk1 CT {75.004n*scale_l}
R_h2_dc CT _h2_dc {0.7471*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {97.5016*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {5.61525n*scale_l}
L_h2 _h2_sk1 P2 {75.004n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {49.86f*scale_c}
C_p1_ox P1 GND {2.82f*scale_c}
C_p2_ox P2 GND {2.82f*scale_c}
C_ct_ox CT GND {1.41f*scale_c}
.ends Figure8DiffInductor_IHP_SG13G2_THICK
