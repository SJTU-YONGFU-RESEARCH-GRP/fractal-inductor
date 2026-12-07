* Sizing-aware lumped SPICE subcircuit for InterleavedMarchandBalun_octagonal (IHP_SG13G2_THICK)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt InterleavedMarchandBalun_IHP_SG13G2_THICK P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {11.0549*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {10.6966*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.8828n*scale_l}
L_pri _pri_sk1 P1_N {24.9159n*scale_l}
R_sec_dc P2_P _sec_dc {12.9284*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {10.6966*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0788n*scale_l}
L_sec _sec_sk1 P2_N {8.8363n*scale_l}
K_pri_sec L_pri L_sec 0.625
Cp1 P1_P P1_N {4.81f*scale_c}
Cp2 P2_P P2_N {66.95f*scale_c}
Ciw_p P1_P P2_P {27751.5f*scale_c}
Ciw_n P1_N P2_N {27751.5f*scale_c}
C_p1a_ox P1_P _p1a_sub {18250.8f*scale_c}
R_p1a_sub _p1a_sub GND {27.4*scale_r}
C_p1b_ox P1_N _p1b_sub {18250.8f*scale_c}
R_p1b_sub _p1b_sub GND {27.4*scale_r}
C_p2a_ox P2_P _p2a_sub {17548.5f*scale_c}
R_p2a_sub _p2a_sub GND {27.4*scale_r}
C_p2b_ox P2_N _p2b_sub {17548.5f*scale_c}
R_p2b_sub _p2b_sub GND {27.4*scale_r}
.ends InterleavedMarchandBalun_IHP_SG13G2_THICK
