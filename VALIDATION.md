# Release checks · 21 December 2026

The author supplied four executed notebooks. All 92 code cells have saved
execution counts and none contains an error output. The counts increase in
file order. Gaps in 03 and 04 mean the saved history cannot establish an
uninterrupted single pass. The public copies have no execution counts or
outputs.

| Notebook | All cells | Code cells | Outputs removed | Gaps in saved counts |
|---|---:|---:|---:|---|
| 01_davf_empirical.ipynb | 38 | 37 | 54 | None |
| 02_davf_model.ipynb | 15 | 13 | 15 | None |
| 03_bavm.ipynb | 27 | 25 | 31 | 15, 26 |
| 04_supplement.ipynb | 25 | 17 | 19 | 15 |

## Checks on the release

- Validated all four notebooks against the Jupyter v4.5 schema. Verified cell
  IDs, types, sources and order against the original archive. Both Python
  helpers are byte-identical to their source files.
- Compiled every code cell and both helpers. Checked the notebook-level names
  and reviewed the filenames connecting the four notebooks. See
  [the export map](results/README.md).
- Exercised project-relative paths, missing-file reporting and version capture
  in an isolated temporary directory. Only the author's environment records
  are included.
- Confirmed that the five dependency lists match the root requirements and
  checked the ZIP contents and SHA-256 manifest.

These are packaging checks. The study inputs were not supplied in this release
archive. The analyses were not refitted or independently reproduced here.

## SHA-256 of the original executed notebooks

These hashes identify the source files before clearing outputs. The hashes
for the distributed files are in `SHA256SUMS.txt`.

```text
acbcdbd37584a4e1584e176ba36577c1ff2b97f26ec613949a7c8f7fce1e5197  01_davf_empirical.ipynb
b5d1dfa808f0ba69ed88dfd1c7ccdc778eb07465649e4c36fdaa9014aaf019e5  02_davf_model.ipynb
738788ddbf78dcb9fb1d447de411b025b80c4b38f2018b40c215de5cefa040c5  03_bavm.ipynb
da53bebf9edab5a5120b352434cc70428db438233ffaa17ae6b2f7e5ec70e94a  04_supplement.ipynb
```
