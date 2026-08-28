from pathlib import Path
import sys
import pandas as pd

# 1. Load data
csvIn_pg = r"C:\temp\pg.csv"
csvIn_runs = r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\runs.csv"
df_pg = pd.read_csv(csvIn_pg)
df_runs = pd.read_csv(csvIn_runs)

# Add run_id column if it exists as the DataFrame index
if "run_id" not in df_runs.columns:
    df_runs = df_runs.reset_index().rename(columns={"index": "run_id"})

EMA200_SIDE = None  # "above", "below", or None
EMA200_DISTP = None  # Minimum distance % from EMA200 (or None), ex: 1.0
SIDE = None  # "long", "short", or None
TARGET_PCT = 0.50

# 2. Convert timestamps and sort for merge_asof
df_pg["ts_formatted"] = pd.to_datetime(df_pg["ts_formatted"])
df_runs["time_start"] = pd.to_datetime(df_runs["time_start"])

df_pg = df_pg.sort_values("ts_formatted")
df_runs = df_runs.sort_values("time_start")

# 3. Merge run properties onto pg.csv based on active time_start
df_pg = pd.merge_asof(
    df_pg,
    df_runs[
        [
            "time_start",
            "run_id",
            "side",
            "start_ema200_side",
            "start_ema200_distP",
        ]
    ],
    left_on="ts_formatted",
    right_on="time_start",
    direction="backward",
)

# Drop any leading rows prior to the first run in runs.csv
df_pg = df_pg.dropna(subset=["run_id"])
df_pg["run_id"] = df_pg["run_id"].astype(int)

# Pre-group runs once for fast iteration across grid combinations
pregrouped_runs = [
    (run_id, group) for run_id, group in df_pg.groupby("run_id")
]

# Helper function to calculate win rate percentage
def get_winrate(df, colName):
    valid = df.dropna(subset=[colName])
    return (
        (valid[colName] > 0).sum() / len(valid) * 100 if len(valid) > 0 else 0.0
    )


# Parameter Grid
atrP_vals = [round(0.05 * i, 2) for i in range(2, 21)]
adx_vals = list(range(18, 41, 2))

grid_summary = []

# 4. Grid Search Optimization
for min_atrp in atrP_vals:
    for min_adx in adx_vals:
        print(f"Testing atrP: {min_atrp}, adx: {min_adx}")

        results = []

        for run_id, group in pregrouped_runs:
            side = group["side"].iloc[0]

            # Build bar-level trigger mask dynamically
            trigger_mask = pd.Series(True, index=group.index)

            if min_atrp is not None:
                trigger_mask &= group["atrP"] >= min_atrp
            if min_adx is not None:
                trigger_mask &= group["adx"] >= min_adx
            if EMA200_SIDE is not None:
                trigger_mask &= group["start_ema200_side"] == EMA200_SIDE
            if EMA200_DISTP is not None:
                trigger_mask &= group["start_ema200_distP"] >= EMA200_DISTP
            if SIDE is not None:
                trigger_mask &= group["side"] == SIDE

            trigger_bars = group[trigger_mask]

            if not trigger_bars.empty:
                entry_idx = trigger_bars.index[0]
                entry_bar = group.loc[entry_idx]
                entry_price = entry_bar["dp_close"]

                # Last bar of the run right before SuperTrend switches
                last_bar = group.iloc[-1]

                if side == "long":
                    stop_price = last_bar["st_upTrend"]
                    max_fav_price = group.loc[entry_idx:, "dp_close"].max()
                    mfe_pct = (max_fav_price - entry_price) / entry_price * 100
                    sl_pct = (stop_price - entry_price) / entry_price * 100
                    mfe = max_fav_price
                else:  # short
                    stop_price = last_bar["st_downTrend"]
                    min_fav_price = group.loc[entry_idx:, "dp_close"].min()
                    mfe_pct = (entry_price - min_fav_price) / entry_price * 100
                    sl_pct = (entry_price - stop_price) / entry_price * 100
                    mfe = min_fav_price

                pnl_target = TARGET_PCT if mfe_pct >= TARGET_PCT else sl_pct

                results.append(
                    {
                        "run_id": run_id,
                        "side": side,
                        "entry_time": entry_bar["ts_formatted"],
                        "entry_price": entry_price,
                        "mfe": mfe,
                        "mfe_pct": mfe_pct,
                        "sl_price": stop_price,
                        "sl_pct": sl_pct,
                        "pnl_target": pnl_target,
                    }
                )

        df_results = pd.DataFrame(results)

        # Aggregate performance row for this combination
        if not df_results.empty:
            grid_summary.append(
                {
                    "min_atrp": min_atrp,
                    "min_adx": min_adx,
                    "trades_count": len(df_results),
                    "winrate_pct": round(
                        get_winrate(df_results, "sl_pct"), 2
                    ),
                    "pnl_target_sum": round(
                        df_results["pnl_target"].sum(), 2
                    ),
                    "sl_pct_sum": round(df_results["sl_pct"].sum(), 2),
                    "sl_pct_mean": round(df_results["sl_pct"].mean(), 2),
                    "mfe_pct_mean": round(df_results["mfe_pct"].mean(), 2),
                    "mfe_pct_max": round(df_results["mfe_pct"].max(), 2),
                }
            )
        else:
            grid_summary.append(
                {
                    "min_atrp": min_atrp,
                    "min_adx": min_adx,
                    "trades_count": 0,
                    "winrate_pct": 0.0,
                    "pnl_target_sum": 0.0,
                    "sl_pct_sum": 0.0,
                    "sl_pct_mean": 0.0,
                    "mfe_pct_mean": 0.0,
                    "mfe_pct_max": 0.0,
                }
            )

df_grid = pd.DataFrame(grid_summary)

# Display top 10 parameter sets by Target PnL
print("\n=== TOP 10 PARAMETER COMBINATIONS BY PNL TARGET ===")
print(
    df_grid.sort_values(by="pnl_target_sum", ascending=False)
    .head(10)
    .to_string(index=False)
)

# 5. Export Grid Summary to CSV
csvOut_trades_dir = r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\\"
csvOut_trades_fileName = Path(sys.argv[0]).stem
csvOut_grid_path = (
    f"{csvOut_trades_dir}csvOut_grid__{csvOut_trades_fileName}.csv"
)
df_grid.to_csv(csvOut_grid_path, index=False)
print(f"\nWrote Grid Summary: {csvOut_grid_path}")