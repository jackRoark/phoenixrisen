# from ta\phem_pippin.py
import pandas as pd
from pathlib import Path
from tabulate import tabulate
tabulate_list_rows = []

dir = Path(r"D:/_/gitRepos/phoenixRisen/ta/phem_pippin/")
csvFullPaths = list(dir.glob("PHEMEX_*.csv"))
# print('# of PHEMEX_*.csv::', len(csvFullPaths))
# date range to better compare with other coins----------------------------------------
croppedDate_start = pd.to_datetime('2025-03-27 23:59:59') # 25/27!
croppedDate_end   = pd.to_datetime('2027-03-30 00:00:00') # 25/27!
print(f'from::{croppedDate_start} to::{croppedDate_end}')

### for csvPath in csvFullPaths:
###     coin = csvPath.name.split("PHEMEX_")[1].split("USDT")[0]
###     df = pd.read_csv(csvPath, parse_dates=['time'])#.tail(500)
###     # print(df['time'].dt.date.min(), df['time'].dt.date.max(), coin) # 2026-04-04 
###     print(df['time'].min(), df['time'].max(), coin)                  # 2026-04-04 12:54:00+00:00
###     # print(df['time'].dt.time.min(), df['time'].dt.time.max(), coin) # 23:59:00
### # quit()  
for csvPath in csvFullPaths:
    coin = csvPath.name.split("PHEMEX_")[1].split("USDT")[0]
    df = pd.read_csv(csvPath)#.tail(500)

    cols = {c.lower(): c for c in df.columns}
    close_col = cols["close"]
    high_col  = cols["high"]
    low_col   = cols["low"]
    time_col  = cols["time"]
    down_col  = cols["st down"]
    up_col    = cols["st up"]

    # Convert to proper datetime 
    # https://grok.com/c/79d31210-577c-493d-a251-0fff2477b06b?rid=3d491667-5659-4f9b-8e4b-0e16f922a3bc
    df[time_col] = pd.to_datetime(df[time_col], errors='coerce').dt.tz_convert(None)
    croppedRows_before = len(df)
    df = df[(df[time_col] >= croppedDate_start) & (df[time_col] <= croppedDate_end)].copy()
    croppedRows_after = len(df)
    # classify runs-----------------------------------------------------------------
    df["run_type"] = None
    df.loc[df[down_col].notna(), "run_type"] = "down"
    df.loc[df[up_col].notna()  , "run_type"] = "up"
    # build run_id (keep full df)
    df["run_id"] = (df["run_type"] != df["run_type"].shift()).cumsum()
    # aggregate runs----------------------------------------------------------------
    runs = (
        df[df["run_type"].notna()]
        .groupby("run_id")
        .agg(
            start_time=(time_col, "first"),
            end_time=(time_col, "last"),
            
            c0 = (close_col, "first"),
            c1 = (close_col, "last" ), # !! no!, too early!
            
            run_type=("run_type", "first"),
            sl_down      = (down_col, "first"),
            sl_up        = (up_col  , "first"),
            sl_down_last = (down_col, "last"),
            sl_up_last   = (up_col  , "last"),

            atrP=('ATR%', 'first'),
            vol5=('voldUSD_5bar', 'first'),
            vol1=('volUSD_1bar', 'first'),
            adx=('adx', 'first'),
        )
    )
    # assign SL from st down/up-----------------------------------------------------
    runs["sl"] = runs.apply(
        lambda r: r["sl_down"] if r["run_type"] == "down" else r["sl_up"],
        axis=1)
    runs["slLast_price"] = runs.apply(
        lambda r: r["sl_up_last"] if r["run_type"] == "up" else r["sl_down_last"],
        axis=1)
    # TradingView-style signed (*/-) RR---------------------------------------------
    # https://chatgpt.com/g/g-jbcU3fCMN-algo-trading/c/69c2ef1f-a004-8332-b110-67f80158d26f# define risk (the rr denominator) to use in rr for auto, mfe, mae--------------
    # since: reward/risk = |tp - entry| / |entry - sl| (tv style)
    # iow: rr = lambda r: (r["c1"] - r["c0"]) / abs(r["c0"] - r["sl"]) * (1 if r["run_type"] == "up" else -1)
    runs["risk"] = abs(runs["c0"] - runs["sl"])
    # rr for strat without modifications (order_close is always the exit)-----------
    runs["rr_auto"] = ((runs["c1"] - runs["c0"]).where(runs["run_type"] == "up",
                        runs["c0"] - runs["c1"])) / runs["risk"]
    # precompute extrema once and merge into runs, to use in mfe, mae---------------
    extrema = (
        df[df["run_type"].notna()]
        .groupby("run_id")
        .agg(
            run_high=(high_col, "max"),
            run_low =( low_col, "min")
        )
    )
    runs = runs.merge(extrema, left_index=True, right_index=True)
    # mfe/mfa price according to side-----------------------------------------------
    runs["mfe_price"] = runs["run_high"].where(runs["run_type"] == "up", 
                        runs["run_low"])
    runs["mae_price"] = runs["run_low"].where(runs["run_type"] == "up", 
                        runs["run_high"])
    # mfe/mfa percent offset, like in tv Long/Short Position tool-------------------
    #  long: (c1 - c0) / c0; short: (c0 - c1) / c0
    runs["mfe_pct"] = ((runs["run_high"] - runs["c0"]).where(runs["run_type"] == "up",
                        runs["c0"]   - runs["run_low"])) / runs["c0"]
    runs["mae_pct"] = ((runs["c0"]   - runs["run_low"]).where(runs["run_type"] == "up",
                        runs["run_high"] - runs["c0"])) / runs["c0"]
    # mfe/mfa rr--------------------------------------------------------------------
    runs["rr_mfe"] = runs.apply(
        lambda r: ((r["run_high"] - r["c0"])  / r["risk"] if r["run_type"] == "up" else 
                (r["c0"]   - r["run_low"]) / r["risk"]), axis=1
    )
    runs["rr_mae"] = runs.apply(
        lambda r: ((r["c0"]   - r["run_low"]) / r["risk"] if r["run_type"] == "up" else 
                (r["run_high"] - r["c0"])  / r["risk"]), axis=1
    )

    # optimization$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
    #region: read again later
    # runs["e112_price"] = (
    #     (runs["c0"] * (1 + runs["rr_mfe"])).where(runs["run_type"] == "up",
    #      runs["c0"] * (1 - runs["rr_mfe"]))
    # ).where(runs["rr_mfe"] >= 1.12)
    # runs["entry_112_price"] = (
    #     (runs["c0"] + 1.12 * runs["risk"]).where(runs["run_type"] == "up",
    #      runs["c0"] - 1.12 * runs["risk"])
    # )
    #endregion
    # early exits--------------------------
    targets = [1.12, 1.7]
    for r in targets:
        suffix = str(r).replace('.', '')
        # TP price at rR
        runs[f"tp_{suffix}_price"] = (
            (runs["c0"] + r * runs["risk"]).where(runs["run_type"] == "up",
             runs["c0"] - r * runs["risk"]
            )
        )
        # PnL with TP at rR
        runs[f"sum\nrr_{suffix}"] = runs["rr_auto"].where(runs["rr_mfe"] < r,
            r
        )
    # breakevens--------------------------
    # BEs = [0.30, 0.40, 0.50, .6, .7, .8]
    # BEs = [0.25, 0.30, 0.35, 0.40, 0.44, 0.48]
    BEs = [0.25, 0.50] # 0.36, 0.48, 
    # BEs = [0.50]
    for r in BEs:
        suffix = str(r).replace('.', '')
        # TP price at rR
        runs[f"tp_be{suffix}_price"] = (
            (runs["c0"] + r * runs["risk"]).where(runs["run_type"] == "up",
            runs["c0"] - r * runs["risk"])
        )
        # PnL (rr) when BE rrs used
        runs[f'sum\nrr_useBE_{suffix}'] = runs["rr_auto"].where(
            ~((runs["rr_auto"] < 0) & (runs["rr_mfe"] >= r)),  # when this, then 0
            0
    )
    # c1 percent offset, like in tv Long/Short Position tool------------------------
    #  long: (c1 - c0) / c0; short: (c0 - c1) / c0
    runs["c1_pct"] = ((runs["c1"] - runs["c0"]).where(runs["run_type"] == "up",
                       runs["c0"] - runs["c1"])) / runs["c0"] * 100
    runs["sl_pct"] = ((runs["c0"] - runs["sl"]).where(runs["run_type"] == "up",
                       runs["sl"] - runs["c0"])) / runs["c0"] * 100
    runs["slLast_pct"] = ((runs["slLast_price"] - runs["c0"]).where(runs["run_type"] == "up",
                           runs["c0"]           - runs["slLast_price"])) / runs["c0"] * 100
    runs["exit_price"] = runs["c0"].shift(-1) # the close of the following bar (right after end of run)
    runs["exit_pct"] = ((runs["exit_price"] - runs["c0"]).where(runs["run_type"] == "up",
                         runs["c0"]         - runs["exit_price"])) / runs["c0"] * 100



    runs["c1_pct_wBE"] = runs["c1_pct"].where(runs["sum\nrr_useBE_05"] != 0, 
                        0)
    
    tabulate_dict_row = {}
    tabulate_dict_row["coin"    ] =  coin
    # tabulate_dict_row["lines"   ] =  croppedRows_before
    # tabulate_dict_row["cropped" ] =  croppedRows_after
    
    for r in targets:
        suffix = str(r).replace('.', '')
        col = f"sum\nrr_{suffix}"
        # tabulate_dict_row[col] =  runs[col].sum()
        
    # tabulate_dict_row["rr_auto"] =  runs["rr_auto"].sum()
    
    for r in BEs:
        suffix = str(r).replace('.', '')
        col = f"sum\nrr_useBE_{suffix}"
        # tabulate_dict_row[col] =  runs[col].sum()
    
    tabulate_dict_row["$$$$$$$sum\nc1_pct"]       =  runs["c1_pct"].sum()
    tabulate_dict_row["$$$$$$$sum\nslLast_pct" ]  =  runs["slLast_pct"].sum()
    tabulate_dict_row["$$$$$$$sum\nc1_pct w/BE" ] =  runs["c1_pct_wBE"].sum()
    
    # length of time (bars) of each run
    runs["delta_time"] = (runs["end_time"] - runs["start_time"]).dt.total_seconds() / 60
    
    # Calculate the mean of these columns------------------------------------avg
    colsToAvg = ["c1_pct", "slLast_pct", "atrP", "vol5", "vol1", "adx", "delta_time"] # "c1_pct", "rr_auto", 
    for col in colsToAvg:
        avg_value = runs[col].mean()
        label = f"avg\n{col}"
        tabulate_dict_row[label] = avg_value
        
    # NEW: Add max and min for these columns-----------------------------max/min
    colsToMaxMin = ["c1_pct", "slLast_pct", "atrP","adx"] # , "vol5", "vol1", 
    for col in colsToMaxMin:
        max_value = runs[col].max()
        min_value = runs[col].min()
        label_max = f"max\n{col}"
        label_min = f"min\n{col}"
        tabulate_dict_row[label_max] = max_value
        tabulate_dict_row[label_min] = min_value
    
    tabulate_list_rows.append(tabulate_dict_row)
    
    top_20_vals = runs["exit_pct"].drop_duplicates().nlargest(20)
    print(coin, top_20_vals.min(), top_20_vals.max())
quit()
# Print the keys of the first dictionary in the list to see them and copy-paste
# print(tabulate_list_rows[0].keys()); quit()
# customiizse order
keys_ordered = ['coin', '$$$$$$$sum\nc1_pct', '$$$$$$$sum\nslLast_pct', # '$$$$$$$sum\nc1_pct w/BE', 
                'max\nc1_pct'    , 'avg\nc1_pct'    , 'min\nc1_pct', 
                'max\nslLast_pct', 'avg\nslLast_pct', 'min\nslLast_pct', 
                'max\natrP', 'avg\natrP', 'min\natrP', 
                'max\nadx' , 'avg\nadx' , 'min\nadx',
                'avg\nvol5', 'avg\nvol1', 'avg\ndelta_time',
                ]
# build a new dict for each row, using new key order
ordered_rows = [{k: row[k] for k in keys_ordered} for row in tabulate_list_rows]
print(tabulate(ordered_rows, headers="keys", tablefmt="pipe"))

