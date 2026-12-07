* Sizing-aware lumped SPICE subcircuit for BranchLine90Coupler_octagonal (IHP_SG13G2_THICK)
* Topology kind: 1-port | Cell: 1000.0x1000.0 um
* Override scale_l/scale_r/scale_c on X-instance or regenerate from PCell sizing
.subckt BranchLine90Coupler_IHP_SG13G2_THICK P1_P P1_N P2_P P2_N GND params: scale_l=1.0 scale_r=1.0 scale_c=1.0
R_sa_dc P1_P _sa_dc {0.00445*scale_r}
R_sa_sk1 _sa_dc _sa_sk1 {0.00785*scale_r}
L_sa_sk1 _sa_dc _sa_sk1 {23.381n*scale_l}
L_sa _sa_sk1 _mid {0.0508n*scale_l}
R_sb_dc _mid _sb_dc {0.00445*scale_r}
R_sb_sk1 _sb_dc _sb_sk1 {0.00785*scale_r}
L_sb_sk1 _sb_dc _sb_sk1 {23.381n*scale_l}
L_sb _sb_sk1 P1_N {0.1105n*scale_l}
Cp1 P1_P _mid {47127f*scale_c}
Cp2 _mid P1_N {47127f*scale_c}
C_mid _mid GND {86401.3f*scale_c}
C_p1_ox P1_P GND {46847.8f*scale_c}
C_p2_ox P1_N GND {46847.8f*scale_c}
.ends BranchLine90Coupler_IHP_SG13G2_THICK
