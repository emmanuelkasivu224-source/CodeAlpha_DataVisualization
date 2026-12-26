# CodeAlpha Data Analytics Internship, Task 3: Data Visualization

**Three bottles, three chemical fingerprints: can a handful of lab measurements tell wine cultivars apart?**

A data story told with **Matplotlib and Seaborn**: 8 insight-driven charts and a one-page dashboard, built on the UCI *Wine recognition* dataset (178 wines, 3 cultivars, 13 chemical measurements). The notebook is saved *with its outputs*, so GitHub shows every chart without running anything.

**Author:** Emmanuel Kasivu · [Portfolio](https://portfolio-kasivu.vercel.app)

**Notebook:** [`Task3_Data_Visualization_Wine.ipynb`](Task3_Data_Visualization_Wine.ipynb)

![Dashboard](figures/00_dashboard.png)

## The data story
* **Context:** a winery checks which of three cultivars a wine belongs to with a 13-measurement lab panel (178 reference wines). Each extra test costs time and money.
* **Insight:** **6 measurements identify the cultivar 97.5% of the time**, against 98.5% for all 13; three measurements already give 92.8% and one gives 77.4% (guessing: 40%). All figures are cross-validated, i.e. measured on wines the model never saw.
* **Evidence:** the cultivars have distinct fingerprints (Cultivar 1: high proline; Cultivar 2: low alcohol; Cultivar 3: low OD280/OD315 ratio). The best single identifiers are flavanoids, proline and OD280/OD315 ratio (eta squared 73%, 70%, 68%).
* **Recommendation:** pilot a reduced panel (Flavanoids, Proline, OD280/OD315 ratio, Alcohol, Colour intensity, Hue) for routine checks, keep the full panel for audits, and validate on new batches.
* **Limitations:** 178 wines from one region; a simple model on a small dataset; the dataset does not document units.

## What the CodeAlpha brief asks for, and where it is done
| Requirement | Where |
|---|---|
| Transform raw data into charts, graphs and dashboards | Sections 3 and 4 of the notebook |
| Use Matplotlib / Seaborn | whole notebook |
| Design visuals that enhance understanding and reveal insights clearly | Section 3: 8 charts whose titles state the finding |
| Craft compelling data stories that support decision-making | Sections 4 and 5 (dashboard and data story) |
| Build a strong portfolio with well-designed visualizations | `figures/` (PNG exports at 200 dpi) |

## Why each chart was chosen
| # | File in `figures/` | Chart type | Question it answers |
|---|---|---|---|
| 1 | `01_fingerprint_heatmap.png` | Heatmap of z-scores | What makes each cultivar different? |
| 2 | `02_separation_ranking.png` | Sorted bar chart | Which measurement identifies the cultivar best? |
| 3 | `03_ridgeline_top_measurements.png` | Ridgeline (stacked densities) | How much do the cultivars overlap on one measurement? |
| 4 | `04_scatter_two_best_measurements.png` | Scatter with 95% ellipses | Does combining two measurements separate them? |
| 5 | `05_radar_cultivar_profiles.png` | Radar chart (6 axes, rescaled) | What is each cultivar's overall profile? |
| 6 | `06_accuracy_vs_number_of_measurements.png` | Line chart with uncertainty band | How many measurements do we really need? |
| 7 | `07_correlation_heatmap.png` | Lower-triangle heatmap | Do any measurements repeat each other? |
| 8 | `08_pca_map.png` | PCA map with loadings | Is the whole dataset organised into three groups? |
| 0 | `00_dashboard.png` | One-page dashboard | The story in under a minute |

**Design rules:** one message per chart (the title states the finding) · one fixed colour per cultivar in every chart (blue, green, orange-red) · honest axes · no 3-D or decoration · direct value labels · a diverging colour scale only where values can be above or below average.

## Repository structure
```
CodeAlpha_DataVisualization_Wine/
├── README.md                              <- you are here
├── Task3_Data_Visualization_Wine.ipynb    <- the full notebook (32 cells, saved with outputs)
├── LICENSE
├── requirements.txt                       <- Python libraries needed
├── run_all.py                             <- re-runs the notebook and the checks with one command
├── data/
│   ├── DATA_DICTIONARY.md                 <- every column explained, source and credits
│   └── raw/                               <- original data (never edited)
├── figures/                               <- the 8 charts + dashboard (PNG, 200 dpi)
├── outputs/                               <- result tables (CSV) and key_results.json
├── src/                                   <- small reusable helpers (paths, plot style, statistics)
├── tools/execute_notebook.py              <- runs the notebook without Jupyter and saves its outputs
├── tests/check_repo.py                    <- automatic quality checks
└── docs/                                  <- video script, LinkedIn post, submission checklist, glossary, git guide
```
`outputs/` holds `feature_separation_eta_squared.csv`, `cultivar_profile_means.csv`, `accuracy_vs_number_of_measurements.csv` and `key_results.json` (every headline number, machine-readable).

## How to run it

**Option A: just read it.** Open the notebook above on GitHub. All outputs are already there.

**Option B: run locally** (Python 3.10 or newer recommended)
```bash
git clone https://github.com/<your-username>/CodeAlpha_DataVisualization_Wine.git
cd CodeAlpha_DataVisualization_Wine
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook                   # open Task3_Data_Visualization_Wine.ipynb
```

**Option C: regenerate everything with one command** (no Jupyter needed)
```bash
python run_all.py
```
This executes the notebook, rewrites every figure and table, and runs the repository checks. Results are identical on every run because the random seed is fixed.

**Option D: Google Colab.** Open the notebook from GitHub in Colab (File > Open notebook > GitHub tab), then run this in the first cell and continue with the rest:
```python
!git clone https://github.com/<your-username>/CodeAlpha_DataVisualization_Wine.git
%cd CodeAlpha_DataVisualization_Wine
!pip install -q -r requirements.txt
```

Developed and tested with Python 3.12, pandas 3.0, NumPy 2.5, Matplotlib 3.11, Seaborn 0.13, SciPy 1.18 and scikit-learn 1.9. `requirements.txt` lists minimum versions.

## Data and credits
**Wine recognition:** chemical analysis of wines grown in one region of Italy from three cultivars. Original owners: M. Forina et al., Institute of Pharmaceutical and Food Analysis and Technologies, Genoa (PARVUS package); documented by S. Aeberhard, D. Coomans and O. de Vel (1992). Available from the UCI Machine Learning Repository (Lichman, M. (2013), University of California, Irvine); the copy in `data/raw/` was exported unchanged from the version bundled with scikit-learn. See [`data/DATA_DICTIONARY.md`](data/DATA_DICTIONARY.md).

## Limitations
One small, clean research dataset from a single source: the findings illustrate the *method* and the storytelling, not a proven result about the real world. The accuracy figures come from a simple model on a small sample.

## Licence
Code and documentation: MIT (see [`LICENSE`](LICENSE)). The dataset keeps its original creators' terms.
