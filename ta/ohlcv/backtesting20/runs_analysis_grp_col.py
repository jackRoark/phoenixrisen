import pandas as pd
import numpy as np

df_runs = pd.read_csv(r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\runs_MVLLUSDT.csv")
# quantiles---------------------------------------------------------------------
# df_runs['pct_bucket'] = pd.qcut(df_runs['pct'], q=5)

# Equal-width bins instead of quantiles-----------------------------------------
# df_runs['pct_bucket'] = pd.cut(df_runs['pct'], bins=100)

# my custom---------------------------------------------------------------------
# pct_bins = np.arange(-0.05, 4.50, 0.10)
pct_bins = np.arange(0.305, 3.00, 0.10)
df_runs["pct_bucket"] = pd.cut(df_runs["pct"], bins=pct_bins)

summary = df_runs.groupby('pct_bucket', observed=False).agg(
    count=('pct', 'size'),            # <-- bucket counts
    pct_avg=('pct', 'mean'),
    sep=('pct', lambda x: '-----'),   # separator column
    atrP_min=('start_atrP', 'min'),
    atrP_avg=('start_atrP', 'mean'),
    atrP_max=('start_atrP', 'max'),
    sep2=('pct', lambda x: '-----'),   # separator column
    adx_min=('start_adx', 'min'),
    adx_avg=('start_adx', 'mean'),
    adx_max=('start_adx', 'max'),
).reset_index()
print("$ * $ * remember, these are not mid-run, but rather normal st sls")
print(summary.head(30).to_string(index=False))
print("$ * $ * remember, these are not mid-run, but rather normal st sls")

