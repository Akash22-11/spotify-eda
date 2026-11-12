"""
Statistical utilities for hypothesis testing and effect sizes.
"""
from typing import Any

import numpy as np
import pandas as pd
from scipy import stats


def spearman_correlation(x: pd.Series, y: pd.Series) -> tuple[float, float, int]:
    """Compute Spearman correlation with n."""
    mask = x.notna() & y.notna()
    n = mask.sum()
    if n < 3:
        return np.nan, np.nan, int(n)
    rho, p = stats.spearmanr(x[mask], y[mask])
    return float(rho), float(p), int(n)


def pearson_correlation(x: pd.Series, y: pd.Series) -> tuple[float, float, int]:
    """Compute Pearson correlation with n."""
    mask = x.notna() & y.notna()
    n = mask.sum()
    if n < 3:
        return np.nan, np.nan, int(n)
    r, p = stats.pearsonr(x[mask], y[mask])
    return float(r), float(p), int(n)


def kruskal_wallis_test(groups: dict[str, pd.Series]) -> dict[str, Any]:
    """Kruskal-Wallis test for multiple groups."""
    valid_groups = [g.dropna().values for g in groups.values() if len(g.dropna()) >= 5]
    if len(valid_groups) < 2:
        return {"statistic": np.nan, "p_value": np.nan, "n_groups": len(valid_groups)}
    stat, p = stats.kruskal(*valid_groups)
    return {"statistic": float(stat), "p_value": float(p), "n_groups": len(valid_groups)}


def mann_whitney_test(x: pd.Series, y: pd.Series) -> dict[str, Any]:
    """Mann-Whitney U test with effect size (rank-biserial correlation)."""
    x_clean = x.dropna()
    y_clean = y.dropna()
    if len(x_clean) < 5 or len(y_clean) < 5:
        return {"statistic": np.nan, "p_value": np.nan, "effect_size": np.nan}

    stat, p = stats.mannwhitneyu(x_clean, y_clean, alternative="two-sided")
    # Rank-biserial correlation as effect size
    n1, n2 = len(x_clean), len(y_clean)
    effect = 1 - (2 * stat) / (n1 * n2)
    return {"statistic": float(stat), "p_value": float(p), "effect_size": float(effect)}


def linear_trend_test(x: pd.Series, y: pd.Series) -> dict[str, Any]:
    """Test for linear trend (Spearman by year)."""
    mask = x.notna() & y.notna()
    n = mask.sum()
    if n < 10:
        return {"rho": np.nan, "p_value": np.nan, "n": int(n)}
    rho, p = stats.spearmanr(x[mask], y[mask])
    return {"rho": float(rho), "p_value": float(p), "n": int(n)}


def correlation_matrix(df: pd.DataFrame, method: str = "pearson") -> pd.DataFrame:
    """Compute correlation matrix."""
    if method == "pearson":
        return df.corr(method="pearson")
    elif method == "spearman":
        return df.corr(method="spearman")
    else:
        raise ValueError("method must be 'pearson' or 'spearman'")


def descriptive_stats(df: pd.DataFrame, columns: list) -> pd.DataFrame:
    """Compute descriptive statistics for specified columns."""
    stats_dict = {}
    for col in columns:
        if col in df.columns:
            s = df[col].dropna()
            stats_dict[col] = {
                "count": int(s.count()),
                "mean": float(s.mean()),
                "median": float(s.median()),
                "std": float(s.std()),
                "var": float(s.var()),
                "min": float(s.min()),
                "max": float(s.max()),
                "skew": float(s.skew()),
                "kurtosis": float(s.kurtosis()),
                "iqr": float(s.quantile(0.75) - s.quantile(0.25)),
                "pct_zero": float((s == 0).mean() * 100) if s.dtype in ["int64", "float64"] else 0.0,
            }
    return pd.DataFrame(stats_dict).T


def outlier_counts_iqr(df: pd.DataFrame, columns: list) -> pd.DataFrame:
    """Count outliers per column using IQR rule."""
    results = {}
    for col in columns:
        if col in df.columns:
            s = df[col].dropna()
            q1, q3 = s.quantile(0.25), s.quantile(0.75)
            iqr = q3 - q1
            lower = q1 - 1.5 * iqr
            upper = q3 + 1.5 * iqr
            outliers = ((s < lower) | (s > upper)).sum()
            results[col] = {
                "outliers": int(outliers),
                "pct_outliers": float(outliers / len(s) * 100),
                "lower_bound": float(lower),
                "upper_bound": float(upper),
            }
    return pd.DataFrame(results).T


def group_stats(df: pd.DataFrame, group_col: str, value_col: str,
                min_group_size: int = 5) -> pd.DataFrame:
    """Compute stats per group."""
    grouped = df.groupby(group_col)[value_col].agg(["count", "mean", "median", "std"])
    grouped = grouped[grouped["count"] >= min_group_size].copy()
    grouped["sem"] = grouped["std"] / np.sqrt(grouped["count"])
    grouped["ci_lower"] = grouped["mean"] - 1.96 * grouped["sem"]
    grouped["ci_upper"] = grouped["mean"] + 1.96 * grouped["sem"]
    return grouped.reset_index().sort_values("count", ascending=False)


def cohens_d(x: pd.Series, y: pd.Series) -> float:
    """Compute Cohen's d for two groups."""
    x_clean = x.dropna()
    y_clean = y.dropna()
    if len(x_clean) < 2 or len(y_clean) < 2:
        return np.nan
    pooled_std = np.sqrt(((len(x_clean)-1)*x_clean.var() + (len(y_clean)-1)*y_clean.var()) /
                         (len(x_clean) + len(y_clean) - 2))
    if pooled_std == 0:
        return np.nan
    return (x_clean.mean() - y_clean.mean()) / pooled_std