"""Automatic quality checks for this repository.  Run:  python tests/check_repo.py

It verifies that files exist, the data matches its documentation, the notebook was executed without errors,
headline numbers can be re-computed independently from the raw data, and the README quotes exactly those numbers.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.stats_utils import eta_squared  # noqa: E402

problems: list[str] = []
passed = 0


def check(condition: bool, message: str) -> None:
    global passed
    if condition:
        passed += 1
    else:
        problems.append(message)


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


# ---- 1. required files ----------------------------------------------------------------------
REQUIRED = [
    "README.md",
    "LICENSE",
    "requirements.txt",
    ".gitignore",
    "run_all.py",
    "data/DATA_DICTIONARY.md",
    "src/__init__.py",
    "src/config.py",
    "src/plot_utils.py",
    "src/stats_utils.py",
    "tools/execute_notebook.py",
    "outputs/key_results.json",
    "docs/VIDEO_SCRIPT.md",
    "docs/LINKEDIN_POST.md",
    "docs/SUBMISSION_CHECKLIST.md",
    "docs/HOW_TO_PUSH_TO_GITHUB.md",
    "docs/GLOSSARY.md",
    "Task3_Data_Visualization_Wine.ipynb",
    "data/raw/wine_recognition.csv"
]
for rel in REQUIRED:
    check((ROOT / rel).is_file() and (ROOT / rel).stat().st_size > 0, f"missing or empty file: {rel}")

# ---- 2. every python file compiles -----------------------------------------------------------
for py in list(ROOT.glob("*.py")) + list(ROOT.glob("src/*.py")) + list(ROOT.glob("tools/*.py")) + list(ROOT.glob("tests/*.py")):
    try:
        compile(py.read_text(encoding="utf-8"), str(py), "exec")     # syntax check only, writes nothing
        check(True, "")
    except SyntaxError as err:
        check(False, f"syntax error in {py.name}: {err}")

# ---- 3. data matches the documentation --------------------------------------------------------
wine = pd.read_csv(ROOT / "data/raw/wine_recognition.csv")
check(wine.shape == (178, 14), f"wine file has shape {wine.shape}")
check(wine["class"].value_counts().sort_index().to_dict() == {"class_0": 59, "class_1": 71, "class_2": 48}, "unexpected wine class counts")
check(int(wine.isna().sum().sum()) == 0 and int(wine.duplicated().sum()) == 0, "data has missing values or duplicates")

# ---- 4. headline numbers re-computed independently from the raw data ---------------------------
B = load("outputs/key_results.json")
cultivar = wine["class"].map({"class_0": 1, "class_1": 2, "class_2": 3}).to_numpy()
eta = {c: eta_squared(wine[c], cultivar) for c in wine.columns if c != "class"}
ranked = sorted(eta, key=eta.get, reverse=True)
check(B["top_features"][0] == "flavanoids" and ranked[0] == "flavanoids", "top feature is not flavanoids")
check(np.isclose(B["eta_top"][0], eta["flavanoids"]) and np.isclose(B["eta_top"][1], eta["proline"]), "eta squared values do not match the raw data")
check(B["cultivar_counts"] == {"1": 59, "2": 71, "3": 48}, "cultivar counts differ")
check(1 <= B["k_enough"] <= 13 and B["acc_enough"] >= B["acc_all13"] - 0.0151, "accuracy summary inconsistent")
check(B["acc_1"] < B["acc_3"] <= B["acc_enough"] + 1e-9 and B["baseline_accuracy"] < B["acc_1"], "accuracy curve is not increasing as expected")
corr = wine.drop(columns="class").corr().abs().to_numpy()
n_strong = int(((corr >= 0.75) & ~np.eye(13, dtype=bool)).sum() // 2)
check(B["n_pairs_strong"] == n_strong, "number of strongly correlated pairs does not match the raw data")

NOTEBOOK, FIGURES, EXPECTED_FIGURES = "Task3_Data_Visualization_Wine.ipynb", "figures", 9
README_FRAGMENTS = (f"{B['acc_enough']:.1%}", f"{B['acc_all13']:.1%}", f"{B['acc_3']:.1%}", f"{B['acc_1']:.1%}",
                    f"{B['eta_top'][0]:.0%}", str(B["n_wines"]))

# ---- 5. the notebook was executed cleanly and contains every figure -------------------------------
nb = load(NOTEBOOK)
code_cells = [c for c in nb["cells"] if c["cell_type"] == "code"]
check(all(c.get("execution_count") for c in code_cells), "some code cells were never executed")
check(not [o for c in code_cells for o in c["outputs"] if o["output_type"] == "error"], "the notebook contains error outputs")
check(not [o for c in code_cells for o in c["outputs"] if o["output_type"] == "stream" and o["name"] == "stderr"], "the notebook contains warnings on stderr")
images = sum("image/png" in o.get("data", {}) for c in code_cells for o in c["outputs"])
files = sorted((ROOT / FIGURES).glob("*.png"))
check(images == len(files) == EXPECTED_FIGURES, f"{images} embedded charts, {len(files)} PNG files, expected {EXPECTED_FIGURES}")
check(all(f.stat().st_size > 20_000 for f in files), "a figure file looks empty")

# ---- 6. the README quotes the computed numbers --------------------------------------------------
readme = (ROOT / "README.md").read_text(encoding="utf-8")
check(ROOT.name in readme, "README does not mention the repository name")
for fragment in README_FRAGMENTS:
    check(fragment in readme, f"README does not contain the computed value {fragment}")

# ---- 7. documentation hygiene --------------------------------------------------------------------
for path in list(ROOT.rglob("*.md")) + list(ROOT.rglob("*.ipynb")) + list(ROOT.rglob("*.py")):
    if "__pycache__" in path.parts or path.name == "check_repo.py":
        continue
    text = path.read_text(encoding="utf-8")
    for bad in ("/home/claude", "TODO", "FIXME", "lorem ipsum", "DataAnalytics_Internship", "task2_eda", "task3_visualization"):
        check(bad not in text, f"{path.relative_to(ROOT)} contains '{bad}'")

for md_file in ROOT.rglob("*.md"):
    for target in re.findall(r"\]\(([^)]+)\)", md_file.read_text(encoding="utf-8")):
        if target.startswith(("http", "#", "mailto:")):
            continue
        check((md_file.parent / target.split("#")[0]).exists(), f"broken link in {md_file.relative_to(ROOT)}: {target}")

print(f"{passed} checks passed, {len(problems)} problems.")
for message in problems:
    print(" -", message)
sys.exit(1 if problems else 0)
