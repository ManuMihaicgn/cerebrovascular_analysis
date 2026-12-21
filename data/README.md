# Input data

The study data are not part of this repository. For access contact mihai.manu@uni-wh.de; access is
subject to the applicable institutional approvals.

## How to use

1. Place two CSV files in this folder: `davf_data.csv` and `avm_data_mm.csv`.
2. Give them the columns and labels listed below, one row per lesion, no missing values.
3. Run the notebooks `01` → `02` → `03` → `04` from the project folder, each in a fresh kernel.

Use a distinct, nonmissing key for each lesion. Keep identifiers consistent across reads;
CSV type inference may remove leading zeros. Check labels and missing values before running.
The analyses and consistency checks were designed for the study cohorts.

## `davf_data.csv`

| Column | Values | Use |
|---|---|---|
| `ptid` | unique identifier per lesion | key, not a predictor |
| `Bleeding` | `yes`, `no` | outcome |
| `Cognard` | `I`, `IIa`, `IIb`, `III`, `IV`, `V` | grade comparisons in 01 and 04 |
| `DVCC` | `yes`, `no` | binary feature |
| `PialFeeders` | `yes`, `no` | binary feature |
| `SOO` | `yes`, `no` | binary feature |
| `CorticalVenousDrainage` | `yes`, `no` | binary feature |
| `FlowAneurysm` | `yes`, `no` | binary feature |
| `VenousEctasia` | `yes`, `no` | binary feature |
| `Location` | one label per venous structure receiving the shunt | categorical feature |
| `FeederPattern` | single feeder, multiple focal, multiple diffuse | categorical feature |

Every column other than `ptid`, `Bleeding` and `Cognard` enters the analysis as an angiographic
feature. Do not add other columns, such as a spreadsheet index, age or date: they would become
features. `Location` and `FeederPattern` are free-text categories; each distinct spelling is one
level, so spell each level the same way throughout. Case and surrounding spaces of `yes`/`no` are
ignored.

## `avm_data_mm.csv`

| Column | Values | Use |
|---|---|---|
| `ptid` | unique identifier per lesion | key, not a predictor |
| `Bleeding` | `yes`, `no` | outcome |
| `SpetzlerMartin` | `1` to `5` | supplementary tables only |
| `NidusSize` | `small`, `medium`, `large` | feature; binary as small against medium or large |
| `Feeder` | `Singlefeeder`, `Multifeeder` | binary feature |
| `VenousDrainage` | `superficial`, `deep`, `combined` | feature; binary as exclusively deep against the rest |
| `Ectasia` | `yes`, `no` | binary feature |
| `DVCC` | `yes`, `no` | binary feature |
| `FlowAneurysm` | `yes`, `no` | binary feature |
| `Location` | `lobar`, `cerebellum`, `brainstem`, `basal ganglia`, `thalamus`, `insula`, `corpus callosum`, `intraventricular` | categorical feature |

Labels in this file are matched exactly as written above, apart from surrounding spaces; `Location`, `Bleeding` and `VenousDrainage` ignore case. A location outside the list stops `03_bavm`; add it to
`LOCATION_MAP` in that notebook if your cohort needs it.

## Definitions

The clinical definitions of the features are given in the Methods of the paper. This file describes
the coding the notebooks expect, not the definitions.
