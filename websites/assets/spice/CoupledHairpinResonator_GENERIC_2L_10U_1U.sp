* Sizing-aware lumped SPICE subcircuit for CoupledHairpinResonator_octagonal (GENERIC_2L_10U_1U)
* Topology kind: 2-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt CoupledHairpinResonator_GENERIC_2L_10U_1U P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.53*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {30.218*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.3978n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {13.1614*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.1732n*scale_l}
L_pri _pri_sk2 P1_N {1.5577n*scale_l}
R_sec_dc P2_P _sec_dc {0.5314*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {12.9447*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {45.6116n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {58.8758*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {1.4443n*scale_l}
L_sec _sec_sk2 P2_N {0.7259n*scale_l}
K_pri_sec L_pri L_sec 0.243
Cp1 P1_P P1_N {12.45f*scale_c}
Cp2 P2_P P2_N {56.3f*scale_c}
Ciw_p P1_P P2_P {22.56f*scale_c}
Ciw_n P1_N P2_N {22.56f*scale_c}
C_p1a_ox P1_P _p1a_sub {337.51f*scale_c}
R_p1a_sub _p1a_sub GND {4757.6*scale_r}
C_p1b_ox P1_N _p1b_sub {337.51f*scale_c}
R_p1b_sub _p1b_sub GND {4757.6*scale_r}
C_p2a_ox P2_P _p2a_sub {339.57f*scale_c}
R_p2a_sub _p2a_sub GND {4757.6*scale_r}
C_p2b_ox P2_N _p2b_sub {339.57f*scale_c}
R_p2b_sub _p2b_sub GND {4757.6*scale_r}
.ends CoupledHairpinResonator_GENERIC_2L_10U_1U
