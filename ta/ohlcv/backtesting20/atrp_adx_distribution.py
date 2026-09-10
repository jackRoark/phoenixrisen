"""
Distribution of start_atrP and start_adx for runs meeting a pct threshold.

Two histograms side by side, each with median (dashed) and mean (dotted) lines.

To reuse with new data: edit the CONFIG block below.
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# trying to make this common across all plot files
coin    = "MVLL"
pct_GTE = 1.50
thisFile = __file__.split("\\")[-1].replace(".py", "")
csvIn_runs    = fr"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\runs_{coin}.csv"
csvOut_trades = fr"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\tradesLists\buckets\{thisFile}_intervals_{coin}_{pct_GTE}.csv"
figure_out    = fr"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\plots_hist\{thisFile}__{coin}_{pct_GTE}.png"

# ================= CONFIG — edit this block for new data =================
FILTER_COL = 'pct'
FILTER_MIN = pct_GTE  # keep rows where FILTER_COL >= FILTER_MIN (set None to disable)

ATRP_COL = 'start_atrP'
ADX_COL  = 'start_adx'
BINS     = 30
# ============================================================================

df = pd.read_csv(csvIn_runs)
sub = df[df[FILTER_COL] >= FILTER_MIN] if FILTER_MIN is not None else df

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# ---  helper function to draw std-dev lines ---
def add_std_lines(ax, series):
    mean = series.mean()
    std = series.std()
    for k, color, ls in [(1, 'blue', ':'), (2, 'purple', '--')]:
        for sign in (-1, 1):
            x = mean + sign*k*std
            ax.axvline(x, color=color, linestyle=ls, linewidth=1.3, label=f'±{k} std' if sign == 1 else None)
            if k == 1: # only label +-1 sigma
                ax.text(x, 0.95, f"std:\n{x:.3f}", transform=ax.get_xaxis_transform(), 
                        ha='center' if sign == -1 else 'center', va='top', rotation=0, backgroundcolor='white')
                
axes[0].hist(sub[ATRP_COL], bins=BINS, color='#4C72B0', alpha=0.85, edgecolor='white')
axes[0].axvline(sub[ATRP_COL].median(), color='red', linestyle='--', linewidth=1.5,
                 label=f"median={sub[ATRP_COL].median():.3f}")
axes[0].axvline(sub[ATRP_COL].mean(), color='black', linestyle=':', linewidth=1.5,
                 label=f"mean={sub[ATRP_COL].mean():.3f}")
add_std_lines(axes[0], sub['start_atrP'])
axes[0].set_xlabel(ATRP_COL + ' - ' + coin)
axes[0].set_ylabel('count of runs')
axes[0].set_title(f'Distribution of {ATRP_COL} - {coin}\n({FILTER_COL} >= {FILTER_MIN}, n={len(sub)})')
axes[0].legend(fontsize=8)

axes[1].hist(sub[ADX_COL], bins=BINS, color='#C44E52', alpha=0.85, edgecolor='white')
axes[1].axvline(sub[ADX_COL].median(), color='blue', linestyle='--', linewidth=1.5,
                 label=f"median={sub[ADX_COL].median():.1f}")
axes[1].axvline(sub[ADX_COL].mean(), color='black', linestyle=':', linewidth=1.5,
                 label=f"mean={sub[ADX_COL].mean():.1f}")
add_std_lines(axes[1], sub['start_adx'])
axes[1].set_xlabel(ADX_COL + ' - ' + coin)
axes[1].set_ylabel('count of runs')
axes[1].set_title(f'Distribution of {ADX_COL} - {coin}\n({FILTER_COL} >= {FILTER_MIN}, n={len(sub)})')
axes[1].legend(fontsize=8)

plt.tight_layout()
plt.savefig(figure_out, dpi=130)
print("saved to", figure_out)
