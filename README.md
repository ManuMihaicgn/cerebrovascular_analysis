# Cerebrovascular configuration analysis

Analysis code for **Interrogating stability boundaries in the configuration space of cerebrovascular malformations**.

The four notebooks examine how hemorrhagic presentation varies across angiographic
configurations of dural arteriovenous fistulas (dAVF) and brain arteriovenous
malformations (bAVM). They construct anatomical orderings, estimate the hemorrhage
field and compare the configurations with a model stability boundary.

## Data access

The study data are available upon reasonable request to the corresponding author,
[Mihai Manu](mailto:mihai.manu@uni-wh.de), subject to institutional approval.
The two input CSVs are required for an end-to-end run. This repository contains
code and documentation only. See [input data and coding](data/README.md).

## Set up the environment

The author ran the notebooks with Python 3.14.3 on macOS (Apple Silicon).
From the repository root, create a separate environment:

```bash
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m ipykernel install --sys-prefix --name cerebrovascular-analysis --display-name "Cerebrovascular analysis"
python -m jupyterlab
```

Select the **Cerebrovascular analysis** kernel. Notebook 01 uses a POSIX-specific
subprocess workaround. The documented setup targets macOS. Plots use Arial
when available and otherwise fall back to DejaVu Sans. See the [environment
records](environment/README.md) for the versions captured during the study run.

## Run the analysis

1. Place `davf_data.csv` and `avm_data_mm.csv` in `data/`. Keep the notebooks
   and both Python helpers together in the repository root.
2. Run **01 → 02 → 03 → 04**. Use a fresh kernel for each notebook and run
   all cells from the top. Let exports finish before opening the next notebook.
3. Find intermediate files and the supplementary workbook in `results/` and
   plots in `figures/`. Rerunning can overwrite local files, including the
   environment captures and, at the end of 01, `requirements.txt`.

| Notebook | Reads | Produces |
|---|---|---|
| [01 · dAVF empirical analysis](01_davf_empirical.ipynb) | dAVF CSV | Character selection, MCA, change point, fitted field, reconstruction and dAVF exports |
| [02 · dAVF model](02_davf_model.ipynb) | Exports from 01 | Configuration gains, model responses and dAVF anchor tables |
| [03 · bAVM and comparisons](03_bavm.ipynb) | bAVM CSV, 01 exports and both 02 anchor tables | bAVM analyses, cross-cohort figures and bAVM exports |
| [04 · Supplement](04_supplement.ipynb) | Both CSVs and exports from 01 and 03, including the two thirds files | Supplementary analyses, Figure 4d and source-data workbook |

See the [export map](results/README.md) for exact filenames and the
[cell index](CELL_MAP.md) to locate individual analyses. Resampling and repeated
forest fits can take substantial time.

## Public and local files

Keep study data, generated results and executed notebooks in a separate working
copy. The included `.gitignore` excludes files in the data, results and figures
folders except their README files. It does not remove outputs from notebooks.

[Validation](VALIDATION.md) describes the checks performed on this release.
[Changes](CHANGES.md) lists the packaging changes. To verify the distributed
files on macOS, run `shasum -a 256 -c SHA256SUMS.txt` before executing the notebooks.
