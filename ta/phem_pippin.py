# https://chatgpt.com/g/g-jbcU3fCMN-algo-trading/c/69c033ce-60d8-832f-9a89-6b7997a7e923
# https://chatgpt.com/g/g-jbcU3fCMN-algo-trading/c/69c2ef1f-a004-8332-b110-67f80158d26f
# https://chatgpt.com/g/g-jbcU3fCMN-algo-trading/c/69c3ec9c-b308-832b-b32e-7426074925c8
import pandas as pd

df = pd.read_csv("D:/_/gitRepos/phoenixRisen/ta/phem_pippin/PHEMEX_PIPPINUSDT.P, 1_6c012.csv")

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
    )
)
# assign SL from st down/up-----------------------------------------------------
runs["sl"] = runs.apply(
    lambda r: r["sl_down"] if r["run_type"] == "down" else r["sl_up"],
    axis=1
)
# TradingView-style signed (*/-) RR---------------------------------------------
# https://chatgpt.com/g/g-jbcU3fCMN-algo-trading/c/69c2ef1f-a004-8332-b110-67f80158d26f
runs["rr_auto"] = runs.apply(
    lambda r: (r["c1"] - r["c0"]) / abs(r["c0"] - r["sl"]) * (1 if r["run_type"] == "up" else -1),
    axis=1
)
# excursion (price)-------------------------------------------------------------
# (for losers, max high reached by long and min low reached by short)
def excursion(run_id, run_type, rr):
    if rr != 0:
        return None
    run_df = df[df["run_id"] == run_id]
    if run_type == "up":
        return run_df[high_col].max() # highest close during run
    else:
        return run_df[low_col].min()  # lowest close during run
runs["loser_excursion"] = [excursion(idx, row["run_type"], row["rr"]) for idx, row in runs.iterrows()]


# excursion percent offset (like tv long/short tool)----------------------------
def excursion_pct(run_id, run_type, c0, rr):
    if rr != 0:
        return None
    run_df = df[df["run_id"] == run_id]
    if run_type == "up":
        return (run_df[high_col].max() - c0) / c0 * 100
    else:
        return (c0 - run_df[low_col].min()) / c0 * 100
runs["losers_excursion_pct"] = [f"{excursion_pct(idx, row['run_type'], row['c0'], row['rr']):.2f}%" 
                                if row['rr'] == 0 
                                else "n/a" 
                                for idx, row in runs.iterrows()]


# max favorable RR ONLY for losers----------------------------------------------
def max_fav_rr_loser(run_id, run_type, c0, sl, rr):
    if rr != 0:
        return None
    # STRICT to signal rows--Only measure price movement while the trade is 
    # active, not before or after.
    run_df = df[
        (df["run_id"] == run_id) &
        (df["run_type"].notna())
    ]
    risk = abs(c0 - sl)
    if risk == 0:
        return None
    if run_type == "up":
        mfe = run_df[high_col].max() - c0
    else:
        mfe = c0 - run_df[low_col].min()
    return mfe / risk
runs["max_fav_rr_loser"] = [f'{max_fav_rr_loser(idx, row["run_type"], row["c0"], row["sl"], row["rr"]):.2f}rr'
                                if row['rr'] == 0 
                                else "(didn't lose)" 
                                for idx, row in runs.iterrows()]

runs = runs.reset_index(drop=True)

# sides instead of up/down------------------------------------------------------
runs["side"] = runs["run_type"].apply(lambda x: "long" if x == "up" else "short")
# convert time column to desired format-----------------------------------------
runs["start_time"] = pd.to_datetime(runs["start_time"]).dt.strftime("%m-%d %H:%M")
runs["end_time"] = pd.to_datetime(runs["end_time"]).dt.strftime("%m-%d %H:%M")


# select cols to print----------------------------------------------------------
print("csv::", df.columns.tolist())
print("runs::", runs.columns.tolist())
quit()
print(runs[[
    "start_time", "end_time", "c0", "c1", "side", "sl", 
    "rr_auto", "loser_excursion", "losers_excursion_pct", "max_fav_rr_loser",
]])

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
runs.to_csv(savePat0, columns=[
    "start_time", "end_time", "c0", "c1", "side", "sl", 
    "rr", "loser_excursion", "losers_excursion_pct", "max_fav_rr_loser",])

