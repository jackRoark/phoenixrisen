import pandas as pd
import numpy as np
from pathlib import Path

# trying to make this common across all plot files
coin    = "MVLL"
pct_GTE = None # 1.50
thisFile = __file__.split("\\")[-1].replace(".py", "")
csvIn_runs    = fr"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\runs_{coin}.csv"
# csvOut_trades = fr"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\tradesLists\buckets\{thisFile}_intervals_{coin}_{pct_GTE}.csv"
figure_out    = fr"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\plots_hist\{thisFile}__{coin}_{pct_GTE}.png"

df_runs = pd.read_csv(csvIn_runs)#.dropna(subset=['pct'])
mask = df_runs['pct'].isna()
missing_rows = df_runs[mask]
# print(missing_rows)

# bins vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
# Create 20 equal-width bins strictly between 8 and 28 (bin width = 1.0)
# adx_bins = np.linspace(1, 100, 40)           # ||||||||||||
# adx_bins = np.arange(10, 50, 2)
# df_runs["adx_bucket"] = pd.cut(df_runs["start_adx"], bins=adx_bins)

# quantiles--------------------------------------------------
# df_runs['adx_bucket'] = pd.qcut(df_runs['pct'], q=5)

# Equal-width bins (auto) instead of quantiles----------------
# df_runs['adx_bucket'] = pd.cut(df_runs['start_adx'], bins=100)

# unknown start and end, step 2--------------------------------
# https://www.meta.ai/prompt/c5ce7ffc-9061-41a8-9095-3ea919d3f8be
import math
step = 2
col = df_runs["start_adx"]
lo = math.floor(col.min())   # 7.721... -> 7
hi_raw = math.ceil(col.max()) # 67.723... -> 68
# make hi land on the 2-step grid from lo
# 7 -> 68 needs 30.5 steps, so round up to 31 steps -> 7 + 31*2 = 69
n_steps = math.ceil((hi_raw - lo) / step)
hi = lo + n_steps * step
adx_bins = np.arange(lo, hi + 1e-9, step)  # 7,9,11,...,67,69
df_runs["adx_bucket"] = pd.cut(col, bins=adx_bins, include_lowest=True)
# bins ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

# Group by ADX bucket and calculate pct min, mean, max (plus count)
adx_summary = df_runs.groupby('adx_bucket', observed=False).agg(
    count=('pct', 'count'),
    pct_mean=('pct', 'mean'),
    pct_sum=('pct', 'sum'),
    winrate=('pct', lambda x: (x > 0).sum() / len(x)*100),
    spacer=('pct', lambda x: '-----'),
    pct_min=('pct', 'min'),
    pct_max=('pct', 'max')
).reset_index()

# ---- Sort control ------------------------------------------------------------
sort_by = None  # 'pct_sum', 'winrate', 'pct_mean', 'count', or None
ascending = False    # True for ascending, False for descending
if sort_by is not None:
    adx_summary = adx_summary.sort_values(sort_by, ascending=ascending)
# sort by multiple columns
# adx_summary = adx_summary.sort_values(
#     ['winrate', 'count'], ascending=[False, False]
# )

# Format percentages for cleaner display----------------------------------------
formatted_summary = adx_summary.copy()
for col in ['pct_min', 'pct_mean', 'pct_max', 'pct_sum', 'winrate']:
    formatted_summary[col] = formatted_summary[col].apply(lambda x: f"{x:.2f}%" if pd.notna(x) else "N/A")

print(f"{coin} " * 10)
print(formatted_summary)
print((coin + ' ')* 10)

## for bucket, group in df_runs.groupby('adx_bucket', observed=False):
##     # Build a safe filename from the bucket interval, e.g. "0.025_0.05"
##     label = f"{bucket.left:.3f}_{bucket.right:.3f}"
##     out_path = out_dir / f"adx_{label}.csv"
##     group.to_csv(out_path, index=False)
## print(f"printed trades lsit to {out_dir}")
## print(f"CSV rows: {len(df_runs):,} | Sum of bucket counts: {adx_summary['count'].sum():,}")