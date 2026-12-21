# Local results

The notebooks create the files below. Run the entire sequence from the same
project directory. Intermediate tables and the workbook may contain lesion-level
records and identifiers. Keep them out of the public repository.

| Written by | Files | Used by |
|---|---|---|
| 01 | `base_A.csv`, `teacher_gam.json` | 02, 03, 04 |
| 01 | `davf_v17.json` | 03 |
| 01 | `davf_thirds.json` | 04, Fig. 4d |
| 01 | `base_A_features.csv`, `base_provenance.txt` | Additional local exports |
| 02 | `davf_anchor_sweep.csv`, `davf_anchor_named.csv` | 03 |
| 03 | `bavm_A.csv`, `bavm_values.json` | 04 |
| 03 | `bavm_thirds.json` | 04, Fig. 4d |
| 03 | `bavm_anchor_sweep.csv` | Additional local export |
| 04 | `SupplementarySourceData.xlsx` | Supplementary tables and figure data (17 sheets) |

The two thirds files come from cell 33 of 01 and cell 26 of 03, counting
Markdown cells. Both are read in cell 22 of 04, after its initial input check.
