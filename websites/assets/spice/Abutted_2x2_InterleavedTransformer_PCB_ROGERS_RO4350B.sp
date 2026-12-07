* Sizing-aware lumped SPICE subcircuit for Abutted_2x2_InterleavedTransformer (PCB_ROGERS_RO4350B)
* Topology kind: 2-port | Cell: 200000.0x200000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt Abutted_2x2_InterleavedTransformer_PCB_ROGERS_RO4350B P1 P2 P3 P4 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_pri_dc P1 _pri_dc {0.0978*scale_r}
R_pri_sk1 _pri_dc _pri_sk1 {359.522*scale_r}
L_pri_sk1 _pri_dc _pri_sk1 {0.0182n*scale_l}
R_pri_sk2 _pri_sk1 _pri_sk2 {1021.86*scale_r}
L_pri_sk2 _pri_sk1 _pri_sk2 {0.0424n*scale_l}
L_pri _pri_sk2 P2 {16.2724n*scale_l}
R_sec_dc P3 _sec_dc {0.0957*scale_r}
R_sec_sk1 _sec_dc _sec_sk1 {232.209*scale_r}
L_sec_sk1 _sec_dc _sec_sk1 {0.0001n*scale_l}
R_sec_sk2 _sec_sk1 _sec_sk2 {1159.52*scale_r}
L_sec_sk2 _sec_sk1 _sec_sk2 {0.0001n*scale_l}
L_sec _sec_sk2 P4 {6.0949n*scale_l}
K_pri_sec L_pri L_sec 0.634
Cp1 P1 P2 {23.73f*scale_c}
Cp2 P3 P4 {0.69f*scale_c}
Ciw_p P1 P3 {384.79f*scale_c}
Ciw_n P2 P4 {384.79f*scale_c}
C_p1a_ox P1 _p1a_sub {854.98f*scale_c}
R_p1a_sub _p1a_sub GND {11703.2*scale_r}
C_p1b_ox P2 _p1b_sub {854.98f*scale_c}
R_p1b_sub _p1b_sub GND {11703.2*scale_r}
C_p2a_ox P3 _p2a_sub {854.65f*scale_c}
R_p2a_sub _p2a_sub GND {11703.2*scale_r}
C_p2b_ox P4 _p2b_sub {854.65f*scale_c}
R_p2b_sub _p2b_sub GND {11703.2*scale_r}
.ends Abutted_2x2_InterleavedTransformer_PCB_ROGERS_RO4350B
