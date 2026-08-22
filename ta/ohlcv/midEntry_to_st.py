import pandas as pd
import numpy as np

# ------------------------------------------------------------------
# 1. Load the data
# ------------------------------------------------------------------
df = pd.read_csv(r"c:\temp\pg.csv")

# ------------------------------------------------------------------
# 2. Identify every completed SuperTrend run
#
# Same run definition as counter_3_28.py:
# a run ends immediately before st_direction changes.
# ------------------------------------------------------------------
df["dir_change"] = df["st_direction"] != df["st_direction"].shift(1)
change_idxs = df.index[df["dir_change"]].tolist()

# ------------------------------------------------------------------
# 3. Test one mid-run entry per completed run
#
# Entry:
#   First bar inside the run where:
#       atrP >= 0.50%
#       adx  >= 30
#
# Long:
#   SUCCESS if price reaches +0.50% before st_upTrend is crossed.
#
# Short:
#   SUCCESS if price reaches +0.50% before st_downTrend is crossed.
#
# IMPORTANT:
#   This measures "target before ST stop", NOT final Pine pct.
#
# Intrabar ambiguity:
#   If both the target and ST stop are touched on the same OHLC bar,
#   OHLC data cannot establish which happened first. This script
#   conservatively counts that bar as a FAILURE.
# ------------------------------------------------------------------

trades = []

for k in range(1, len(change_idxs)):
    start = change_idxs[k - 1]
    end = change_idxs[k] - 1

    row = df.loc[start]

    if pd.notna(row["st_upTrend"]) and pd.isna(row["st_downTrend"]):
        direction = "long"
    else:
        direction = "short"

    run = df.loc[start:end]

    qualifying = run[
        (run["atrP"] >= 0.50) &
        (run["adx"] >= 30)
    ]

    if qualifying.empty:
        continue

    # First moment both entry conditions are simultaneously true.
    entry_idx = qualifying.index[0]
    entry = df.loc[entry_idx]

    entry_price = float(entry["dp_close"])
    entry_time = entry["ts_formatted"]

    if direction == "long":
        target_price = entry_price * 1.005
        stop_col = "st_upTrend"

        # Include the entry bar because the stop may already be
        # relevant on that bar, but the target must be reached after
        # entry. Target/stop ordering on the entry candle is ambiguous,
        # so use bars after entry for event ordering.
        future = df.loc[entry_idx + 1:end]

        result = "stopped"
        target_idx = None
        stop_idx = None

        for idx, r in future.iterrows():
            target_hit = pd.notna(r["dp_high"]) and r["dp_high"] >= target_price
            stop_hit = pd.notna(r[stop_col]) and r["dp_low"] <= r[stop_col]

            if target_hit and stop_hit:
                result = "ambiguous_same_bar"
                target_idx = idx
                stop_idx = idx
                break

            if target_hit:
                result = "target"
                target_idx = idx
                break

            if stop_hit:
                result = "stopped"
                stop_idx = idx
                break

    else:
        target_price = entry_price * 0.995
        stop_col = "st_downTrend"

        future = df.loc[entry_idx + 1:end]

        result = "stopped"
        target_idx = None
        stop_idx = None

        for idx, r in future.iterrows():
            target_hit = pd.notna(r["dp_low"]) and r["dp_low"] <= target_price
            stop_hit = pd.notna(r[stop_col]) and r["dp_high"] >= r[stop_col]

            if target_hit and stop_hit:
                result = "ambiguous_same_bar"
                target_idx = idx
                stop_idx = idx
                break

            if target_hit:
                result = "target"
                target_idx = idx
                break

            if stop_hit:
                result = "stopped"
                stop_idx = idx
                break

    trades.append({
        "direction": direction,
        "entry_idx": entry_idx,
        "entry_time": entry_time,
        "entry_price": entry_price,
        "atrP": float(entry["atrP"]),
        "adx": float(entry["adx"]),
        "target_price": target_price,
        "result": result,
        "target_idx": target_idx,
        "stop_idx": stop_idx,
    })

trades_df = pd.DataFrame(trades)

# ------------------------------------------------------------------
# 4. Results
# ------------------------------------------------------------------

n_entries = len(trades_df)
n_success = int((trades_df["result"] == "target").sum())
n_stopped = int((trades_df["result"] == "stopped").sum())
n_ambiguous = int((trades_df["result"] == "ambiguous_same_bar").sum())

print()
print("=" * 70)
print("MID-RUN ENTRY -> +0.50% TARGET vs SUPERTREND STOP")
print("=" * 70)

print(f"Entries             : {n_entries}")
print(f"Reached +0.50%      : {n_success}")
print(f"Stopped first       : {n_stopped}")
print(f"Ambiguous same bar  : {n_ambiguous}")
print(f"Success rate        : {n_success / n_entries:.2%}")

# ------------------------------------------------------------------
# 5. Long / short breakdown
# ------------------------------------------------------------------

for direction in ["long", "short"]:
    d = trades_df[trades_df["direction"] == direction]

    n = len(d)
    s = int((d["result"] == "target").sum())

    print()
    print(direction.upper())
    print(f"Entries             : {n}")
    print(f"Reached +0.50%      : {s}")
    print(f"Success rate        : {s / n:.2%}" if n else "Success rate        : N/A")

# ------------------------------------------------------------------
# 6. Last 3 entries by direction
# ------------------------------------------------------------------

for direction in ["short", "long"]:
    print()
    print("=" * 70)
    print(f"LAST 3 {direction.upper()} ENTRIES")
    print("=" * 70)

    d = trades_df[trades_df["direction"] == direction]

    print(
        d[
            [
                "entry_time",
                "entry_price",
                "atrP",
                "adx",
                "target_price",
                "result",
            ]
        ].tail(3).to_string(index=False)
    )
