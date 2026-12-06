* Sizing-aware lumped SPICE subcircuit for BroadsideDualSpiral_Xfmr_octagonal (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BroadsideDualSpiral_Xfmr_PCB_ROGERS_RO4350B P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1_P _pri_dc {0.105*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {0.6142*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0244n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {2.3032*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0229n*scale_l}
L_pri _pri_sk2 P1_N {382.882n*scale_l}
R_sec_dc P2_P _sec_dc {0.105*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {0.6142*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0244n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {2.3032*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0229n*scale_l}
L_sec _sec_sk2 P2_N {382.882n*scale_l}
K_pri_sec L_pri L_sec 0.639
Cp1 P1_P P1_N {40516f*scale_c}
Cp2 P2_P P2_N {40516f*scale_c}
Ciw_p P1_P P2_P {17832.5f*scale_c}
Ciw_n P1_N P2_N {17832.5f*scale_c}
C_p1a_ox P1_P GND {11916.5f*scale_c}
C_p1b_ox P1_N GND {11916.5f*scale_c}
C_p2a_ox P2_P GND {11916.5f*scale_c}
C_p2b_ox P2_N GND {11916.5f*scale_c}
.ends BroadsideDualSpiral_Xfmr_PCB_ROGERS_RO4350B
