* Sizing-aware lumped SPICE subcircuit for BranchLine90Coupler_octagonal (PCB_FR4_2L)
* Topology kind: 2-port | Cell: 6000.0x6000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BranchLine90Coupler_PCB_FR4_2L P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0057*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {807.879*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.1421n*scale_l}
L_pri _pri_sk1 P1_N {4.2697n*scale_l}
R_sec_dc P2_P _sec_dc {0.0057*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {9.2172*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {1.431n*scale_l}
L_sec _sec_sk1 P2_N {0.4219n*scale_l}
K_pri_sec L_pri L_sec 0.04
Cp1 P1_P P1_N {0.05f*scale_c}
Cp2 P2_P P2_N {0.05f*scale_c}
Ciw_p P1_P P2_P {80.64f*scale_c}
Ciw_n P1_N P2_N {80.64f*scale_c}
C_p1a_ox P1_P _p1a_sub {8122.56f*scale_c}
R_p1a_sub _p1a_sub GND {7987.6*scale_r}
C_p1b_ox P1_N _p1b_sub {8122.56f*scale_c}
R_p1b_sub _p1b_sub GND {7987.6*scale_r}
C_p2a_ox P2_P _p2a_sub {9713.43f*scale_c}
R_p2a_sub _p2a_sub GND {7987.6*scale_r}
C_p2b_ox P2_N _p2b_sub {9713.43f*scale_c}
R_p2b_sub _p2b_sub GND {7987.6*scale_r}
.ends BranchLine90Coupler_PCB_FR4_2L
