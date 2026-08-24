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
    
    # Trigger condition on the same bar
    trigger_mask = (group['atrP'] >= 0.50) & (group['adx'] >= 28.0)
    trigger_bars = group[trigger_mask]
    
    if not trigger_bars.empty:
        # First trigger bar in the run
        entry_idx = trigger_bars.index[0]
        entry_bar = group.loc[entry_idx]
        entry_price = entry_bar['dp_close']
        
        # Remaining bars from entry through run completion
        trade_bars = group.loc[entry_idx:]
        exit_price = trade_bars['dp_close'].iloc[-1]
        
        if side == 'long':
            max_fav_price = trade_bars['dp_close'].max()
            mfe_pct = (max_fav_price - entry_price) / entry_price * 100
            mid_run_pct = (exit_price - entry_price) / entry_price * 100
        else:  # short
            min_fav_price = trade_bars['dp_close'].min()
            mfe_pct = (entry_price - min_fav_price) / entry_price * 100
            mid_run_pct = (entry_price - exit_price) / entry_price * 100
            
        results.append({
            'run_id': run_id,
            'side': side,
            'entry_time': entry_bar['ts_formatted'],
            'exit_time': trade_bars['ts_formatted'].iloc[-1],
            'entry_price': entry_price,
            'exit_price': exit_price,
            'mfe_pct': mfe_pct,
            'mid_run_pct': mid_run_pct
        })

df_results = pd.DataFrame(results)

# Summary performance
print(f"Total Triggered Mid-Run Entries: {len(df_results)}")
print(f"Average Mid-Run Return: {df_results['mid_run_pct'].mean():.2f}%")
print(f"Average MFE: {df_results['mfe_pct'].mean():.2f}%")
print(f"Win Rate: {(df_results['mid_run_pct'] > 0).mean() * 100:.2f}%\n")

print(df_results[['run_id', 'side', 'entry_time', 'mfe_pct', 'mid_run_pct']])