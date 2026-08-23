import pandas as pd

df = pd.read_csv(r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\runs.csv")

filtered_decimal = df[(df['start_adx'] >= 23) & 
                      (df['start_atrP'] >= 0.23)]
pct_sum_decimal = filtered_decimal['pct'].sum()
pct_sum_all     = df['pct'].sum()

print(f"Decimal (start_atrP >= 0.23)::{pct_sum_decimal:.4f}% (Runs::{len(filtered_decimal)})")
print(filtered_decimal)

pct_stats = {
    "count": len(filtered_decimal),
    "min": filtered_decimal['pct'].min(),
    "max": filtered_decimal['pct'].max(),
    "mean": filtered_decimal['pct'].mean()
}
print(pct_stats)
print(pct_sum_all)