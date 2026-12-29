# Video script: Task 3 (Data Visualization), about 4 minutes

*Tip: open `figures/00_dashboard.png` first, then walk through the notebook. Speak in your own words.*

## 0:00 - 0:25 · The story
**Show:** the dashboard image, then the title cell.
**Say:** "Hi, I'm Emmanuel. This is my Task 3 for CodeAlpha: data visualization. I turned a wine chemistry dataset into a data story. A winery identifies which of three cultivars a wine belongs to with a 13-measurement lab panel, and every extra test costs time and money. My question: how few measurements do we really need?"

## 0:25 - 0:50 · Design rules
**Show:** the list of five design rules.
**Say:** "I followed five rules: one message per chart, so every title states the finding; the right chart for each question; one fixed colour per cultivar in every chart; no clutter; and honest scales."

## 0:50 - 1:30 · Fingerprint and ranking (Charts 1-2)
**Show:** the heatmap and the ranking bars.
**Say:** "The heatmap shows each cultivar's chemical fingerprint in standard deviations from the overall average: Cultivar 1 stands out for high proline, Cultivar 2 for low alcohol, and Cultivar 3 for low OD280/OD315 ratio. To rank the measurements I used eta squared, the share of variation explained by the cultivar. Flavanoids, proline and OD280/OD315 ratio come out on top with about 70%, while magnesium and ash explain only about 12 to 13%."

## 1:30 - 2:20 · Overlap and combinations (Charts 3-5)
**Show:** the ridgeline, the scatter plot, the radar chart.
**Say:** "A ridgeline plot shows that no single measurement separates all three cultivars; each leaves some overlap. Combining flavanoids and proline isolates Cultivar 1, but Cultivars 2 and 3 still overlap, so two measurements are good but not perfect. The radar chart summarises each cultivar's profile on the six best measurements, and each cultivar gets a clearly different shape."

## 2:20 - 3:10 · The decision chart (Charts 6-8)
**Show:** the accuracy curve, the correlation heatmap, the PCA map.
**Say:** "Now the chart that answers the business question. I added measurements one at a time and measured accuracy on wines the model had never seen, using cross-validation, with feature selection done inside each fold to avoid leakage. Accuracy climbs fast and levels off: three measurements give 92.8%, and 6 give 97.5%, almost the same as all 13 (98.5%). The correlation heatmap shows the tests are mostly not duplicates, except the phenol family, and the PCA map, which never sees the labels, finds three groups from two axes holding 55% of the variation."

## 3:10 - 4:00 · Dashboard, recommendation, close
**Show:** the dashboard and the data-story cell.
**Say:** "Putting it together in one dashboard: three cultivars have three fingerprints, not all tests are equal, and a short panel is enough. My recommendation: pilot a reduced panel of the 6 best measurements for routine checks, keep the full panel for audits, and validate on new batches. The limits: only 178 wines from one region and a simple model, so this shows what is possible, not a guarantee. The code and all figures are on my GitHub. Thank you!"

---
## Questions you might be asked (and short answers)
* **Why a ridgeline instead of overlapping histograms?** Overlaid curves hide each other; stacking one per cultivar keeps all of them readable on a shared axis.
* **Why is the radar chart acceptable here?** Only six axes, each rescaled to 0-1, and the lines are group averages, so shapes can be compared fairly.
* **What is eta squared?** The share of a measurement's variation explained by the group (the cultivar). 0% = no difference, 100% = fully determined.
* **What is data leakage and how did you avoid it?** Choosing the best measurements using all the data would leak information from the test wines into the model. I choose them inside each training fold only.
* **What is PCA?** A way to compress many correlated measurements into two summary axes that keep as much variation as possible.
