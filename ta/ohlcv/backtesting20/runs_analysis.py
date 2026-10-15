# DEP, see runs_analysis_comb.py

import pandas as pd

# trying to make this common across all plot files
coin    = "koru".upper()
pct_GTE = None # 1.50
thisFile = __file__.split("\\")[-1].replace(".py", "")
csvIn_runs    = fr"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\csvs_runs\runs_{coin}.csv"

df_runs = pd.read_csv(csvIn_runs)

# ==========================================
# FILTER PARAMETERS (Set to None to disable)
# ==========================================
MIN_ATRP     = .2 # 0.177 # 0.199 # Minimum start_atrP
MAX_ATRP     = 1.25 # 0.678 # 0.736 # Maximum start_atrP
MIN_ADX      = 18 # 15.179 # 34 # Minimum start_adx
MAX_ADX      = 32 # 31.000 # 44 # Maximum start_adx
EMA200_SIDE  = None # "above", "below", or None
EMA200_DISTP = None # Minimum distance % from EMA200 (or None), ex: 1.0
SIDE         = None # "long", "short", or None
FILTER_MIN   = pct_GTE
# coin         = coin
csvOut_trades = fr"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\csvs_trades\{thisFile}__{coin}_{MIN_ATRP}_{MAX_ATRP}_{MIN_ADX}_{MAX_ADX}.csv" 
figure_out    = fr"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\plots_hist\{ thisFile}__{coin}_{MIN_ATRP}_{MAX_ATRP}_{MIN_ADX}_{MAX_ADX}.png"

# time_start,time_end,side,start_adx,start_atrP,start_ema200_side,start_ema200_distP,pct
# Build condition mask dynamically
mask = pd.Series(True, index=df_runs.index)
if MIN_ADX is not None:
    mask &= (df_runs['start_adx'] >= MIN_ADX)
if MAX_ADX is not None:
    mask &= (df_runs['start_adx'] <= MAX_ADX)
if MIN_ATRP is not None:
    mask &= (df_runs['start_atrP'] >= MIN_ATRP)
if MAX_ATRP is not None:
    mask &= (df_runs['start_atrP'] <= MAX_ATRP)
if EMA200_SIDE is not None:
    mask &= (df_runs['start_ema200_side'] == EMA200_SIDE)
if EMA200_DISTP is not None:
    mask &= (df_runs['start_ema200_distP'] >= EMA200_DISTP)
if SIDE is not None:
    mask &= (df_runs['side'] == SIDE)

# Apply filter
df_runs_filtered = df_runs[mask]

# Helper function to calculate win rate percentage
def get_winrate(df):
    valid = df.dropna(subset=['pct'])
    return (valid['pct'] > 0).sum() / len(valid) * 100 if len(valid) > 0 else 0.0

# Side-by-side comparison DataFrame
comparison_df = pd.DataFrame({
    'df_runs': [
        len(df_runs),
        get_winrate(df_runs),
        df_runs['pct'].min(),
        df_runs['pct'].max(),
        df_runs['pct'].mean(),
        df_runs['pct'].sum()
    ],
    'df_runs_filtered': [
        len(df_runs_filtered),
        get_winrate(df_runs_filtered),
        df_runs_filtered['pct'].min(),
        df_runs_filtered['pct'].max(),
        df_runs_filtered['pct'].mean(),
        df_runs_filtered['pct'].sum()
    ]
}, index=['count', 'winrate', 'min', 'max', 'mean', 'sum'])

# Format count with 0 decimals and the rest with 2 decimals
formatted_df = comparison_df.apply(
    lambda row: row.map(lambda x: f"{int(x)}" if row.name == 'count' else f"{x:.2f}"), 
    axis=1
)
print(formatted_df)
print(f'''{'MIN_ADX':<15}{MIN_ADX}-{MAX_ADX}
{'MIN_ATRP':<15}{MIN_ATRP}-{MAX_ATRP}
{'EMA200_SIDE':<15}{EMA200_SIDE}
{'EMA200_DISTP':<15}{EMA200_DISTP}
{'SIDE':<15}{SIDE}
{'pct>=':<15}{FILTER_MIN}
{'coin':<15}{coin}
''')

df_runs_filtered.to_csv(csvOut_trades, index=False)
print(f'output::{csvOut_trades}')

# simple equity curve from df_runs_filtered
# https://claude.ai/chat/4873eb54-510d-4866-a59e-8f831dc6445f
import matplotlib.pyplot as plt
# Ensure time_start is datetime and sorted
df_runs_filtered = df_runs_filtered.sort_values('time_start')
df_runs_filtered['time_start'] = pd.to_datetime(df_runs_filtered['time_start'])
# Cumulative sum of pct
df_runs_filtered['cum_pct'] = df_runs_filtered['pct'].cumsum()
# Plot
fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(df_runs_filtered['time_start'], df_runs_filtered['cum_pct'], linewidth=1.2)
ax.axhline(0, color='gray', linewidth=0.8, linestyle='--')
ax.set_xlabel('Date')
ax.set_ylabel('Cumulative % Return')
ax.set_title('Equity Curve')
ax.grid(alpha=0.3)
colors = df_runs_filtered['pct'].apply(lambda x: 'green' if x > 0 else 'red')
ax.scatter(df_runs_filtered['time_start'], df_runs_filtered['cum_pct'], s=20, color=colors, zorder=2)

fig.autofmt_xdate()
plt.tight_layout()
plt.show()