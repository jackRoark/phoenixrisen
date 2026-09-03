"""
Distribution of start_atrP and start_adx for runs meeting a pct threshold.

Two histograms side by side, each with median (dashed) and mean (dotted) lines.

To reuse with new data: edit the CONFIG block below.
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ================= CONFIG — edit this block for new data =================
CSV_PATH = 'runs.csv'
OUT_PATH = 'atrp_adx_distribution_pct_ge_050.png'

FILTER_COL = 'pct'
FILTER_MIN = 0.50             # keep rows where FILTER_COL >= FILTER_MIN (set None to disable)

ATRP_COL = 'start_atrP'
ADX_COL = 'start_adx'
BINS = 30
# ============================================================================

df = pd.read_csv(CSV_PATH)
sub = df[df[FILTER_COL] >= FILTER_MIN] if FILTER_MIN is not None else df

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

axes[0].hist(sub[ATRP_COL], bins=BINS, color='#4C72B0', alpha=0.85, edgecolor='white')
axes[0].axvline(sub[ATRP_COL].median(), color='red', linestyle='--', linewidth=1.5,
                 label=f"median={sub[ATRP_COL].median():.3f}")
axes[0].axvline(sub[ATRP_COL].mean(), color='black', linestyle=':', linewidth=1.5,
                 label=f"mean={sub[ATRP_COL].mean():.3f}")
axes[0].set_xlabel(ATRP_COL)
axes[0].set_ylabel('count of runs')
axes[0].set_title(f'Distribution of {ATRP_COL}\n({FILTER_COL} >= {FILTER_MIN}, n={len(sub)})')
axes[0].legend()

axes[1].hist(sub[ADX_COL], bins=BINS, color='#C44E52', alpha=0.85, edgecolor='white')
axes[1].axvline(sub[ADX_COL].median(), color='blue', linestyle='--', linewidth=1.5,
                 label=f"median={sub[ADX_COL].median():.1f}")
axes[1].axvline(sub[ADX_COL].mean(), color='black', linestyle=':', linewidth=1.5,
                 label=f"mean={sub[ADX_COL].mean():.1f}")
axes[1].set_xlabel(ADX_COL)
axes[1].set_ylabel('count of runs')
axes[1].set_title(f'Distribution of {ADX_COL}\n({FILTER_COL} >= {FILTER_MIN}, n={len(sub)})')
axes[1].legend()

plt.tight_layout()
plt.savefig(OUT_PATH, dpi=130)
print("saved to", OUT_PATH)
