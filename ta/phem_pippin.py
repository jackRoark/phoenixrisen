# https://chatgpt.com/g/g-jbcU3fCMN-algo-trading/c/69c033ce-60d8-832f-9a89-6b7997a7e923
import pandas as pd

# load data
df = pd.read_csv("PHEMEX_PIPPINUSDT.P, 1_f9f78.csv")

# normalize column names
cols = {c.lower(): c for c in df.columns}
close_col = cols["close"]
time_col = cols["time"]
down_col = cols["st down"]
up_col = cols["st up"]

# define run type
df["run_type"] = None
df.loc[df[down_col].notna(), "run_type"] = "down"
df.loc[df[up_col].notna(), "run_type"] = "up"

# build run_id WITHOUT dropping rows first
df["run_id"] = (df["run_type"] != df["run_type"].shift()).cumsum()

# extract runs (only rows that belong to runs)
runs = (
    df[df["run_type"].notna()]
    .groupby("run_id")
    .agg(
        start_time=(time_col, "first"),
        end_time=(time_col, "last"),
        c0=(close_col, "first"),
        c1=(close_col, "last"),
        run_type=("run_type", "first"),
    )
    .reset_index(drop=True)
)

print(runs)
# PnL-consistent delta
runs["pnl_pct"] = (runs["c1"] - runs["c0"]) / runs["c0"] * 100
runs.loc[runs["run_type"] == "down", "pnl_pct"] *= -1

print(runs[["start_time", "end_time", "c0", "c1", "pnl_pct"]])
print("\nTotal PnL (%):", runs["pnl_pct"].sum())

print(f'<0: {(runs["pnl_pct"] < 0).sum()}, >0: {(runs["pnl_pct"] > 0).sum()}, winrate: {(runs["pnl_pct"] > 0).mean():.4f}')