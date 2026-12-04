# Central evaluation: accuracy and certified bounds by regime

Init A, uniform disorder, all R pooled. Accuracy uses only non-trivial cells (0.01 < P_ref < 0.99). Each cell: `k/n` = cells within 0.01 of the reference out of n, then median (max) |error|, for the method's single PRIMARY variant (fixed across regimes: the variant with most cells within tolerance overall; every variant is in eval_matrix.csv). Second line: certificates pooled over all variants — `cert a/b/n` = intervals of width <= 1e-2 / non-vacuous / supplied, labelled rigorous or rigorous-probabilistic by the method. A `!` marks rigorous-labelled intervals that miss the reference interval.

Regimes: W->0: W<1 | weak: W=1,2 | mid: W=4 | strong: W=8,16 | W->inf: W>16; short t<=1, mid 1<t<=16, long t>=32.

Primary variants: M02=`ED_L24_periodic`; M03=`chebyshev_locality`; M04=`moment_chebyshev_N22`; M05=`dyson_W2`; M06=`cpa_ladder`; M07=`boltz_cell`; M08=`NZ2`; M09=`p4_d13`; M10=`short_mc`; M11=`None`; M12=`sct`; M13=`one_loop`; M14=`multilevel_ball`; M15=`blocked`; M16=`cactus_base`; M17=`None`; M18=`None`; M19=`tt_coherence_T8`; M20=`tol`; M21=`molecular_nc16_m8`; M22=`chebyshev_L112`; M24=`None`; M25=`jacobi_L8_polish`; M26=`m01_anderson`; M27=`gauss_q3_k7`; M28=`D_SCBA_kbe_trace_normalized`; M29=`pairs1`


## time: short

| method | W->0 | weak | mid | strong | W->inf |
|---|---|---|---|---|---|
| M02_ed | · | 5/5 1.7e-04 (4.6e-04)<br>cert 73/140/143 | 3/3 3.6e-03 (8.3e-03)<br>cert 36/66/66 | 4/6 4.4e-03 (0.025)<br>cert 76/142/150 | · |
| M03_propagators_spectral | · | · | · | · | · |
| M04_time_series | · | 5/5 1.5e-05 (1.3e-04)<br>cert 283/338/354 | 3/3 1.5e-04 (4.4e-04)<br>cert 140/169/177 | 5/6 2.4e-04 (0.180)<br>cert 260/324/354 | · |
| M05_disorder_pt | · | 5/5 2.1e-05 (7.6e-04)<br>cert 24/36/36 | 2/3 1.5e-03 (0.012)<br>cert 3/12/18 | 2/6 0.073 (0.787)<br>cert 0/6/36 | · |
| M06_cpa_ladder | · | 5/5 1.4e-05 (1.9e-04) | 3/3 1.6e-04 (1.4e-03) | 4/6 4.8e-04 (0.043) | · |
| M07_kinetic | · | 0/5 0.224 (0.228) | 0/3 0.174 (0.221) | 0/6 0.181 (0.213) | · |
| M08_tcl_master | · | 5/5 2.6e-05 (6.3e-04)<br>cert 12/18/18 | 3/3 9.6e-04 (9.7e-03)<br>cert 2/6/6 | 2/6 0.051 (0.321)<br>cert 0/3/3 | · |
| M09_augmented_pc | · | 5/5 1.5e-05 (1.3e-04)<br>cert 36/36/36 | 3/3 1.5e-04 (4.4e-04)<br>cert 57/72/72 | cert 22/27/27 | · |
| M10_uq_sampling | · | · | 3/3 9.7e-05 (3.1e-04)<br>cert 2/3/3 | 3/3 5.8e-04 (1.4e-03)<br>cert 1/3/3 | · |
| M11_rigorous_bounds | · | cert 14/18/18 | cert 6/8/9 | cert 12/16/18 | · |
| M12_sct_scaling | · | 1/5 0.337 (0.760) | 0/3 0.275 (0.575) | 0/6 0.099 (0.286) | · |
| M13_susy | · | 1/5 0.337 (0.761) | 0/3 0.295 (0.636) | 1/6 0.215 (0.447) | · |
| M14_strong_disorder | · | · | · | 6/6 8.6e-04 (1.7e-03)<br>cert 4/8/8 | · |
| M15_path_mc | · | 4/5 2.2e-04 (0.071)<br>cert 31/42/43 | 2/3 9.3e-04 (0.032)<br>cert 14/19/19 | 6/6 6.7e-04 (8.8e-03)<br>cert 32/48/50 | · |
| M16_cavity_tmt | · | 5/5 1.0e-03 (9.8e-03) | 3/3 1.9e-03 (8.8e-03) | 6/6 2.9e-03 (5.9e-03) | · |
| M17_moment_bounds | · | cert 24/24/24 | cert 12/12/12 | cert 24/24/24 | · |
| M18_sdp_bootstrap | · | cert 118/160/160 | cert 50/73/74 | cert 68/134/148 | · |
| M19_extrapolation | · | 5/5 1.7e-05 (1.1e-04)<br>cert 18/18/18 | 3/3 3.7e-05 (3.8e-04)<br>cert 8/9/9 | 6/6 3.4e-04 (9.4e-04)<br>cert 12/14/14 | · |
| M20_tensor_lowrank | · | 5/5 1.5e-05 (1.3e-04)<br>cert 30/30/30 | 3/3 1.5e-04 (4.4e-04)<br>cert 22/24/24 | 6/6 1.8e-04 (1.0e-03)<br>cert 19/24/24 | · |
| M21_cluster_medium | · | 5/5 9.0e-06 (6.1e-04) | 3/3 2.4e-04 (1.9e-03) | 6/6 1.8e-03 (6.6e-03) | · |
| M22_infinite_time | · | · | · | · | · |
| M24_stationary_bounds | · | · | · | · | · |
| M25_strong_disorder_rg | · | · | 3/3 2.9e-03 (7.5e-03)<br>cert 72/105/138 | 3/6 6.1e-03 (0.024)<br>cert 141/233/276 | · |
| M26_sampling2 | · | · | · | cert 6/6/6 | · |
| M27_influence_tn | · | 5/5 1.5e-05 (2.5e-04)<br>cert 44/54/54 | 2/2 7.0e-04 (1.4e-03)<br>cert 31/59/60 | 1/2 0.026 (0.050)<br>cert 37/91/132 | · |
| M28_series_variants | · | 5/5 1.4e-05 (2.1e-04)<br>cert 72/108/108 | 3/3 2.2e-04 (1.5e-03)<br>cert 8/35/54 | 5/6 1.4e-03 (0.035)<br>cert 0/15/108 | · |
| M29_stochastic_integral | · | 5/5 1.4e-05 (9.0e-04)<br>cert 4/9/12 | 3/3 1.3e-04 (7.7e-03)<br>cert 1/3/6 | 4/6 3.6e-03 (0.146)<br>cert 0/4/8 | · |

## time: mid

| method | W->0 | weak | mid | strong | W->inf |
|---|---|---|---|---|---|
| M02_ed | · | 13/14 2.4e-03 (0.011)<br>cert 12/119/176 | 8/10 7.2e-03 (0.013)<br>cert 6/60/88 | 4/16 0.020 (0.091)<br>cert 12/122/176 | · |
| M03_propagators_spectral | · | 1/1 2.3e-03 (2.3e-03)<br>cert 0/1/1 | 0/1 0.011 (0.011)<br>cert 0/1/1 | 2/2 5.6e-03 (9.7e-03)<br>cert 0/2/2 | · |
| M04_time_series | · | 2/2 2.6e-04 (4.7e-04)<br>cert 44/45/472 | 1/4 0.017 (0.021)<br>cert 22/22/236 | 0/8 0.213 (0.336)<br>cert 44/44/472 | · |
| M05_disorder_pt | · | 8/14 7.2e-03 (0.132)<br>cert 0/6/12 | 4/10 0.085 (1.144)<br>cert 0/0/6 | 1/16 0.398 (6.569)<br>cert 0/0/12 | · |
| M06_cpa_ladder | · | 12/14 1.1e-03 (0.016) | 2/10 0.013 (0.065) | 1/16 0.145 (0.443) | · |
| M07_kinetic | · | 5/14 0.012 (0.158) | 5/10 0.012 (0.055) | 2/16 0.055 (0.263) | · |
| M08_tcl_master | · | 9/10 4.0e-04 (0.012) | 4/7 9.4e-03 (0.037) | 1/7 0.044 (0.222) | · |
| M09_augmented_pc | · | 5/5 6.7e-05 (8.2e-04)<br>cert 9/18/24 | 3/4 2.1e-03 (0.012)<br>cert 2/21/45 | cert 0/3/3 | · |
| M10_uq_sampling | · | cert 2/6/6 | 1/1 4.6e-05 (4.6e-05)<br>cert 3/7/7 | · | · |
| M11_rigorous_bounds | · | cert 2/6/24 | cert 1/2/12 | cert 2/4/24 | · |
| M12_sct_scaling | · | 2/14 0.035 (0.574) | 3/10 0.015 (0.196) | 4/16 0.044 (0.113) | · |
| M13_susy | · | 2/14 0.035 (0.574) | 3/10 0.016 (0.203) | 0/16 0.095 (1.624) | · |
| M14_strong_disorder | · | · | · | 15/15 8.5e-04 (8.1e-03) | · |
| M15_path_mc | · | 0/6 9.390 (77790170.093)<br>cert 0/0/28 | 0/4 6393022.454 (16971060.418)<br>cert 0/0/12 | 0/7 31363.632 (817079.835)<br>cert 0/3/32 | · |
| M16_cavity_tmt | · | 0/2 0.017 (0.018) | 3/4 8.6e-03 (0.015) | 2/8 0.020 (0.050) | · |
| M17_moment_bounds | · | cert 12/20/46 | cert 5/10/23 | cert 0/9/46 | · |
| M18_sdp_bootstrap | · | cert 7/105/236 | cert 0/33/96 | cert 0/28/192 | · |
| M19_extrapolation | · | 13/14 5.5e-05 (0.010)<br>cert 1/3/3 | 9/10 5.4e-04 (0.033) | 12/16 9.3e-04 (0.081) | · |
| M20_tensor_lowrank | · | 5/5 6.7e-05 (7.4e-05)<br>cert 8/16/16 | 3/4 4.1e-03 (0.081)<br>cert 0/8/16 | 3/5 6.3e-03 (0.032)<br>cert 0/2/14 | · |
| M21_cluster_medium | · | 13/14 8.9e-04 (0.011) | 7/10 8.0e-03 (0.042) | 2/16 0.052 (0.154) | · |
| M22_infinite_time | · | · | 6/6 4.2e-03 (7.9e-03) | · | · |
| M24_stationary_bounds | · | cert 0/5/9 | cert 0/3/9 | cert 0/5/18 | · |
| M25_strong_disorder_rg | · | · | 7/8 3.2e-03 (0.068)<br>cert 1/6/184 | 12/15 4.1e-03 (0.032)<br>cert 0/17/368 | · |
| M26_sampling2 | · | · | · | cert 46/48/48 | · |
| M27_influence_tn | · | 0/2 0.096 (0.171)<br>cert 0/0/18 | 0/2 0.073 (0.126)<br>cert 0/0/6 | 0/1 0.564 (0.564)<br>cert 0/0/24 | · |
| M28_series_variants | · | 10/10 6.2e-04 (8.7e-03)<br>cert 0/0/36 | 1/7 0.012 (0.057)<br>cert 0/0/18 | 1/11 0.089 (0.297)<br>cert 0/0/36 | · |
| M29_stochastic_integral | · | 4/6 2.8e-03 (0.053)<br>cert 0/2/18 | 0/4 0.066 (0.344)<br>cert 0/2/12 | 0/7 0.097 (0.209)<br>cert 0/4/24 | · |

## time: long

| method | W->0 | weak | mid | strong | W->inf |
|---|---|---|---|---|---|
| M02_ed | · | 2/6 0.072 (0.158)<br>cert 0/0/88 | 2/6 0.015 (0.037)<br>cert 0/0/66 | 7/14 0.011 (0.069)<br>cert 0/0/132 | · |
| M03_propagators_spectral | · | · | · | 1/2 0.017 (0.033)<br>cert 0/2/2 | · |
| M04_time_series | · | cert 0/0/236 | cert 0/0/177 | 0/6 0.305 (0.323)<br>cert 0/0/354 | · |
| M05_disorder_pt | · | 1/6 0.015 (0.102) | 1/6 0.117 (0.595) | 0/14 0.291 (3.448) | · |
| M06_cpa_ladder | · | 4/6 7.7e-03 (0.021) | 0/4 0.082 (0.123) | 0/12 0.323 (0.806) | · |
| M07_kinetic | · | 6/6 2.2e-03 (4.7e-03) | 0/6 0.029 (0.061) | 0/14 0.262 (0.713) | · |
| M08_tcl_master | · | · | · | · | · |
| M09_augmented_pc | · | · | · | · | · |
| M10_uq_sampling | · | · | · | cert 0/17/21 | · |
| M11_rigorous_bounds | · | cert 0/0/12 | cert 0/0/9 | cert 0/0/18 | · |
| M12_sct_scaling | · | 4/6 6.3e-03 (0.015) | 5/6 8.9e-03 (0.011) | 2/14 0.084 (0.139) | · |
| M13_susy | · | 4/6 5.9e-03 (0.015) | 3/6 0.011 (0.016) | 0/14 0.204 (1.550) | · |
| M14_strong_disorder | · | · | · | 6/8 5.6e-03 (0.013) | · |
| M15_path_mc | · | · | · | · | · |
| M16_cavity_tmt | · | · | · | 0/6 0.072 (0.144) | · |
| M17_moment_bounds | · | cert 0/0/16 | cert 0/0/12 | cert 0/0/24 | · |
| M18_sdp_bootstrap | · | cert 0/0/72 | cert 0/0/36 | cert 0/0/72 | · |
| M19_extrapolation | · | 1/6 0.021 (0.031) | 0/4 0.049 (0.091) | 0/10 0.157 (0.265) | · |
| M20_tensor_lowrank | · | · | · | · | · |
| M21_cluster_medium | · | 4/6 6.2e-03 (0.015) | 0/4 0.057 (0.090) | 0/14 0.208 (0.402) | · |
| M22_infinite_time | · | · | 6/6 3.5e-03 (4.8e-03) | · | · |
| M24_stationary_bounds | · | · | · | · | · |
| M25_strong_disorder_rg | · | · | 0/2 0.133 (0.155)<br>cert 0/0/92 | 4/8 0.011 (0.053)<br>cert 0/0/184 | · |
| M26_sampling2 | · | 1/1 1.7e-13 (1.7e-13)<br>cert 1/6/6 | 2/2 2.7e-13 (3.5e-13)<br>cert 0/13/13 | 3/3 2.1e-13 (2.4e-13)<br>cert 0/39/39 | · |
| M27_influence_tn | · | · | · | · | · |
| M28_series_variants | · | · | · | · | · |
| M29_stochastic_integral | · | 0/3 0.398 (0.866)<br>cert 0/0/12 | 0/2 0.653 (0.655)<br>cert 0/3/12 | 0/5 0.133 (0.584)<br>cert 0/6/24 | · |
