# Data dictionary

## `raw/wine_recognition.csv`: 178 rows, 14 columns
Each row is one wine from a single region of Italy, analysed chemically. No missing values and no duplicate rows.

| Column | Meaning |
|---|---|
| `class` | **Label.** `class_0`, `class_1`, `class_2` = cultivar 1, 2, 3 (59, 71 and 48 wines) |
| `alcohol`, `malic_acid`, `ash`, `alcalinity_of_ash`, `magnesium` | Basic composition |
| `total_phenols`, `flavanoids`, `nonflavanoid_phenols`, `proanthocyanins` | Phenolic compounds |
| `color_intensity`, `hue` | Colour properties |
| `od280/od315_of_diluted_wines` | Optical-density ratio of diluted wine (renamed `od280_od315` in the notebook) |
| `proline` | An amino acid |

The original documentation does not state measurement units, so values are compared only relative to each other.

## Source and credits
Original owners: M. Forina et al., Institute of Pharmaceutical and Food Analysis and Technologies, Genoa, Italy (PARVUS package); S. Aeberhard, D. Coomans and O. de Vel, *Comparison of Classifiers in High Dimensional Settings*, Tech. Rep. 92-02 (1992). Distributed by the UCI Machine Learning Repository (Lichman, M. (2013), University of California, Irvine) and bundled with scikit-learn, from which the CSV copy was exported without changing any value.
