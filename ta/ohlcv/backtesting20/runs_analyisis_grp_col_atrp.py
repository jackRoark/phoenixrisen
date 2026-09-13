import pandas as pd
import numpy as np

# trying to make this common across all plot files
coin    = "pump".upper()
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
# Equal-width bins instead of quantiles-------------------------
# df_runs['atrP_bucket'] = pd.cut(df_runs['start_atrP'], bins=100)

# my custom-----------------------------------------------------
# atrP_bins = np.arange(0.00, 0.70, 0.025)   pump
# atrP_bins = np.arange(0.00, 1.70, 0.1)   
# df_runs["atrP_bucket"] = pd.cut(df_runs["start_atrP"], bins=atrP_bins, right=False) # inclusive-->[0.4, 0.425)-->exclusive
# unknown start and end, change step only-----------------------
# https://www.meta.ai/prompt/c5ce7ffc-9061-41a8-9095-3ea919d3f8be
import math
step = .05
col = df_runs["start_atrP"]
lo = np.floor(col.min() / step) * step   # 0.03 -> 0.025
hi = np.ceil(col.max() / step) * step    # 0.61 -> 0.625
atrP_bins = np.arange(lo, hi + 1e-9, step)  # 7,9,11,...,67,69
df_runs["atrP_bucket"] = pd.cut(col, bins=atrP_bins, include_lowest=True)
# bins ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

# Group by atrP bucket and calculate pct min, mean, max (plus count)
atrP_summary = df_runs.groupby('atrP_bucket', observed=False).agg(
    count=('pct', 'count'),
    pct_mean=('pct', 'mean'),
    pct_sum=('pct', 'sum'),
    winrate=('pct', lambda x: (x > 0).sum() / len(x)*100 if len(x) > 0 else np.nan),
    spacer=('pct', lambda x: '-----'),
    pct_min=('pct', 'min'),
    pct_max=('pct', 'max')
).reset_index()

# ---- Sort control ------------------------------------------------------------
sort_by = None  # 'pct_sum', 'winrate', 'pct_mean', 'count', or None
ascending = False    # True for ascending, False for descending
if sort_by is not None:
    atrP_summary = atrP_summary.sort_values(sort_by, ascending=ascending)
# sort by multiple columns
# atrP_summary = atrP_summary.sort_values(
#     ['winrate', 'count'], ascending=[False, False]
# )

# Format percentages for cleaner display
formatted_summary = atrP_summary.copy()
for col in ['pct_min', 'pct_mean', 'pct_max', 'pct_sum', 'winrate']:
    formatted_summary[col] = formatted_summary[col].apply(lambda x: f"{x:.2f}" if pd.notna(x) else "N/A")

print(f"{coin} " * 5)
print(formatted_summary)
print((coin + ' ')* 10)

## for bucket, group in df_runs.groupby('atrP_bucket', observed=False):
##     # Build a safe filename from the bucket interval, e.g. "0.025_0.05"
##     label = f"{bucket.left:.3f}_{bucket.right:.3f}"
##     out_path = out_dir / f"atrP_{label}_{coin}.csv"
##     group.to_csv(out_path, index=False)
## print(f"printed trades lsit to {out_dir}")