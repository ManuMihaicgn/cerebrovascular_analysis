"""Capture installed versions from the Python interpreter running the notebook.
Does not install packages or modify the environment.
"""
from pathlib import Path
from importlib import metadata
from datetime import datetime, timezone
import json
import platform

PACKAGES = ("numpy", "pandas", "scipy", "scikit-learn", "prince", "pygam",
            "statsmodels", "matplotlib", "plotnine", "joblib", "ipython", "ipykernel",
            "jupyterlab", "nbconvert", "nbformat", "openpyxl")


def capture_environment(label):
    root = Path(__file__).resolve().parent / "environment"
    root.mkdir(exist_ok=True)
    versions, missing = {}, []
    for package in PACKAGES:
        try:
            versions[package] = metadata.version(package)
        except metadata.PackageNotFoundError:
            missing.append(package)
    installed = {}
    for dist in metadata.distributions():
        name = dist.metadata.get("Name")
        if name:
            installed[name] = dist.version
    payload = {"captured_utc": datetime.now(timezone.utc).isoformat(),
               "python": platform.python_version(), "platform": platform.platform(),
               "direct_packages": versions, "missing_direct_packages": missing,
               "installed_distributions": dict(sorted(installed.items(), key=lambda p: p[0].lower()))}
    (root / f"{label}.json").write_text(json.dumps(payload, indent=2) + "\n")
    (root / f"requirements-{label}.txt").write_text(
        "# Direct dependencies captured from the notebook kernel; Python "
        + platform.python_version() + "\n"
        + "".join(f"{p}=={v}\n" for p, v in sorted(versions.items())))
    print(f"Environment recorded in environment/{label}.json")
    if missing:
        print("Not installed in this interpreter: " + ", ".join(missing))
    return payload


if __name__ == "__main__":
    capture_environment("local")
