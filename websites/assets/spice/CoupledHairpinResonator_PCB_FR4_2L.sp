* Sizing-aware lumped SPICE subcircuit for CoupledHairpinResonator_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt CoupledHairpinResonator_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0432*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {500*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0031n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {0.8885*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0663n*scale_l}
L_pri _pri_sk2 P1_N {5.6905n*scale_l}
R_sec_dc P2_P _sec_dc {0.0432*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {10.9295*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {55.603n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {89.8765*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {5.0559n*scale_l}
L_sec _sec_sk2 P2_N {0.016n*scale_l}
K_pri_sec L_pri L_sec 0.887
Cp1 P1_P P1_N {49.53f*scale_c}
Cp2 P2_P P2_N {140.84f*scale_c}
Ciw_p P1_P P2_P {36.15f*scale_c}
Ciw_n P1_N P2_N {36.15f*scale_c}
C_p1a_ox P1_P _p1a_sub {41658.5f*scale_c}
R_p1a_sub _p1a_sub GND {20000*scale_r}
C_p1b_ox P1_N _p1b_sub {41658.5f*scale_c}
R_p1b_sub _p1b_sub GND {20000*scale_r}
C_p2a_ox P2_P _p2a_sub {41658.8f*scale_c}
R_p2a_sub _p2a_sub GND {20000*scale_r}
C_p2b_ox P2_N _p2b_sub {41658.8f*scale_c}
R_p2b_sub _p2b_sub GND {20000*scale_r}
.ends CoupledHairpinResonator_PCB_FR4_2L
