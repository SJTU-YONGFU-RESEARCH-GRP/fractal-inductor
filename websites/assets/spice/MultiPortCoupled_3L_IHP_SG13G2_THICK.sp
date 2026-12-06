* Sizing-aware lumped SPICE subcircuit for MultiPortCoupledArray_3L (IHP_SG13G2_THICK)
* Topology kind: n-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt MultiPortCoupled_3L_IHP_SG13G2_THICK W1 E1 W2 E2 W3 E3 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_l0_dc W1 _l0_dc {0.0964667*scale_r}
R_l0_sk1 _l0_dc _l0_sk1 {0.0581333*scale_r}
L_l0_sk1 _l0_dc _l0_sk1 {0.0029n*scale_l}
R_l0_sk2 _l0_sk1 _l0_sk2 {0.131133*scale_r}
L_l0_sk2 _l0_sk1 _l0_sk2 {0.00206667n*scale_l}
L_l0 _l0_sk2 E1 {0.0136333n*scale_l}
Cp_0 W1 E1 {0.0166667f*scale_c}
C_p0a_ox W1 _p0a_sub {0.223333f*scale_c}
R_p0a_sub _p0a_sub GND {19994.2*scale_r}
C_p0b_ox E1 _p0b_sub {0.223333f*scale_c}
R_p0b_sub _p0b_sub GND {19994.2*scale_r}
R_l1_dc W2 _l1_dc {0.0964667*scale_r}
R_l1_sk1 _l1_dc _l1_sk1 {0.0581333*scale_r}
L_l1_sk1 _l1_dc _l1_sk1 {0.0029n*scale_l}
R_l1_sk2 _l1_sk1 _l1_sk2 {0.131133*scale_r}
L_l1_sk2 _l1_sk1 _l1_sk2 {0.00206667n*scale_l}
L_l1 _l1_sk2 E2 {0.0136333n*scale_l}
Cp_1 W2 E2 {0.0166667f*scale_c}
C_p1a_ox W2 _p1a_sub {0.223333f*scale_c}
R_p1a_sub _p1a_sub GND {19994.2*scale_r}
C_p1b_ox E2 _p1b_sub {0.223333f*scale_c}
R_p1b_sub _p1b_sub GND {19994.2*scale_r}
R_l2_dc W3 _l2_dc {0.0964667*scale_r}
R_l2_sk1 _l2_dc _l2_sk1 {0.0581333*scale_r}
L_l2_sk1 _l2_dc _l2_sk1 {0.0029n*scale_l}
R_l2_sk2 _l2_sk1 _l2_sk2 {0.131133*scale_r}
L_l2_sk2 _l2_sk1 _l2_sk2 {0.00206667n*scale_l}
L_l2 _l2_sk2 E3 {0.0136333n*scale_l}
Cp_2 W3 E3 {0.0166667f*scale_c}
C_p2a_ox W3 _p2a_sub {0.223333f*scale_c}
R_p2a_sub _p2a_sub GND {19994.2*scale_r}
C_p2b_ox E3 _p2b_sub {0.223333f*scale_c}
R_p2b_sub _p2b_sub GND {19994.2*scale_r}
K_0_1 L_l0 L_l1 0.55
Ciw_0_1a W1 W2 {1f*scale_c}
Ciw_0_1b E1 E2 {1f*scale_c}
K_1_2 L_l1 L_l2 0.55
Ciw_1_2a W2 W3 {1f*scale_c}
Ciw_1_2b E2 E3 {1f*scale_c}
.ends MultiPortCoupled_3L_IHP_SG13G2_THICK
