* Sizing-aware lumped SPICE subcircuit for Symmetric3Turn_CT_octagonal (GENERIC_2L_10U_1U)
* Topology kind: tapped | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Symmetric3Turn_CT_GENERIC_2L_10U_1U P1 P2 CT GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_h1_dc P1 _h1_dc {2.20285*scale_r}
R_h1_sk1 _h1_dc _h1_sk1 {0.21085*scale_r}
L_h1_sk1 _h1_dc _h1_sk1 {0.0084n*scale_l}
R_h1_sk2 _h1_sk1 _h1_sk2 {0.79065*scale_r}
L_h1_sk2 _h1_sk1 _h1_sk2 {0.00785n*scale_l}
L_h1 _h1_sk2 CT {8.11289n*scale_l}
R_h2_dc CT _h2_dc {2.20285*scale_r}
R_h2_sk1 _h2_dc _h2_sk1 {0.21085*scale_r}
L_h2_sk1 _h2_dc _h2_sk1 {0.0084n*scale_l}
R_h2_sk2 _h2_sk1 _h2_sk2 {0.79065*scale_r}
L_h2_sk2 _h2_sk1 _h2_sk2 {0.00785n*scale_l}
L_h2 _h2_sk2 P2 {8.11289n*scale_l}
K_sym L_h1 L_h2 0.35
Cp P1 P2 {201.38f*scale_c}
C_p1_ox P1 _p1_sub {805.52f*scale_c}
R_p1_sub _p1_sub GND {250*scale_r}
C_p2_ox P2 _p2_sub {805.52f*scale_c}
R_p2_sub _p2_sub GND {250*scale_r}
C_ct_ox CT _ct_sub {402.76f*scale_c}
R_ct_sub _ct_sub GND {250*scale_r}
.ends Symmetric3Turn_CT_GENERIC_2L_10U_1U
