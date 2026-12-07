* Sizing-aware lumped SPICE subcircuit for PlanarMarchandBalun_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt PlanarMarchandBalun_PCB_ROGERS_RO4350B P_UNBAL GND P_BAL_P P_BAL_N CT_GND GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P_UNBAL _pri_dc {0.3828*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {4.4898*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {16.0816n*scale_l}
L_pri _pri_sk1 GND {331.325n*scale_l}
R_sec_dc P_BAL_P _sec_dc {0.0191*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {4.4898*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {15.0487n*scale_l}
L_sec _sec_sk1 P_BAL_N {310.667n*scale_l}
K_pri_sec L_pri L_sec 0.986
Cp1 P_UNBAL GND {3847.47f*scale_c}
Ciw_p P_UNBAL P_BAL_P {60000f*scale_c}
Ciw_n GND P_BAL_N {60000f*scale_c}
C_p1a_ox P_UNBAL _p1a_sub {50.77f*scale_c}
R_p1a_sub _p1a_sub GND {500*scale_r}
C_p1b_ox GND _p1b_sub {50.77f*scale_c}
R_p1b_sub _p1b_sub GND {500*scale_r}
C_p2a_ox P_BAL_P _p2a_sub {14586.9f*scale_c}
R_p2a_sub _p2a_sub GND {500*scale_r}
C_p2b_ox P_BAL_N _p2b_sub {14586.9f*scale_c}
R_p2b_sub _p2b_sub GND {500*scale_r}
.ends PlanarMarchandBalun_PCB_ROGERS_RO4350B
