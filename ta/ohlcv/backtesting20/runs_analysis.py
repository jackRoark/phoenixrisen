import pandas as pd

df_runs = pd.read_csv(r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\runs.csv")

# time_start,time_end,side,start_adx,start_atrP,start_ema200_side,start_ema200_distP,pct
df_runs_filtered = df_runs[
    (df_runs['start_adx'] >= 23) & 
    (df_runs['start_atrP'] >= 0.23) &
    (df_runs['start_ema200_side'] == "above") &  # "above" or "below"
    (df_runs['side'] == "long")                  # "long" or "short"
]

# Side-by-side comparison DataFrame
comparison_df = pd.DataFrame({
    'df_runs': [
        len(df_runs),
        df_runs['pct'].min(),
        df_runs['pct'].max(),
        df_runs['pct'].mean(),
        df_runs['pct'].sum()
    ],
    'df_runs_filtered': [
        len(df_runs_filtered),
        df_runs_filtered['pct'].min(),
        df_runs_filtered['pct'].max(),
        df_runs_filtered['pct'].mean(),
        df_runs_filtered['pct'].sum()
    ]
}, index=['count', 'min', 'max', 'mean', 'sum'])

print(comparison_df)