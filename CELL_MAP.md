# Notebook cell index

Numbers count all cells from 1, including Markdown. They refer to position in the file, not execution history.

## 01_davf_empirical.ipynb

| Cell | Type | First line |
|---:|---|---|
| 1 | markdown | 01_davf_empirical: publication notebook |
| 2 | code | from publication_paths import DATA_DIR, RESULTS_DIR, figure_dir, require_files |
| 3 | code | Reduced-basis convention for this notebook: |
| 4 | code | import numpy as np |
| 5 | code | import numpy as np |
| 6 | code | bundle = build_bundle(df, angio_cols=ANGIO_COLS, ptid_col="ptid", target_col="Bleeding") |
| 7 | code | A-priori description size: largest k with N / 2^k >= 5 expected lesions per configuration (Cochran). |
| 8 | code | Outcome-blind triplet scan over the 8-state binary space: occupancy, H_S and H_K for every triplet. |
| 9 | code | Selection rule: admissible (every occupied state holds >= MIN_CELL_COUNT lesions), then maximum H_K; |
| 10 | code | import matplotlib.pyplot as plt |
| 11 | code | Bootstrap stability of the selection: lesions resampled with replacement, the rule re-applied through rule_… |
| 12 | code | Leave-one-character-out: the scan and the rule re-run on each five-character pool, with a bootstrap inside … |
| 13 | code | The same selection rule at every description size k = 1..6, each against a matched permutation null |
| 14 | code | MC1 composition: share of the leading axis's inertia contributed by each |
| 15 | code | import prince, numpy as np |
| 16 | code | Monotone association between MC1 and hemorrhage: Kendall tau with a label-permutation null. |
| 17 | code | Maximum-likelihood two-rate change point along MC1, with a scan-corrected permutation p. |
| 18 | code | import numpy as np |
| 19 | code | Change-point scan along MC1 under three criteria, same splits and same permutations. |
| 20 | code | import numpy as np |
| 21 | code | from statsmodels.stats.proportion import proportion_confint |
| 22 | code | Out-of-fold random-forest probability of hemorrhage from the eight angiographic variables. |
| 23 | code | Logit-GAM of the OOF probability on MC1: the denoised risk coordinate eta_gam. |
| 24 | code | Panel a: OOF probability against MC1 with the GAM curve, in the fixed model-panel geometry. |
| 25 | code | A = bundle["A"] |
| 26 | code | Canonical fragility-gain gauge: eta0 = (eta_5 + eta_95)/2, s = eta_95 - eta_5, a = exp((eta - eta0)/s). |
| 27 | code | Ridge decomposition of eta_gam on D, Pf, S; canonical cell gains and patient-level a on that basis. |
| 28 | code | Patient bootstrap of the ridge coefficients. |
| 29 | code | Selection over cell subsets: every distinct union of configuration cells scored by hypergeometric |
| 30 | code | Additivity on D x Pf x S: between-cell R^2 of the additive (OLS) field for eta_gam, |
| 31 | code | Field-shape tests: basin persistence (Delta-eta, bootstrap), monotone-vs-free spline test on held-out |
| 32 | code | Observed-configuration null: configurations bootstrapped from the cohort's unique configurations, |
| 33 | code | Three characters only: for every admissible triplet the chain (MCA -> MC1, out-of-fold forest, GAM) |
| 34 | code | Configuration matrix: one row per observed six-character configuration, with character and occupancy legends. |
| 35 | code | Figure 1d: configuration hemorrhage counts and the scan-corrected null of the union scan. |
| 36 | code | Export analysis state for the basin-model notebook. |
| 37 | code | Emit davf_v17.json: the values the AVM notebook reads. |
| 38 | code | from capture_environment import capture_environment |

## 02_davf_model.ipynb

| Cell | Type | First line |
|---:|---|---|
| 1 | markdown | 02_davf_model: publication notebook |
| 2 | code | from publication_paths import RESULTS_DIR, figure_dir, require_files |
| 3 | markdown | dAVF basin model on the reduced basis DVCC, PialFeeders, SOO |
| 4 | code | import json |
| 5 | code | Reduced-basis convention for this notebook: |
| 6 | code | Occupancy and hemorrhage count of the eight D x Pf x S configurations. |
| 7 | code | Hemorrhage rate per occupied configuration with a Wilson 95% interval. |
| 8 | code | Per-character contribution to the gain: b_F = g_F / s is the log gain ratio of switching character F on, |
| 9 | code | Concordance of the empirical MC1 change point t* with the a = 1 boundary of the ridge gain field. |
| 10 | code | Sensitivity of the a = 1 partition to the gauge anchor, conditional on the fitted field and ridge. |
| 11 | code | Model-panel helpers: fixed geometry shared by every panel of the model figure. |
| 12 | code | Panel b: ridge contributions to the GAM log odds. |
| 13 | code | Panel c: configuration gains against the a = 1 boundary. |
| 14 | code | Panel d: perturbation response of the mean-field model  d rho / d tau = (a - 1) rho - a rho^2. |
| 15 | code | Concordance panel: patient MC1 against the gain of the patient's cell, with t* and a = 1. |

## 03_bavm.ipynb

| Cell | Type | First line |
|---:|---|---|
| 1 | markdown | 03_bavm: publication notebook |
| 2 | code | from publication_paths import DATA_DIR, RESULTS_DIR, figure_dir, require_files |
| 3 | markdown | bAVM — the dAVF pipeline applied unchanged |
| 4 | code | Paths, the dAVF rule set (applied unchanged), and the dAVF results read from its exports. |
| 5 | code | Figure style shared with the dAVF notebooks. |
| 6 | code | Declared bAVM inputs, fixed before any model is fitted. |
| 7 | code | Load and normalise the bAVM cohort; build the binary character frame. |
| 8 | code | MCA on the raw categorical frame: the dAVF call, unchanged. Raw, Benzécri and Greenacre inertia shares |
| 9 | code | MC1 composition: share of the leading axis's inertia contributed by each angiographic variable. |
| 10 | code | Description size k (a priori), admissibility, relevance, selection; nesting diagnostic; the same rule at ev… |
| 11 | code | Response branch: out-of-fold forest, GAM on MC1, canonical gauge. |
| 12 | code | Ridge field on the selected characters, the canonical gain, and additivity against the outcome-blind MC1. |
| 13 | code | Enrichment scan over every distinct union of occupied cells, permutation-corrected on the minimum p. |
| 14 | code | Change point along MC1: best two-group split by binomial likelihood, permutation-calibrated. |
| 15 | code | Tercile dip along MC1, no smoother: does the middle third differ from both outer thirds? |
| 16 | code | Sensitivity of the a = 1 partition to the gauge anchor, bAVM, conditional on the fitted field and ridge. |
| 17 | code | Figure 4a: hemorrhagic fraction among lesions below the boundary (a < 1) against the anchor position, |
| 18 | code | Basin persistence of the fitted 1D field: Delta_eta = min(eta_left_edge, eta_right_edge) - eta_min, |
| 19 | code | Matched downsampling: the dAVF event count with every AVM non-event. The whole chain is refitted per |
| 20 | code | Figure: out-of-fold hemorrhage estimates along MC1 with the fitted GAM. |
| 21 | code | Figure: dAVF and bAVM response curves, each on its own MC1 in native MCA orientation, with raw |
| 22 | code | Figure 3c: the selected three-character configurations, their ridge gains, and hemorrhages per lesion. |
| 23 | code | Figure: observed six-character configurations, selected basis first, lesion count per configuration. |
| 24 | code | Figure 3d: hemorrhage rate by within-cohort MC1 tercile, dAVF and bAVM, Wilson intervals. |
| 25 | code | Figure 4: additivity bars, structure (MC1) versus response (eta_gam), dAVF beside bAVM. |
| 26 | code | Three characters only: for every admissible triplet the chain (MCA -> MC1, out-of-fold forest, GAM) is |
| 27 | code | Export for 04_supplement: lesion-level bAVM table and the scalar values. |

## 04_supplement.ipynb

| Cell | Type | First line |
|---:|---|---|
| 1 | markdown | 04_supplement: supplementary analyses |
| 2 | code | Setup: paths, style, inputs. |
| 3 | markdown | 2. dAVF coordinate: bootstrap stability and the no-location coordinate |
| 4 | code | MCA bootstrap stability, Procrustes-aligned. |
| 5 | code | Supplementary Fig. 1a: bootstrap correlations with the stored coordinates. |
| 6 | code | The coordinate without the lesion site: refit, sign-align, correlate with the stored MC1. |
| 7 | code | Supplementary Fig. 1b: MC1 with and without the lesion site, both standardized. |
| 8 | markdown | 3. Kendall tau along MC1 (Supplementary Fig. 1c) |
| 9 | code | Kendall tau between MC1 and hemorrhage, two-sided permutation p. Same seed and count as 01_davf_empirical. |
| 10 | code | Supplementary figure: the Kendall permutation null with the observed tau. |
| 11 | markdown | 4. Change point: lesion bootstrap and leave-one-out (Supplementary Table 1) |
| 12 | code | Change-point scan (as in 01_davf_empirical) and its stability under resampling. |
| 13 | markdown | 5. The field without the forest (Supplementary Fig. 1e) |
| 14 | code | The field without the forest: a logistic GAM fitted directly to the outcomes along MC1, gauged and reconstr… |
| 15 | code | Supplementary Fig. 1e: the paper's field and the logistic GAM fitted directly to the outcomes, along MC1. |
| 16 | markdown | 6. Empirical partition against the clinical grades (Supplementary Table 2) |
| 17 | code | Supplementary Table 2: partition x clinical grade. |
| 18 | markdown | 7. Out-of-fold calibration of the forest (Supplementary Table 3, Supplementary Fig. 1d) |
| 19 | code | Calibration of the exported out-of-fold forest probabilities against a cross-fitted logistic GAM on MC1. |
| 20 | code | Observed hemorrhage rate against the mean out-of-fold probability, by MC1 quartile. |
| 21 | code | Supplementary Fig. 1d: observed hemorrhage rate (circles, Wilson interval) and mean out-of-fold probability |
| 22 | code | Figure 4d: hemorrhage by MC1 third for the admissible triplets and for the full profile, dAVF and bAVM. |
| 23 | markdown | 8. Supplementary source data workbook |
| 24 | code | Write the supplementary numbers to one workbook. |
| 25 | code | from capture_environment import capture_environment |
