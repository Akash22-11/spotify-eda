"""
Plotting utilities for consistent, reproducible visualizations.
"""
import matplotlib

matplotlib.use('Agg')

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
from scipy import stats
import pandas as pd
import seaborn as sns

from src.config import (
    ACCENT_GREEN,
    ACCENT_RED,
    DPI,
    FIGURE_FACE_COLOR,
    FONT_FAMILY,
    GRID_COLOR,
    HIGHLIGHT_COLOR,
    NEUTRAL_COLOR,
    PRIMARY_COLOR,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    VISUALS_DIR,
)

# Global style setup
plt.rcParams.update({
    'font.family': FONT_FAMILY,
    'font.size': 10,
    'axes.titlesize': 14,
    'axes.labelsize': 11,
    'axes.titleweight': 'bold',
    'axes.labelweight': 'medium',
    'axes.edgecolor': '#898781',
    'axes.linewidth': 1.0,
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.grid': True,
    'grid.color': GRID_COLOR,
    'grid.linewidth': 0.8,
    'grid.alpha': 0.5,
    'xtick.color': TEXT_PRIMARY,
    'ytick.color': TEXT_PRIMARY,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'legend.fontsize': 9,
    'legend.frameon': True,
    'legend.framealpha': 0.9,
    'legend.edgecolor': GRID_COLOR,
    'figure.facecolor': FIGURE_FACE_COLOR,
    'figure.dpi': 100,
    'savefig.dpi': DPI,
    'savefig.bbox': 'tight',
    'savefig.facecolor': FIGURE_FACE_COLOR,
})

sns.set_theme(style="whitegrid", rc={
    'axes.edgecolor': '#898781',
    'axes.linewidth': 1.0,
    'grid.color': GRID_COLOR,
    'grid.linewidth': 0.8,
})


def format_thousands(x, pos):
    """Format axis ticks with K/M suffix."""
    if x >= 1e6:
        return f'{x/1e6:.1f}M'
    elif x >= 1e3:
        return f'{x/1e3:.0f}K'
    return f'{x:.0f}'


def save_figure(fig: plt.Figure, filename: str, dpi: int = DPI) -> None:
    """Save figure to visuals directory."""
    VISUALS_DIR.mkdir(parents=True, exist_ok=True)
    path = VISUALS_DIR / filename
    fig.savefig(path, dpi=dpi, bbox_inches='tight', facecolor=FIGURE_FACE_COLOR)
    plt.close(fig)
    print(f"Saved: visuals/{filename}")


def add_annotation(ax, text, xy=(0.98, 0.95), fontsize=9, color=TEXT_PRIMARY,
                   ha='right', va='top', **kwargs):
    """Add a text annotation to an axis."""
    ax.annotate(text, xy=xy, xycoords='axes fraction', fontsize=fontsize,
                color=color, ha=ha, va=va,
                bbox={"boxstyle": "round,pad=0.3", "facecolor": FIGURE_FACE_COLOR,
                      "edgecolor": GRID_COLOR, "alpha": 0.9},
                **kwargs)


def plot_histogram_kde(ax, data: pd.Series, bins: int = 30, color: str = PRIMARY_COLOR,
                       title: str = "", xlabel: str = "", ylabel: str = "Count",
                       add_mean_line: bool = True):
    """Plot histogram with KDE overlay."""
    sns.histplot(data, bins=bins, kde=True, ax=ax, color=color, alpha=0.7,
                 edgecolor=FIGURE_FACE_COLOR, linewidth=0.5)
    if add_mean_line:
        mean_val = data.mean()
        ax.axvline(mean_val, color=ACCENT_RED, linestyle='--', linewidth=1.5, alpha=0.8,
                   label=f'Mean: {mean_val:.2f}')
        ax.legend(fontsize=8, loc='upper right')
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(format_thousands))


def plot_boxplot(ax, data: pd.Series, color: str = PRIMARY_COLOR,
                 title: str = "", xlabel: str = "", orient: str = 'h',
                 flier_color: str = ACCENT_RED):
    """Plot boxplot with consistent styling."""
    if orient == 'h':
        sns.boxplot(x=data, ax=ax, color=color, width=0.5,
                    flierprops={'marker': 'o', 'markerfacecolor': flier_color,
                                'markersize': 3, 'alpha': 0.4})
        ax.set_xlabel(xlabel)
    else:
        sns.boxplot(y=data, ax=ax, color=color, width=0.5,
                    flierprops={'marker': 'o', 'markerfacecolor': flier_color,
                                'markersize': 3, 'alpha': 0.4})
        ax.set_ylabel(xlabel)
    ax.set_title(title, fontsize=14, fontweight='bold')


def plot_horizontal_bar(ax, values: pd.Series, labels: pd.Index,
                        colors: list[str] | None = None,
                        title: str = "", xlabel: str = "",
                        add_values: bool = True):
    """Plot horizontal bar chart."""
    if colors is None:
        colors = [PRIMARY_COLOR] * len(values)

    bars = ax.barh(range(len(values)), values, color=colors, edgecolor=FIGURE_FACE_COLOR,
                   linewidth=0.5, height=0.6)
    ax.set_yticks(range(len(labels)))
    ax.set_yticklabels(labels)
    ax.invert_yaxis()
    ax.set_title(title, fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel(xlabel)
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(format_thousands))

    if add_values:
        for i, (bar, val) in enumerate(zip(bars, values)):
            ax.annotate(f'{val:,.0f}', xy=(val, i), xytext=(8, 0),
                        textcoords='offset points', va='center', fontsize=9, color=TEXT_PRIMARY)


def plot_correlation_heatmap(ax, corr_matrix: pd.DataFrame, method: str = "pearson",
                             vmin: float = -0.8, vmax: float = 0.8,
                             title: str = ""):
    """Plot annotated correlation heatmap (lower triangle only)."""
    mask = np.triu(np.ones_like(corr_matrix, dtype=bool), k=1)
    cmap = sns.diverging_palette(220, 20, as_cmap=True)  # blue <-> red
    sns.heatmap(corr_matrix, mask=mask, annot=True, fmt=".2f",
                cmap=cmap, center=0, vmin=vmin, vmax=vmax,
                ax=ax, cbar_kws={'label': f'{method.capitalize()} r', 'shrink': 0.8},
                square=True, linewidths=0.5, linecolor=FIGURE_FACE_COLOR,
                annot_kws={'fontsize': 8})
    ax.set_title(title, fontsize=14, fontweight='bold', pad=15)
    plt.setp(ax.get_xticklabels(), rotation=35, ha='right', fontsize=9)
    plt.setp(ax.get_yticklabels(), rotation=0, fontsize=9)


def plot_scatter_regression(ax, x: pd.Series, y: pd.Series,
                            sample_n: int = 5000, color: str = PRIMARY_COLOR,
                            reg_color: str = ACCENT_RED, alpha: float = 0.1,
                            title: str = "", xlabel: str = "", ylabel: str = ""):
    """Plot scatter with regression line."""
    # Sample for performance
    if len(x) > sample_n:
        idx = np.random.choice(len(x), sample_n, replace=False)
        x_s = x.iloc[idx]
        y_s = y.iloc[idx]
    else:
        x_s, y_s = x, y

    # Scatter
    ax.scatter(x_s, y_s, alpha=alpha, s=12, color=color, edgecolors='none', rasterized=True)

    # Regression line
    from scipy import stats
    mask = x_s.notna() & y_s.notna()
    if mask.sum() > 10:
        slope, intercept, r_value, _p_value, _std_err = stats.linregress(x_s[mask], y_s[mask])
        x_line = np.linspace(x_s[mask].min(), x_s[mask].max(), 100)
        y_line = slope * x_line + intercept
        ax.plot(x_line, y_line, color=reg_color, linewidth=2.5,
                label=f'r = {r_value:.3f}')
        ax.legend(fontsize=9, loc='upper left', framealpha=0.9)

    ax.set_title(title, fontsize=12, fontweight='bold')
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)


def plot_grouped_bars(ax, group_stats: pd.DataFrame, group_col: str, value_col: str,
                      title: str = "", xlabel: str = "", color: str = PRIMARY_COLOR):
    """Plot grouped bar chart with error bars (CI)."""
    x_pos = range(len(group_stats))
    ax.bar(x_pos, group_stats[value_col], color=color, edgecolor=FIGURE_FACE_COLOR,
           linewidth=0.5, width=0.6, yerr=[
               group_stats[value_col] - group_stats['ci_lower'],
               group_stats['ci_upper'] - group_stats[value_col]
           ], capsize=4, error_kw={'linewidth': 1, 'color': TEXT_SECONDARY})
    ax.set_xticks(x_pos)
    ax.set_xticklabels(group_stats[group_col], rotation=35, ha='right', fontsize=9)
    ax.set_title(title, fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel("")
    ax.set_ylabel(xlabel)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(format_thousands))

    # Add count labels
    for i, row in group_stats.iterrows():
        ax.annotate(f'n={int(row["count"]):,}', xy=(row[value_col], x_pos[list(x_pos).index(i)]),
                    xytext=(0, -20), textcoords='offset points',
                    ha='center', va='top', fontsize=8, color=TEXT_SECONDARY)


def plot_time_series(ax, years: pd.Series, values: pd.Series, counts: pd.Series,
                     color: str = PRIMARY_COLOR, title: str = "",
                     ylabel: str = "", secondary_ylabel: str = "Track count"):
    """Plot time series with track counts as bars."""
    ax2 = ax.twinx()
    ax2.bar(years, counts, color=NEUTRAL_COLOR, alpha=0.3, width=0.8, label='Track count')
    ax.plot(years, values, color=color, linewidth=2.5, marker='o', markersize=4, label='Mean')
    ax.set_title(title, fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel("Year")
    ax.set_ylabel(ylabel)
    ax2.set_ylabel(secondary_ylabel)
    ax2.yaxis.set_major_formatter(mticker.FuncFormatter(format_thousands))
    # Combined legend
    lines1, labels1 = ax.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax.legend(lines1 + lines2, labels1 + labels2, loc='upper left', fontsize=9, framealpha=0.9)


def plot_violin_by_group(ax, df: pd.DataFrame, x_col: str, y_col: str,
                         order: list | None = None,
                         color: str = PRIMARY_COLOR, title: str = "",
                         xlabel: str = "", ylabel: str = ""):
    """Plot violin plot by group."""
    sns.violinplot(data=df, x=x_col, y=y_col, order=order, ax=ax,
                   color=color, inner="quartile", linewidth=1, cut=0)
    ax.set_title(title, fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    plt.setp(ax.get_xticklabels(), rotation=35, ha='right', fontsize=9)


def plot_pairplot(df: pd.DataFrame, columns: list[str], sample_n: int = 2000,
                  title: str = "") -> plt.Figure:
    """Create pairplot with sampling."""
    sample_df = df[columns].dropna().sample(min(sample_n, len(df)), random_state=42)
    g = sns.pairplot(sample_df, diag_kind='kde',
                     plot_kws={'alpha': 0.15, 's': 12, 'color': PRIMARY_COLOR, 'edgecolors': 'none', 'rasterized': True},
                     diag_kws={'color': ACCENT_GREEN, 'linewidth': 1.5},
                     corner=True)
    g.fig.suptitle(title, y=1.015, fontsize=14, fontweight='bold')
    g.fig.subplots_adjust(top=0.93)
    return g.fig


def plot_hexbin_regression(ax, x: pd.Series, y: pd.Series,
                           gridsize: int = 40, color: str = PRIMARY_COLOR,
                           reg_color: str = ACCENT_RED, alpha: float = 0.9,
                           title: str = "", xlabel: str = "", ylabel: str = ""):
    """Plot a hexbin density scatter with an overlaid regression line.

    Used instead of a plain scatter for ~60k points: hexbin collapses the
    point cloud into a readable density grid while the regression line still
    shows the trend and Pearson r.
    """
    mask = x.notna() & y.notna()
    xb, yb = x[mask].astype(float), y[mask].astype(float)

    hb = ax.hexbin(xb, yb, gridsize=gridsize, mincnt=1, cmap="Blues", alpha=alpha)
    cb = plt.colorbar(hb, ax=ax, pad=0.02)
    cb.set_label("Point density", fontsize=8)
    cb.ax.tick_params(labelsize=7)

    if len(xb) > 10:
        slope, intercept, r_value, _p, _se = stats.linregress(xb, yb)
        x_line = np.linspace(xb.min(), xb.max(), 200)
        y_line = slope * x_line + intercept
        ax.plot(x_line, y_line, color=reg_color, linewidth=2.5,
                label=f'r = {r_value:.3f}')
        ax.legend(fontsize=9, loc="upper left", framealpha=0.9)

    ax.set_title(title, fontsize=12, fontweight="bold")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)


def plot_category_counts(ax, counts: pd.Series, labels: list, title: str = "",
                         xlabel: str = "", color: str = PRIMARY_COLOR):
    """Bar chart of counts per category (e.g. key, mode)."""
    bars = ax.bar(range(len(counts)), counts.values, color=color,
                  edgecolor=FIGURE_FACE_COLOR, linewidth=0.5)
    ax.set_xticks(range(len(labels)))
    ax.set_xticklabels(labels, rotation=0, fontsize=9)
    ax.set_title(title, fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Number of tracks")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(format_thousands))
    for bar, val in zip(bars, counts.values):
        ax.annotate(f"{int(val):,}", xy=(bar.get_x() + bar.get_width() / 2, bar.get_height()),
                    xytext=(0, 4), textcoords="offset points", ha="center", va="bottom",
                    fontsize=8, color=TEXT_PRIMARY)


def plot_category_mean_popularity(ax, stats_df: pd.DataFrame, title: str = ""):
    """Bar chart of mean popularity per category with n labels.

    `stats_df` must have columns: category, mean, count.
    """
    cats = stats_df["category"].tolist()
    means = stats_df["mean"].tolist()
    counts = stats_df["count"].tolist()

    bars = ax.barh(range(len(cats)), means, color=PRIMARY_COLOR,
                   edgecolor=FIGURE_FACE_COLOR, linewidth=0.5, height=0.6)
    ax.set_yticks(range(len(cats)))
    ax.set_yticklabels(cats, fontsize=9)
    ax.invert_yaxis()
    ax.set_title(title, fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Mean popularity")
    for bar, mean, n in zip(bars, means, counts):
        ax.annotate(f"{mean:.1f} (n={int(n):,})", xy=(mean, bar.get_y() + bar.get_height() / 2),
                    xytext=(8, 0), textcoords="offset points", va="center", fontsize=9,
                    color=TEXT_PRIMARY)


def plot_language_popularity(ax, lang_stats: pd.DataFrame, title: str = "",
                             exclude_unknown: bool = True):
    """Plot popularity by language with counts."""
    if exclude_unknown:
        plot_df = lang_stats[lang_stats['language'] != 'Unknown'].copy()
    else:
        plot_df = lang_stats.copy()

    y_pos = range(len(plot_df))
    colors = [HIGHLIGHT_COLOR if lang == 'Korean' else PRIMARY_COLOR for lang in plot_df['language']]
    bars = ax.barh(y_pos, plot_df['mean'], color=colors, edgecolor=FIGURE_FACE_COLOR,
                   linewidth=0.5, height=0.6, xerr=[
                       plot_df['mean'] - plot_df['ci_lower'],
                       plot_df['ci_upper'] - plot_df['mean']
                   ], capsize=4, error_kw={'linewidth': 1, 'color': TEXT_SECONDARY})
    ax.set_yticks(y_pos)
    ax.set_yticklabels(plot_df['language'])
    ax.invert_yaxis()
    ax.set_title(title, fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel("Mean Popularity (95% CI)")

    # Add count labels
    for i, (bar, row) in enumerate(zip(bars, plot_df.itertuples())):
        ax.annotate(f'{row.mean:.1f} (n={int(row.count):,})', xy=(row.mean, i), xytext=(8, 0),
                    textcoords='offset points', va='center', fontsize=9, color=TEXT_PRIMARY)