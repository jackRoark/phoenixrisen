import pandas as pd

# 1. Load data
csvIn_pg   = r"C:\temp\pg.csv"
csvIn_runs = r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\runs.csv"
df_pg      = pd.read_csv(csvIn_pg)
df_runs    = pd.read_csv(csvIn_runs)

# Add run_id column if it exists as the DataFrame index
if 'run_id' not in df_runs.columns:
    df_runs = df_runs.reset_index().rename(columns={'index': 'run_id'})
    
MIN_ATRP         = None   # Minimum start_atrP
MAX_ATRP         = None   # Maximum start_atrP
MIN_ADX          = 28.473 # Minimum start_adx
MAX_ADX          = None   # Maximum start_adx
EMA200_SIDE  = None # "above", "below", or None
EMA200_DISTP = None    # Minimum distance % from EMA200 (or None), ex: 1.0
SIDE         = None  # "long", "short", or None
TARGET_PCT   = 0.50

# 2. Convert timestamps and sort for merge_asof
df_pg['ts_formatted'] = pd.to_datetime(df_pg['ts_formatted'])
df_runs['time_start'] = pd.to_datetime(df_runs['time_start'])

df_pg = df_pg.sort_values('ts_formatted')
df_runs = df_runs.sort_values('time_start')

# 3. Merge run properties onto pg.csv based on active time_start
df_pg = pd.merge_asof(
    df_pg,
    df_runs[['time_start', 'run_id', 'side', 'start_ema200_side', 'start_ema200_distP']],
    left_on='ts_formatted',
    right_on='time_start',
    direction='backward'
)

# Drop any leading rows prior to the first run in runs.csv
df_pg = df_pg.dropna(subset=['run_id'])
df_pg['run_id'] = df_pg['run_id'].astype(int)

# 4. Evaluate Mid-Run Entries
results = []

for run_id, group in df_pg.groupby('run_id'):
    side = group['side'].iloc[0]

    # Build bar-level trigger mask dynamically
    trigger_mask = pd.Series(True, index=group.index)
    
    if MIN_ATRP is not None:
        trigger_mask &= (group['atrP'] >= MIN_ATRP)
    if MAX_ATRP is not None:
        trigger_mask &= (df_runs['start_atrP'] <= MAX_ATRP)
    if MIN_ADX is not None:
        trigger_mask &= (group['adx'] >= MIN_ADX)
    if MAX_ADX is not None:
        trigger_mask &= (df_runs['start_adx'] <= MAX_ADX)        
    if EMA200_SIDE is not None:
        trigger_mask &= (group['start_ema200_side'] == EMA200_SIDE)
    if EMA200_DISTP is not None:
        trigger_mask &= (group['start_ema200_distP'] >= EMA200_DISTP)  # Fixed typo
    if SIDE is not None:
        trigger_mask &= (group['side'] == SIDE)
        
    trigger_bars = group[trigger_mask]
    
    if not trigger_bars.empty:
        entry_idx = trigger_bars.index[0]
        entry_bar = group.loc[entry_idx]
        entry_price = entry_bar['dp_close']
        
        # Last bar of the run right before SuperTrend switches
        last_bar = group.iloc[-1]
        
        if side == 'long':
            stop_price = last_bar['st_upTrend']  # Stop level for longs
            max_fav_price = group.loc[entry_idx:, 'dp_close'].max()
            mfe_pct  = (max_fav_price - entry_price) / entry_price * 100
            sl_pct = (stop_price - entry_price) / entry_price * 100
            mfe = max_fav_price
        else:  # short
            stop_price = last_bar['st_downTrend']  # Stop level for shorts
            min_fav_price = group.loc[entry_idx:, 'dp_close'].min()
            mfe_pct  = (entry_price - min_fav_price) / entry_price * 100
            sl_pct = (entry_price - stop_price) / entry_price * 100
            mfe = min_fav_price
            
        # if target hit, else sl
        if mfe_pct >= TARGET_PCT:
            pnl_target = TARGET_PCT
        else:
            pnl_target = sl_pct
        # if sl for all, just sum sl_pct

        results.append({
            'run_id': run_id,
            'side': side,
            'entry_time': entry_bar['ts_formatted'],
            'entry_price': entry_price,
            'mfe': mfe,
            'mfe_pct': mfe_pct,
            'sl_price': stop_price,
            'sl_pct': sl_pct,
            'pnl_target': pnl_target
        })

df_results = pd.DataFrame(results)

# Helper function to calculate win rate percentage
def get_winrate(df,colName):
    valid = df.dropna(subset=[colName])
    return (valid[colName] > 0).sum() / len(valid) * 100 if len(valid) > 0 else 0.0
# Summary performance
print(f"Total Triggered::{len(df_results)}")
print(f"max  mfe_pct:::::{df_results['mfe_pct'].max():.2f}%")
print(f"mean mfe_pct:::::{df_results['mfe_pct'].mean():.2f}%")
print(f"min  mfe_pct:::::{df_results['mfe_pct'].min():.2f}%")
print(f"-----------------")
print(f"max  sl_pct::::::{df_results['sl_pct'].max():.2f}%")
print(f"mean sl_pct::::::{df_results['sl_pct'].mean():.2f}%")
print(f"min  sl_pct::::::{df_results['sl_pct'].min():.2f}%")
print(f"-----------------")
print(f"MIN_ATRP::{MIN_ATRP} MIN_ADX::{MIN_ADX} EMA200_SIDE::{EMA200_SIDE} TARGET_PCT::{TARGET_PCT} ")
print(f"pnl_target::{df_results['pnl_target'].sum():.2f}% if target, else sl")
print(f"sum sl_pct::{df_results['sl_pct'].sum():.2f}% no target, always sl")
print(f"""-----------------
sl_pct count::::{len(df_results)}
sl_pct winrate::{get_winrate(df_results, 'sl_pct'):.1f}
sl_pct mean:::::{df_results['sl_pct'].mean():.2f}
sl_pct sum::::::{df_results['sl_pct'].sum():.2f}
""")


# print(f"Win Rate:::::::::{(df_results['sl_pct'] > 0).mean() * 100:.2f}%\n")

print(df_results[['run_id', 'side', 'entry_time', 
                  'entry_price', 'mfe', 'mfe_pct',
                  'sl_price', 'sl_pct', 'pnl_target']])

from pathlib import Path
import sys
csvOut_trades_dir = r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\\"
csvOut_trades_fileName = Path(sys.argv[0]).stem
csvOut_trades_path = f'{csvOut_trades_dir}csvOut_trades__{csvOut_trades_fileName}.csv'
df_results.to_csv(csvOut_trades_path, index=False)
print(f"\nWrote: {csvOut_trades_path}")