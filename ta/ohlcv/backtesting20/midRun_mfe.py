import pandas as pd

# 1. Load data
csvIn_pg = r"C:\temp\pg.csv"
df_pg = pd.read_csv(csvIn_pg)

# 2. Reconstruct SuperTrend Runs (Identify SuperTrend direction and group runs)
df_pg['side'] = df_pg['st_upTrend'].notna().map({True: 'long', False: 'short'})
df_pg['run_id'] = (df_pg['side'] != df_pg['side'].shift()).cumsum()

# 3. Evaluate Mid-Run Entries
results = []

for run_id, group in df_pg.groupby('run_id'):
    side = group['side'].iloc[0]
    
    # Check trigger condition on the same bar
    trigger_mask = (group['atrP'] >= 0.50) & (group['adx'] >= 28.0)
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
            
        results.append({
            'run_id': run_id,
            'side': side,
            'entry_time': entry_bar['ts_formatted'],
            'entry_price': entry_price,
            'mfe': mfe,
            'mfe_pct': mfe_pct,
            'sl_price': stop_price,
            'sl_pct': sl_pct
        })

df_results = pd.DataFrame(results)

# Summary performance
print(f"Total Triggered Mid-Run Entries::{len(df_results)}")
print(f"Average Mid-Run Return:::::::::::{df_results['sl_pct'].mean():.2f}%")
print(f"Average MFE::::::::::::::::::::::{df_results['mfe'].mean():.2f}%")
print(f"Average MFE::::::::::::::::::::::{df_results['mfe'].mean():.2f}%")
print(f"Win Rate:::::::::::::::::::::::::{(df_results['sl_pct'] > 0).mean() * 100:.2f}%\n")

# print(df_results[['run_id', 'side', 'entry_time',                              'mfe_pct', 'sl_pct']])
print(df_results[['run_id', 'side', 'entry_time', 
                  'entry_price', 'mfe', 'mfe_pct',
                  'sl_price', 'sl_pct']])