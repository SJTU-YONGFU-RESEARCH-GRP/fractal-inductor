* Sizing-aware lumped SPICE subcircuit for MultiPortCoupledArray_3L (PCB_ROGERS_RO4350B)
* Topology kind: n-port | Cell: 4000.0x4000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt MultiPortCoupled_3L_PCB_ROGERS_RO4350B W1 E1 W2 E2 W3 E3 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_l0_dc W1 _l0_dc {0.00166667*scale_r}
R_l0_sk1 _l0_dc _l0_sk1 {0.0166667*scale_r}
L_l0_sk1 _l0_dc _l0_sk1 {0.000666667n*scale_l}
R_l0_sk2 _l0_sk1 _l0_sk2 {0.0365667*scale_r}
L_l0_sk2 _l0_sk1 _l0_sk2 {0.000366667n*scale_l}
L_l0 _l0_sk2 E1 {0.9158n*scale_l}
Cp_0 W1 E1 {25.7233f*scale_c}
C_p0a_ox W1 GND {7.56667f*scale_c}
C_p0b_ox E1 GND {7.56667f*scale_c}
R_l1_dc W2 _l1_dc {0.00166667*scale_r}
R_l1_sk1 _l1_dc _l1_sk1 {0.0166667*scale_r}
L_l1_sk1 _l1_dc _l1_sk1 {0.000666667n*scale_l}
R_l1_sk2 _l1_sk1 _l1_sk2 {0.0365667*scale_r}
L_l1_sk2 _l1_sk1 _l1_sk2 {0.000366667n*scale_l}
L_l1 _l1_sk2 E2 {0.9158n*scale_l}
Cp_1 W2 E2 {25.7233f*scale_c}
C_p1a_ox W2 GND {7.56667f*scale_c}
C_p1b_ox E2 GND {7.56667f*scale_c}
R_l2_dc W3 _l2_dc {0.00166667*scale_r}
R_l2_sk1 _l2_dc _l2_sk1 {0.0166667*scale_r}
L_l2_sk1 _l2_dc _l2_sk1 {0.000666667n*scale_l}
R_l2_sk2 _l2_sk1 _l2_sk2 {0.0365667*scale_r}
L_l2_sk2 _l2_sk1 _l2_sk2 {0.000366667n*scale_l}
L_l2 _l2_sk2 E3 {0.9158n*scale_l}
Cp_2 W3 E3 {25.7233f*scale_c}
C_p2a_ox W3 GND {7.56667f*scale_c}
C_p2b_ox E3 GND {7.56667f*scale_c}
K_0_1 L_l0 L_l1 0.449
Ciw_0_1a W1 W2 {5.14467f*scale_c}
Ciw_0_1b E1 E2 {5.14467f*scale_c}
K_1_2 L_l1 L_l2 0.449
Ciw_1_2a W2 W3 {5.14467f*scale_c}
Ciw_1_2b E2 E3 {5.14467f*scale_c}
.ends MultiPortCoupled_3L_PCB_ROGERS_RO4350B
