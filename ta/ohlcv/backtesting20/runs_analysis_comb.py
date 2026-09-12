# https://chat.deepseek.com/a/chat/s/c3b53ba2-08cd-4afd-9ef8-289b1505d406
import pandas as pd

# ==========================================
# INPUT VALUES (set what you want to test)
# ==========================================
coin     = "PUMP"
MIN_ATRP = 0.177
MAX_ATRP = 0.678
MIN_ADX  = 34
MAX_ADX  = 44

thisFile   = __file__.split("\\")[-1].replace(".py", "")
csvIn_runs = fr"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\runs_{coin}.csv"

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
        'MIN_ADX':  min_adx,
        'MAX_ADX':  max_adx,
        'count':    len(d),
        'winrate':  get_winrate(d),
        'min':      d['pct'].min(),
        'max':      d['pct'].max(),
        'mean':     d['pct'].mean(),
        'sum':      d['pct'].sum(),
    })

df_results = pd.DataFrame(rows)
print(df_results.to_string(index=False))