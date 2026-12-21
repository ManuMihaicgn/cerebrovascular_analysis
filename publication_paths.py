"""Project paths, resolved relative to this file rather than a personal folder."""
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
DATA_DIR = PROJECT_DIR / "data"
RESULTS_DIR = PROJECT_DIR / "results"
FIGURES_DIR = PROJECT_DIR / "figures"
for directory in (RESULTS_DIR, FIGURES_DIR):
    directory.mkdir(parents=True, exist_ok=True)


def figure_dir(name):
    path = FIGURES_DIR / name
    path.mkdir(parents=True, exist_ok=True)
    return path


def require_files(*paths):
    missing = [str(Path(p).relative_to(PROJECT_DIR)) for p in paths if not Path(p).is_file()]
    if missing:
        raise FileNotFoundError("Missing project files: " + ", ".join(missing)
                                + ". See README.md for input files and execution order.")
