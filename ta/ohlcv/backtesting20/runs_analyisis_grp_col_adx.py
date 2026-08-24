import pandas as pd

# Load dataset
csv_path = r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\runs.csv"
df_runs = pd.read_csv(csv_path).dropna(subset=['pct'])

# Create 20 equal-width bins for start_adx
df_runs['adx_bucket'] = pd.cut(df_runs['start_adx'], bins=20)

# Group by ADX bucket and calculate pct min, mean, max (plus count)
adx_summary = df_runs.groupby('adx_bucket', observed=False).agg(
    count=('pct', 'count'),
    pct_min=('pct', 'min'),
    pct_mean=('pct', 'mean'),
    pct_max=('pct', 'max')
).reset_index()

# Format percentages for cleaner display
formatted_summary = adx_summary.copy()
for col in ['pct_min', 'pct_mean', 'pct_max']:
    formatted_summary[col] = formatted_summary[col].apply(lambda x: f"{x:.2f}%" if pd.notna(x) else "N/A")

print(formatted_summary)