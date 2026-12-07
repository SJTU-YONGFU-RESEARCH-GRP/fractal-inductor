* Sizing-aware lumped SPICE subcircuit for MultiPortCoupledArray_3L (PCB_ROGERS_RO4350B)
* Topology kind: n-port | Cell: 100000.0x100000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt MultiPortCoupled_3L_PCB_ROGERS_RO4350B W1 E1 W2 E2 W3 E3 GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_l0_dc W1 _l0_dc {0.00676667*scale_r}
R_l0_sk1 _l0_dc _l0_sk1 {3.56417*scale_r}
L_l0_sk1 _l0_dc _l0_sk1 {0.0951333n*scale_l}
L_l0 _l0_sk1 E1 {0.153467n*scale_l}
R_l1_dc W2 _l1_dc {0.00676667*scale_r}
R_l1_sk1 _l1_dc _l1_sk1 {3.56417*scale_r}
L_l1_sk1 _l1_dc _l1_sk1 {0.0951333n*scale_l}
L_l1 _l1_sk1 E2 {0.153467n*scale_l}
R_l2_dc W3 _l2_dc {0.00676667*scale_r}
R_l2_sk1 _l2_dc _l2_sk1 {3.56417*scale_r}
L_l2_sk1 _l2_dc _l2_sk1 {0.0951333n*scale_l}
L_l2 _l2_sk1 E3 {0.153467n*scale_l}
K_0_1 L_l0 L_l1 0.55
Ciw_0_1a W1 W2 {1f*scale_c}
Ciw_0_1b E1 E2 {1f*scale_c}
K_1_2 L_l1 L_l2 0.55
Ciw_1_2a W2 W3 {1f*scale_c}
Ciw_1_2b E2 E3 {1f*scale_c}
.ends MultiPortCoupled_3L_PCB_ROGERS_RO4350B
