# Plain-English glossary

| Term | Meaning |
|---|---|
| **Data story** | A short argument built from charts: context, insight, evidence, recommendation, limitations. |
| **Dashboard** | Several charts on one page so a decision-maker can take in the story quickly. |
| **Heatmap** | A table whose cells are coloured by value. |
| **z-score** | A value expressed in standard deviations from the average. Red/blue heatmap cells here are z-scores of each cultivar's average. |
| **Eta squared** | The share of a measurement's variation that is explained by the group (here, the cultivar). 0% = no difference between groups, 100% = the group fully determines the value. |
| **Median** | The middle value; the black ticks on the ridgeline chart. |
| **Ridgeline plot** | Stacked density curves (smoothed histograms), one per group, sharing the same x-axis. |
| **Confidence ellipse** | The shaded oval that holds about 95% of a group's points in a scatter plot. |
| **Radar chart** | Several measurements on spokes around a circle; each group becomes a polygon. Used here with 6 rescaled axes and group averages so shapes compare fairly. |
| **Correlation (r)** | How closely two numbers move together, from -1 to +1. Correlation is not causation. |
| **PCA** | Principal Component Analysis: compresses many correlated measurements into a few summary axes that keep as much variation as possible. The labels are not used to build it. |
| **Cross-validation** | Repeatedly training on part of the data and testing on the unseen rest, to estimate performance honestly. |
| **Data leakage** | Letting information from the test data influence training (for example choosing features using all the data), which makes results look better than they are. Avoided here by choosing the best measurements inside each training fold. |
| **Accuracy** | The share of wines whose cultivar is predicted correctly. |
