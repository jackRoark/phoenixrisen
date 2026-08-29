import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Load runs.csv
csvIn_runs = r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\runs.csv"
df_runs = pd.read_csv(csvIn_runs)

# 2. Define bins from -2.50 to -0.05 with a step of 0.05
# (49 equal-width intervals; values < -2.50 or > -0.05 are excluded as NaN)
bin_edges = np.linspace(-0.05, 2.50, 0.50)

# 3. Bucket the 'pct' column strictly within range
df_runs['pct_bucket'] = pd.cut(df_runs['pct'], bins=bin_edges)

# 4. Group by bucket and calculate pct_mean
bucket_stats = df_runs.groupby('pct_bucket', observed=False)['pct'].agg(
    pct_mean='mean',
    count='count'
).reset_index()

# Calculate numeric midpoints for display
bucket_stats['midpoint'] = bucket_stats['pct_bucket'].apply(
    lambda x: x.mid if pd.notna(x) else np.nan
)

# Filter out empty buckets for clean console output
valid_stats = bucket_stats.dropna(subset=['pct_mean'])

print("=== BUCKET SUMMARY TABLE ===")
print(valid_stats[['pct_bucket', 'midpoint', 'pct_mean', 'count']].to_string(index=False))

# 5. Plot Histogram
plt.figure(figsize=(12, 6))
plt.bar(
    valid_stats['midpoint'], 
    valid_stats['pct_mean'], 
    width=0.04,  # Fits nicely inside the 0.05 step width
    color='royalblue', 
    edgecolor='black',
    align='center'
)

plt.xlabel("pct Bucket Midpoints (-2.50 to -0.05)")
plt.ylabel("pct Mean")
plt.title("runs.csv: pct Buckets vs. pct_mean")
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()

plt.show()