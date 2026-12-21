# Author environment, 21 December 2026

All five captures report Python 3.14.3 on macOS 27.2.1 (Apple Silicon).
They agree on all 135 installed distributions and 16 tracked packages.
The corresponding requirements files are byte-for-byte identical to the
root `requirements.txt`. These pins cover the tracked packages, not every
transitive dependency. Each JSON includes the full installed inventory.

| Notebook | Capture | UTC |
|---|---|---|
| 01 setup | davf_empirical.json | 07:40:56 |
| 01 end | publication.json | 08:05:45 |
| 02 setup | davf_model.json | 08:05:55 |
| 03 setup | bavm.json | 08:06:47 |
| 04 end | supplement.json | 09:04:48 |

Use the root requirements file to set up a separate environment. Running the
notebooks writes new records in this folder. The last cell of 01 also replaces
the root requirements file with the versions in the active kernel.
