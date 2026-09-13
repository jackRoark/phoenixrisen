# https://chat.deepseek.com/a/chat/s/c3b53ba2-08cd-4afd-9ef8-289b1505d406
import pandas as pd

# ==========================================
# INPUT VALUES (set what you want to test)
# ==========================================
coin     = "PUMP".upper()  # "PUMP", "MVLL", "MVLLUSDT", etc.
MIN_ATRP = 0.30
MAX_ATRP = 0.45
MIN_ADX  = 44
MAX_ADX  = 68

SORT_BY  = 'count' # 'count', 'sum', or 'mean'
SORT_ASC = False   # True = low ? high, False = high ? low

thisFile   = __file__.split("\\")[-1].replace(".py", "")
csvIn_runs = fr"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\runs_{coin}.csv"
figure_out = fr"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\plots_hist\{thisFile}__{coin}_{MIN_ATRP}_{MAX_ATRP}_{MIN_ADX}_{MAX_ADX}.png"

df_runs = pd.read_csv(csvIn_runs)

# ==========================================
# COMBINATIONS  (a var absent from a combo => None)
#   #1  MIN_ATRP, MAX_ATRP
#   #2  MIN_ATRP
#   #3  MIN_ADX, MAX_ADX
#   #4  MIN_ADX
#   #5  MIN_ATRP, MAX_ATRP, MIN_ADX, MAX_ADX
#   #6  MIN_ATRP, MIN_ADX, MAX_ADX
#   #7  MIN_ATRP, MAX_ATRP, MIN_ADX
# ==========================================
combos = [
    (None,     None,     None,     None),
    
    (MIN_ATRP, MAX_ATRP, None,     None),
    (MIN_ATRP, None,     None,     None),
    
    (None,     None,     MIN_ADX,  MAX_ADX),
    (None,     None,     MIN_ADX,  None),
    
    (MIN_ATRP, MAX_ATRP, MIN_ADX,  MAX_ADX),
    
    (MIN_ATRP, None,     MIN_ADX,  MAX_ADX),
    (MIN_ATRP, MAX_ATRP, MIN_ADX,  None),
]

def get_winrate(df):
    valid = df.dropna(subset=['pct'])
    return (valid['pct'] > 0).sum() / len(valid) * 100 if len(valid) > 0 else 0.0

rows = []
for i, (min_atrp, max_atrp, min_adx, max_adx) in enumerate(combos, start=1):
    mask = pd.Series(True, index=df_runs.index)
    if min_atrp is not None: mask &= (df_runs['start_atrP'] >= min_atrp)
    if max_atrp is not None: mask &= (df_runs['start_atrP'] <= max_atrp)
    if min_adx  is not None: mask &= (df_runs['start_adx']  >= min_adx)
    if max_adx  is not None: mask &= (df_runs['start_adx']  <= max_adx)

    d = df_runs[mask]
    rows.append({
        '#':        i,
        'MIN_ATRP': min_atrp,
        'MAX_ATRP': max_atrp,
        '-1':        '--',
        'MIN_ADX':  min_adx,
        'MAX_ADX':  max_adx,
        '-2':        '--',
        'count':    len(d),
        'winrate':  get_winrate(d),
        '-3':        '--',
        'min':      d['pct'].min(),
        'max':      d['pct'].max(),
        '-4':        '--',
        'mean':     d['pct'].mean(),
        'sum':      d['pct'].sum(),
    })
df_results = pd.DataFrame(rows)

decimals_zero = ['#', 'count', 'MIN_ADX', 'MAX_ADX']
decimals_one  = ['winrate']
spacer_cols   = {'-1', '-2', '-3', '-4'}
formatted_df = df_results.apply(
    lambda col: (
        col
        if col.name in spacer_cols
        else col.map(lambda x: f'{x:.0f}')
        if col.name in decimals_zero
        else col.map(lambda x: f'{x:.1f}')
        if col.name in decimals_one
        else col.map(lambda x: f'{x:.2f}')
    )
)
print(formatted_df.to_string(index=False))

import numpy as np
import matplotlib.pyplot as plt

plot_df = (
    df_results
    .sort_values(
        by=SORT_BY,
        ascending=SORT_ASC,
        kind='stable',
        na_position='last',
    )
    .reset_index(drop=True)
)

x = np.arange(len(plot_df))
width = 0.25

# Wider figure and extra right margin for the third y-axis.
fig, ax_mean = plt.subplots(figsize=(18, 7))
fig.subplots_adjust(right=0.80)

# Two independent right-side y-axes.
ax_count = ax_mean.twinx()
ax_sum = ax_mean.twinx()

# Push the sum axis outward so it does not overlap the count axis.
ax_sum.spines['right'].set_position(('axes', 1.07))
ax_sum.spines['right'].set_visible(True)

# Bars: left / center / right within each combination group.
bars_mean = ax_mean.bar(
    x - width,
    plot_df['mean'],
    width,
    label='mean',
    # color='seagreen',
    color='royalblue',
    alpha=0.90,
)
bars_count = ax_count.bar(
    x,
    plot_df['count'],
    width,
    label='count',
    # color='steelblue',
    color='darkorange',
    alpha=0.90,
)
bars_sum = ax_sum.bar(
    x + width,
    plot_df['sum'],
    width,
    label='sum',
    color='purple',
    alpha=0.90,
)

# X-axis labels: one label per parameter combination.
labels = []

for _, row in plot_df.iterrows():
    is_all_data = (
        pd.isna(row['MIN_ATRP'])
        and pd.isna(row['MAX_ATRP'])
        and pd.isna(row['MIN_ADX'])
        and pd.isna(row['MAX_ADX'])
    )

    if is_all_data:
        label = 'ALL DATA\n(no filters)'
    else:
        min_atrp = 'none' if pd.isna(row['MIN_ATRP']) else f"{row['MIN_ATRP']:.2f}"
        max_atrp = 'none' if pd.isna(row['MAX_ATRP']) else f"{row['MAX_ATRP']:.2f}"
        min_adx  = 'none' if pd.isna(row['MIN_ADX'])  else f"{row['MIN_ADX']:.0f}"
        max_adx  = 'none' if pd.isna(row['MAX_ADX'])  else f"{row['MAX_ADX']:.0f}"

        label = (
            f'atrP::{min_atrp}–{max_atrp}\n'
            f'adx::{min_adx}–{max_adx}'
        )

    labels.append(label)

ax_mean.set_xticks(x)
ax_mean.set_xticklabels(labels, fontsize=9)
# ax_mean.set_xlabel('ATRP / ADX filter combination')

# Left y-axis: mean.
ax_mean.set_ylabel('pct Mean', color='royalblue')
ax_mean.tick_params(axis='y', labelcolor='royalblue')
ax_mean.spines['left'].set_color('royalblue')

# First right y-axis: count.
ax_count.set_ylabel('Count', color='darkorange')
ax_count.tick_params(axis='y', labelcolor='darkorange')
ax_count.spines['right'].set_color('darkorange')

# Outer right y-axis: sum.
ax_sum.set_ylabel('pct Sum', color='purple')
ax_sum.tick_params(axis='y', labelcolor='purple')
ax_sum.spines['right'].set_color('purple')

# The zero line belongs to mean because it is the left scale.
ax_mean.axhline(0, color='gray', linewidth=0.9, zorder=0)

ax_mean.grid(axis='y', alpha=0.25)
ax_mean.set_axisbelow(True)

# Optional numeric labels above / below each bar.
ax_mean.bar_label(
    bars_mean,
    labels=[f'{v:.2f}' for v in plot_df['mean']],
    padding=3,
    fontsize=8,
)
ax_count.bar_label(
    bars_count,
    labels=[f'{v:,.0f}' for v in plot_df['count']],
    padding=3,
    fontsize=8,
)
ax_sum.bar_label(
    bars_sum,
    labels=[f'{v:.2f}' for v in plot_df['sum']],
    padding=3,
    fontsize=8,
)

# Combined legend from all three axes.
handles = [bars_mean, bars_count, bars_sum]
ax_mean.legend(handles, ['mean', 'count', 'sum'], loc='upper left')

ax_mean.set_title(
    f'{coin} — atrP/adx comb | '
    f'{SORT_BY.upper()} ({"asc" if SORT_ASC else "desc"}) | '
    f'{MIN_ATRP}-{MAX_ATRP}, {MIN_ADX}-{MAX_ADX}'
    
)

# plt.show()
plt.savefig(figure_out, dpi=130, bbox_inches="tight")
print("saved to", figure_out)