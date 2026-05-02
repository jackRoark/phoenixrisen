# https://chatgpt.com/g/g-jbcU3fCMN-algo-trading/c/69c033ce-60d8-832f-9a89-6b7997a7e923 phem_pippin.py
# https://chatgpt.com/g/g-jbcU3fCMN-algo-trading/c/69c2ef1f-a004-8332-b110-67f80158d26f
# https://chatgpt.com/g/g-jbcU3fCMN-algo-trading/c/69c3ec9c-b308-832b-b32e-7426074925c8
import pandas as pd
import re
pd.set_option('future.no_silent_downcasting', True)
# thisCsv = "D:/_/gitRepos/phoenixRisen/ta/phem_pippin/" + "PHEMEX_PIPPINUSDT.P, 1_806e9" + ".csv"
thisCsv = "D:/_/gitRepos/phoenixRisen/ta/phem_pippin/" + "PHEMEX_RIVERUSDT.P, 1_92455" + ".csv"
# thisCsv = "D:/_/gitRepos/phoenixRisen/ta/phem_pippin/" + "PHEMEX_CYSUSDT.P, 1_d24cd" + ".csv"
# thisCsv = "D:/_/gitRepos/phoenixRisen/ta/phem_pippin/" + "PHEMEX_BTCUSDT.P, 1_229c8" + ".csv"
# thisCsv = "D:/_/gitRepos/phoenixRisen/ta/phem_pippin/" + "PHEMEX_NOMUSDT.P, 1_4bf8a" + ".csv"
# thisCsv = "D:/_/gitRepos/phoenixRisen/ta/phem_pippin/" + "PHEMEX_AERGOUSDT.P, 1_4bbd7" + ".csv"
# thisCsv = "D:/_/gitRepos/phoenixRisen/ta/phem_pippin/" + "PHEMEX_XVSUSDT.P, 1_f12a9" + ".csv"
# thisCsv = "D:/_/gitRepos/phoenixRisen/ta/phem_pippin/" + "PHEMEX_BROCCOLIF3BUSDT.P, 1_5f18d" + ".csv"
# thisCsv = "D:/_/gitRepos/phoenixRisen/ta/phem_pippin/" + "PHEMEX_CETUSUSDT.P, 1_83358" + ".csv"
# thisCsv = "D:/_/gitRepos/phoenixRisen/ta/phem_pippin/" + "PHEMEX_BARDUSDT.P, 1_bfe7d" + ".csv"
# thisCsv = "D:/_/gitRepos/phoenixRisen/ta/phem_pippin/" + "PHEMEX_COLLECTUSDT.P, 1_5ce87" + ".csv"
# thisCsv = "D:/_/gitRepos/phoenixRisen/ta/phem_pippin/" + "PHEMEX_SIRENUSDT.P, 1_ad3fd" + ".csv"
# thisCsv = "D:/_/gitRepos/phoenixRisen/ta/phem_pippin/" + "PHEMEX_SIRENUSDT.P, 1_09c3e" + ".csv"
coin = thisCsv.split("PHEMEX_")[1].split("USDT")[0]
df = pd.read_csv(thisCsv)#.tail(500)

cols = {c.lower(): c for c in df.columns}
close_col = cols["close"]
high_col  = cols["high"]
low_col   = cols["low"]
time_col  = cols["time"]
down_col  = cols["st down"]
up_col    = cols["st up"]
# print(df.loc[135:165]) ;quit()

# date range to compare with other coins----------------------------------------
# Convert to proper datetime 
# https://grok.com/c/79d31210-577c-493d-a251-0fff2477b06b?rid=3d491667-5659-4f9b-8e4b-0e16f922a3bc
df[time_col] = pd.to_datetime(df[time_col], errors='coerce').dt.tz_convert(None)
start_date = pd.to_datetime('2025-03-27 13:00') # 2025/2027!
end_date   = pd.to_datetime('2027-03-29')       # 2025/2027!
print(f"rows before:: {len(df)}")
df = df[(df[time_col] >= start_date) & (df[time_col] <= end_date)].copy()
print(f"Rows kept:::: {len(df)}")
print("Date range :", df[time_col].min(), "→", df[time_col].max())
print((f"{coin} ") * 27)

# quit()
# classify runs-----------------------------------------------------------------
df["run_type"] = None
df.loc[df[down_col].notna(), "run_type"] = "down"
df.loc[df[up_col].notna()  , "run_type"] = "up"
# build run_id (keep full df)
df["run_id"] = (df["run_type"] != df["run_type"].shift()).cumsum()
# aggregate runs-----sstart, end, c0, c1, sl, atrP, vol5, vol1, adx=------------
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
    .reset_index(drop=True)
)
# assign SL from st down/up-----------------------------------------------------
runs["sl"] = runs.apply(          # first sl
    lambda r: r["sl_down"] if r["run_type"] == "down" else r["sl_up"],
    axis=1)
runs["slLast_price"] = runs.apply( # last sl
    lambda r: r["sl_up_last"] if r["run_type"] == "up" else r["sl_down_last"],
    axis=1)
runs["exit_price"] = runs["c0"].shift(-1)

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
                    runs["c0"]   - runs["run_low"])) / runs["c0"] * 100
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
#region: optimization-----------------------------------------------------------
# runs["e112_price"] = (
#     (runs["c0"] * (1 + runs["rr_mfe"])).where(runs["run_type"] == "up",
#      runs["c0"] * (1 - runs["rr_mfe"]))
# ).where(runs["rr_mfe"] >= 1.12)
# runs["entry_112_price"] = (
#     (runs["c0"] + 1.12 * runs["risk"]).where(runs["run_type"] == "up",
#      runs["c0"] - 1.12 * runs["risk"])
# )
#endregion
#region: early exits------------------------------------------------------------
targets = [0.8, 1.12, 6, 8, 10, 12, 14, 16, 18, 100]
for r in targets:
    
    suffix = str(r).replace('.', 'p')
    
    # TP price at rR
    runs[f"tp_{suffix}_price"] = (
        (runs["c0"] + r * runs["risk"]).where(runs["run_type"] == "up",
         runs["c0"] - r * runs["risk"]
        )
    )
    # PnL with TP at rR
    runs[f"pnl_{suffix}"] = runs["rr_auto"].where(runs["rr_mfe"] < r,
        r
    )
# breakevens--------------------------
# BEs = [0.30, 0.40, 0.50, .6, .7, .8]
# BEs = [0.25, 0.30, 0.35, 0.40, 0.44, 0.48]
BEs = [0.25, 0.30, 0.44, 0.48, 0.50]
# BEs = [0.50]
for r in BEs:
    suffix = str(r).replace('.', '')
    # TP price at rR
    runs[f"tp_be{suffix}_price"] = (
        (runs["c0"] + r * runs["risk"]).where(runs["run_type"] == "up",
         runs["c0"] - r * runs["risk"])
    )
    # PnL (rr) when BE rrs used
    runs[f'rr_useBE_{suffix}'] = runs["rr_auto"].where(
        ~((runs["rr_auto"] < 0) & (runs["rr_mfe"] >= r)),  # when this, then 0
        0
)
   
# ----------------------------------
# runs["tp_0p5_price"] = (
#     (runs["c0"] + 0.5 * runs["risk"]).where(runs["run_type"] == "up",
#      runs["c0"] - 0.5 * runs["risk"]
#     )
# )
                     
runs[f'rr_useBE_{suffix}'] = runs["rr_auto"].where(
    ~((runs["rr_auto"] < 0) & (runs["rr_mfe"] >= r)),  # when this, then 0
    0
)
#endregion

# percent offset, like in tv Long/Short Position tool---------------------------
# long: (c1 - c0) / c0; short: (c0 - c1) / c0
runs["c1_pct"]     = ((runs["c1"] - runs["c0"]).where(runs["run_type"] == "up",
                       runs["c0"] - runs["c1"])) / runs["c0"] * 100
runs["sl_pct"]     = ((runs["c0"] - runs["sl"]).where(runs["run_type"] == "up",
                       runs["sl"] - runs["c0"])) / runs["c0"] * 100
runs["slLast_pct"] = ((runs["slLast_price"] - runs["c0"]).where(runs["run_type"] == "up",
                       runs["c0"]           - runs["slLast_price"])) / runs["c0"] * 100
runs["exit_price"] = runs["c0"].shift(-1) # the close of the following bar (right after end of run)
runs["exit_pct"]     = ((runs["exit_price"] - runs["c0"]).where(runs["run_type"] == "up",
                         runs["c0"]         - runs["exit_price"])) / runs["c0"] * 100
# with BE of 0.50
# https://chatgpt.com/g/g-jbcU3fCMN-algo-trading/c/69c2ef1f-a004-8332-b110-67f80158d26f
runs["c1_pct_wBE"] = runs["c1_pct"].where(runs["rr_useBE_048"] != 0, 
                     0)

runs["delta_time"] = (runs["end_time"] - runs["start_time"]).dt.total_seconds() / 60



#region: sides instead of up/down-----------------------------------------------
runs["side"] = runs["run_type"].apply(lambda x: "long" if x == "up" else "short")
# convert time column to desired format-----------------------------------------
runs["start_time"] = pd.to_datetime(runs["start_time"]).dt.strftime("%m-%d %H:%M")
runs["end_time"]   = pd.to_datetime(runs["end_time"]).dt.strftime("%m-%d %H:%M")
runs["timeStart"]  = runs["start_time"].str[-5:]

#endregion

# select cols to print==================================================================================================
# print("csv::", df.columns.tolist())
# print("runs::", runs.columns.tolist())
columnsTheseOnly = ['start_time', 'end_time', 'timeStart', 
                    'c0',  'c1', 'c1_pct', #
                    'slLast_price', 'slLast_pct',
                    'exit_price', 'exit_pct',
                    'mfe_price', 'mfe_pct', 
                    'atrP', 'vol5', 'vol1', 'adx',
                      ]
columnsTheseOnly = [
                    'exit_pct', 'delta_time',
                    'atrP', 'vol5', 'vol1', 'adx',
                      ]


# formatting output-------------------------------------------------------------

# date shorten 03-22 09:27
dateStart = str(runs["start_time"].iloc[0]).replace(" ", "_") # first the space
dateStart = re.sub(r"[^0-9_]", "", dateStart) # then the hyphen and colon
dateEnd   = str(runs["end_time"].iloc[-1]).replace(" ", "_")
dateEnd   = re.sub(r"[^0-9_]", "", dateEnd) 

# decimal places
runs[['rr_auto', 'atrP']] = runs[[
      'rr_auto', 'atrP']].round(2)
runs[['c1_pct', 'mfe_pct', 'sl_pct', 'slLast_pct', 'c1_pct_wBE']] = runs[[
      'c1_pct', 'mfe_pct', 'sl_pct', 'slLast_pct', 'c1_pct_wBE']].round(4)
runs[['slLast_price', ]] = runs[[
      'slLast_price', ]].round(6)
# https://www.meta.ai/prompt/e0309ad7-b6bf-4f18-803d-11916938d3cc
runs[['vol5', 'adx']] = runs[[
      'vol5', 'adx']].round(0).astype("Int64")#.astype(object).fillna('NA')

# test output
# print(runs.loc[:, columnsTheseOnly].head(17))
# print(runs.loc[:, columnsTheseOnly].iloc[:17])
# print(runs.loc[:17, columnsTheseOnly]) 
# print(runs.loc[135:136, columnsTheseOnly]) # from 15 on

# csv---------------------------------------------------------------------------
from time import time
savePath = rf'D:\_\gitRepos\phoenixRisen\ta\phem_pippin\phem_pippin_{coin}_{dateStart}__{dateEnd}_{time()}.csv'
# savePath = rf'D:\_\gitRepos\phoenixRisen\ta\phem_pippin\{time()}.csv'
runs.to_csv(savePath, columns=columnsTheseOnly)
# runs.to_csv(savePath)
print(f'csv wrritten: {savePath}')
