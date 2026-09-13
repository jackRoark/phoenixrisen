import pandas as pd

# trying to make this common across all plot files
coin    = "pump".upper()
pct_GTE = None # 1.50
thisFile = __file__.split("\\")[-1].replace(".py", "")
csvIn_runs    = fr"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\runs_{coin}.csv"
csvOut_trades = fr"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\tradesLists\buckets\{thisFile}_intervals_{coin}_{pct_GTE}.csv" 
figure_out    = fr"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\plots_hist\{thisFile}__{coin}_{pct_GTE}.png"

df_runs = pd.read_csv(csvIn_runs)

# ==========================================
# FILTER PARAMETERS (Set to None to disable)
# ==========================================
MIN_ATRP     = None # 0.177 # 0.199 # Minimum start_atrP
MAX_ATRP     = None # 0.678 # 0.736 # Maximum start_atrP
MIN_ADX      = 50 # 15.179 # 34 # Minimum start_adx
MAX_ADX      = None # 31.000 # 44 # Maximum start_adx
EMA200_SIDE  = None # "above", "below", or None
EMA200_DISTP = None # Minimum distance % from EMA200 (or None), ex: 1.0
SIDE         = None # "long", "short", or None
FILTER_MIN   = pct_GTE
coin         = coin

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


