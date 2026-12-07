* Sizing-aware lumped SPICE subcircuit for EdgeBroadsideHybrid_Xfmr_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt EdgeBroadsideHybrid_Xfmr_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.0471*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {11.207*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0066n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {884.215*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.5127n*scale_l}
L_pri _pri_sk2 P1_N {5.4812n*scale_l}
R_sec_dc P2_P _sec_dc {0.092*scale_r}
L_sec _sec_dc P2_N {0.7234n*scale_l}
K_pri_sec L_pri L_sec 0.915
Cp1 P1_P P1_N {1.16f*scale_c}
Cp2 P2_P P2_N {1.17f*scale_c}
Ciw_p P1_P P2_P {170.66f*scale_c}
Ciw_n P1_N P2_N {170.66f*scale_c}
C_p1a_ox P1_P _p1a_sub {174.58f*scale_c}
R_p1a_sub _p1a_sub GND {17181.4*scale_r}
C_p1b_ox P1_N _p1b_sub {174.58f*scale_c}
R_p1b_sub _p1b_sub GND {17181.4*scale_r}
C_p2a_ox P2_P _p2a_sub {174.72f*scale_c}
R_p2a_sub _p2a_sub GND {17181.4*scale_r}
C_p2b_ox P2_N _p2b_sub {174.72f*scale_c}
R_p2b_sub _p2b_sub GND {17181.4*scale_r}
.ends EdgeBroadsideHybrid_Xfmr_PCB_ROGERS_RO4350B
