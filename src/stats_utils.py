"""Small statistics helper used by the notebook."""
from __future__ import annotations

import numpy as np


def eta_squared(values, groups) -> float:
    """Share of the variance of `values` explained by the grouping (one-way ANOVA eta squared)."""
    values = np.asarray(values, dtype=float)
    groups = np.asarray(groups)
    grand = values.mean()
    ss_total = ((values - grand) ** 2).sum()
    ss_between = 0.0
    for g in np.unique(groups):
        sub = values[groups == g]
        ss_between += len(sub) * (sub.mean() - grand) ** 2
    return float(ss_between / ss_total) if ss_total > 0 else float("nan")
