| Symbol / Parameter | Description | Example Value |
| --- | --- | --- |
| eps_r | Substrate relative permittivity | 4.3 (FR4-like) |
| h | Substrate thickness | 0.8-1.6 mm |
| p | Matrix cell pitch | 1.0 mm |
| N x N | Design matrix dimensions | 21 x 21 to 33 x 33 |
| f_min, f_max | Frequency range (optimization) | 2.0-2.5 GHz |
| Z_0 | Port reference impedance | 50 Ohm |
| Excitation | FDTD stimulus type | Gaussian Pulse |
| nr_ts (F / A) | Timesteps (Fast / Accurate) | 5,000 / 50,000 |
| Mesh (F / A) | Density (Fast / Accurate) | 10 / 20 cells/lambda |
| Boundary (F / A) | Absorbing type (Fast / Accurate) | MUR / PML |
| Two-tier threshold | Rerun with accurate sim if min S11 <= (dB) | -15 |
| floor_db | S-parameter clipping floor | -30 dB |
| N_pop, N_gen | Population / generation count | 20, 45 |
