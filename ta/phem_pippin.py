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

runs = runs.reset_index(drop=True)

# sides instead of up/down------------------------------------------------------
runs["side"] = runs["run_type"].apply(lambda x: "long" if x == "up" else "short")
# convert time column to desired format-----------------------------------------
runs["start_time"] = pd.to_datetime(runs["start_time"]).dt.strftime("%m-%d %H:%M")
runs["end_time"]   = pd.to_datetime(runs["end_time"]).dt.strftime("%m-%d %H:%M")
runs["timeStart"]  = runs["start_time"].str[-5:]
# select cols to print----------------------------------------------------------
print("csv::", df.columns.tolist())
print("runs::", runs.columns.tolist())
# print(runs.head())
print(runs)
# print("\nTotal PnL (%):", ((runs["c1"] - runs["c0"]) / runs["c0"] * 100).sum())
# print(f'<0: {(runs["c1"] < runs["c0"]).sum()}, >0: {(runs["c1"] > runs["c0"]).sum()}, winrate: {(runs["c1"] > runs["c0"]).mean():.4f}')

# csv---------------------------------------------------------------------------
import re
# 03-22 09:27
dateStart = str(runs["start_time"].iloc[0]).replace(" ", "_") # first the space
dateStart = re.sub(r"[^0-9_]", "", dateStart) # then the hyphen and colon
dateEnd = str(runs["end_time"].iloc[-1]).replace(" ", "_")
dateEnd = re.sub(r"[^0-9_]", "", dateEnd) 
savePath = f'D:/_/gitRepos/phoenixRisen/ta/phem_pippin/phem_pippin_{dateStart}__{dateEnd}.csv'
runs.to_csv(savePath, columns=[
    "start_time", "end_time", "timeStart", 
    "c0", "c1", "side", "sl", "rr_auto", 
    "mfe_price", "mae_price", "mfe_pct", "mae_pct",
    "rr_mfe", "rr_mae",

    "atrP", "vol5", "vol1", "adx"
    ])

