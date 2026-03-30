# https://chatgpt.com/g/g-jbcU3fCMN-algo-trading/c/69c033ce-60d8-832f-9a89-6b7997a7e923
# https://chatgpt.com/g/g-jbcU3fCMN-algo-trading/c/69c2ef1f-a004-8332-b110-67f80158d26f
# https://chatgpt.com/g/g-jbcU3fCMN-algo-trading/c/69c3ec9c-b308-832b-b32e-7426074925c8
import pandas as pd

df = pd.read_csv("D:/_/gitRepos/phoenixRisen/ta/phem_pippin/PHEMEX_PIPPINUSDT.P, 1_aaea1.csv")

cols = {c.lower(): c for c in df.columns}
close_col = cols["close"]
high_col  = cols["high"]
low_col   = cols["low"]
time_col  = cols["time"]
down_col  = cols["st down"]
up_col    = cols["st up"]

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
        c0=(close_col, "first"),
        c1=(close_col, "last"),
        run_type=("run_type", "first"),
        sl_down=(down_col, "first"),
        sl_up=(up_col, "first"),
        
        atrP=('ATR%', 'first'),
        vol5=('voldUSD_5bar', 'first'),
        vol1=('volUSD_1bar', 'first'),
        adx=('adx', 'first'),
        )
)
# assign SL from st down/up-----------------------------------------------------
runs["sl"] = runs.apply(
    lambda r: r["sl_down"] if r["run_type"] == "down" else r["sl_up"],
    axis=1
)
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
# runs["e112_price"] = (
#     (runs["c0"] * (1 + runs["rr_mfe"])).where(runs["run_type"] == "up",
#      runs["c0"] * (1 - runs["rr_mfe"]))
# ).where(runs["rr_mfe"] >= 1.12)
# runs["entry_112_price"] = (
#     (runs["c0"] + 1.12 * runs["risk"]).where(runs["run_type"] == "up",
#      runs["c0"] - 1.12 * runs["risk"])
# )

# early exits--------------------------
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
BEs = [0.25, 0.44, 0.48]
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


runs = runs.reset_index(drop=True)

#region: sides instead of up/down-----------------------------------------------
runs["side"] = runs["run_type"].apply(lambda x: "long" if x == "up" else "short")
# convert time column to desired format-----------------------------------------
runs["start_time"] = pd.to_datetime(runs["start_time"]).dt.strftime("%m-%d %H:%M")
runs["end_time"]   = pd.to_datetime(runs["end_time"]).dt.strftime("%m-%d %H:%M")
runs["timeStart"]  = runs["start_time"].str[-5:]

#endregion

# select cols to print==================================================================================================
# print("csv::", df.columns.tolist())
print("runs::", runs.columns.tolist())
# print(runs.head(30)[[    "start_time", "end_time", "timeStart", 
#     "c0", "c1", "side", "sl", "rr_auto", 
#     "mfe_price", "mae_price", "mfe_pct",
#     "rr_mfe", "rr_mae",
#     "e112_price"
#    ]])
print(runs.loc[4:23, ['start_time', 'end_time', 'timeStart', 'c0', 'c1', 
                      'sl', 
                    #   'risk',
                       'rr_auto', 
                      'mfe_price',  'rr_mfe',  "mae_price",
                    #   'tp_0p8_price', 'pnl_0p8', 'tp_1p12_price', 
                    #   'pnl_1p12', 'tp_6_price', 'pnl_6', 'tp_8_price', 'pnl_8', 
                    #   'tp_10_price', 'pnl_10', 'tp_12_price', 'pnl_12', 
                    #   'tp_be0p3_price', 'rr_useBE_0p3', 'tp_be0p4_price', 'rr_useBE_0p4', 
                    #   'tp_be0p5_price', 'rr_useBE_0p5', 
                    'tp_be025_price', 'rr_useBE_025',
                    #   'tp_be0p6_price', 'rr_useBE_0p6', 'tp_be0p7_price', 'rr_useBE_0p7', 'tp_be0p8_price', 'rr_useBE_0p8'
                      ]])

for r in targets:
    col = f"pnl_{str(r).replace('.', 'p')}"
    print(col, runs[col].sum())
for r in BEs:
    col = f"rr_useBE_{str(r).replace('.', '')}"
    print(col, runs[col].sum())
print("rr_auto::", runs["rr_auto"].sum())   # original strategy
# print(runs)
# print("\nTotal PnL (%):", ((runs["c1"] - runs["c0"]) / runs["c0"] * 100).sum())
# print(f'<0: {(runs["c1"] < runs["c0"]).sum()}, >0: {(runs["c1"] > runs["c0"]).sum()}, winrate: {(runs["c1"] > runs["c0"]).mean():.4f}')

# csv---------------------------------------------------------------------------
import re
# 03-22 09:27
dateStart = str(runs["start_time"].iloc[0]).replace(" ", "_") # first the space
dateStart = re.sub(r"[^0-9_]", "", dateStart) # then the hyphen and colon
dateEnd = str(runs["end_time"].iloc[-1]).replace(" ", "_")
dateEnd = re.sub(r"[^0-9_]", "", dateEnd) 
savePath = f'D:/_/gitRepos/phoenixRisen/ta/phem_pippin/phem_pippin_{dateStart}__{dateEnd}_260329_183503.csv'
# runs.to_csv(savePath, columns=[
#     "start_time", "end_time", "timeStart", 
#     "c0", "c1", "side", "sl", "rr_auto", 
#     "mfe_price", "mae_price", "mfe_pct", "mae_pct",
#     "rr_mfe", "rr_mae",

#     "atrP", "vol5", "vol1", "adx"
#     ])
runs.to_csv(savePath, columns=[
'start_time', 'end_time', 'timeStart', 'c0', 'c1', 
                      'sl', 
                    #   'risk',
                       'rr_auto', 
                      'mfe_price', 'mfe_pct',  'rr_mfe', 
'tp_be025_price', 'rr_useBE_025',
    ])
# runs.to_csv(savePath)
print(f'csv wrritten: {savePath}')
