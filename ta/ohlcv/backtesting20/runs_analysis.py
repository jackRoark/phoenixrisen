import pandas as pd

df_runs = pd.read_csv(r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\runs.csv")
pct_sum_all = df_runs['pct'].sum()
print("pct_sum_all", pct_sum_all )

# time_start,time_end,side,start_adx,start_atrP,start_ema200_side,start_ema200_distP,pct
df_runs_filtered = df[(df['start_adx']          >= 23  ) & 
                      (df['start_atrP']         >= 0.23) &
                      (df['start_ema200_side']   = "foo") &
                      (df['start_ema200_distP']  = "foo") &
                      (df['side']                = "foo") 
                      ]

print(df_runs_filtered)

print this in two colums, df_runs v.df_runs_filtered :

    "count"       : len(df_runs_filtered),
    "min":        df_runs_filtered['pct'].min(),         df_runs['pct'].min()        
    "max":        df_runs_filtered['pct'].max(),         df_runs['pct'].max()        
    "mean":        df_runs_filtered['pct'].mean(),       df_runs['pct'].mean()          
    "sum":        df_runs_filtered['pct'].sum()          df_runs['pct'].sum()       
}
