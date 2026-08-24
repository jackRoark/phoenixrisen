import pandas as pd

# Load dataset and clean missing values
csv_path = r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\runs.csv"
df_runs = pd.read_csv(csv_path).dropna(subset=['pct'])

# time_start,time_end,side,start_adx,start_atrP,start_ema200_side,start_ema200_distP,pct
# Base Filters
MIN_ADX  = 10.455
MIN_ATRP = 0.073263
EMA200_DISTP = None

base_mask = (
    (df_runs['start_adx']          >= MIN_ADX         ) & 
    (df_runs['start_atrP']         >= MIN_ATRP        ) # & 
    # (df_runs['start_ema200_distP'] >= EMA200_DISTP)
)

# Conditions
cond_lb = base_mask & (df_runs['side'] == 'long')  & (df_runs['start_ema200_side'] == 'below')
cond_sa = base_mask & (df_runs['side'] == 'short') & (df_runs['start_ema200_side'] == 'above')
cond_la = base_mask & (df_runs['side'] == 'long')  & (df_runs['start_ema200_side'] == 'above')
cond_sb = base_mask & (df_runs['side'] == 'short') & (df_runs['start_ema200_side'] == 'below')

# Subsets
df_lb = df_runs[cond_lb]
df_sa = df_runs[cond_sa]
df_la = df_runs[cond_la]
df_sb = df_runs[cond_sb]

# Helper function for winrate
def get_winrate(df):
    return (df['pct'] > 0).sum() / len(df) * 100 if len(df) > 0 else 0.0

# Comparison Table with winrate and avg_trd
comparison_df = pd.DataFrame({
    'df_runs':     [len(df_runs), get_winrate(df_runs), df_runs['pct'].min(), df_runs['pct'].max(), df_runs['pct'].mean(), df_runs['pct'].sum(), df_runs['pct'].sum() / len(df_runs)],
    'long_below':  [len(df_lb), get_winrate(df_lb), df_lb['pct'].min(), df_lb['pct'].max(), df_lb['pct'].mean(), df_lb['pct'].sum(), df_lb['pct'].sum() / len(df_lb) if len(df_lb) > 0 else 0],
    'short_above': [len(df_sa), get_winrate(df_sa), df_sa['pct'].min(), df_sa['pct'].max(), df_sa['pct'].mean(), df_sa['pct'].sum(), df_sa['pct'].sum() / len(df_sa) if len(df_sa) > 0 else 0],
    'long_above':  [len(df_la), get_winrate(df_la), df_la['pct'].min(), df_la['pct'].max(), df_la['pct'].mean(), df_la['pct'].sum(), df_la['pct'].sum() / len(df_la) if len(df_la) > 0 else 0],
    'short_below': [len(df_sb), get_winrate(df_sb), df_sb['pct'].min(), df_sb['pct'].max(), df_sb['pct'].mean(), df_sb['pct'].sum(), df_sb['pct'].sum() / len(df_sb) if len(df_sb) > 0 else 0],
}, index=['count', 'winrate', 'min', 'max', 'mean', 'sum', 'avg_trd'])

# Formatting
formatted_df = comparison_df.apply(
    lambda row: row.map(lambda x: f"{int(x)}" if row.name == 'count' else f"{x:.2f}%"), 
    axis=1
)

print(formatted_df)
print(f'''MIN_ADX::::::::{MIN_ADX} 
MIN_ATRP::::::{MIN_ATRP}
EMA200_DISTP::{EMA200_DISTP}
'''
)