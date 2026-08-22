from __future__ import annotations
import pandas as pd

REQUIRED_COLUMNS = (
    "st_upTrend", "st_downTrend", "dp_close", "ts_formatted",
    "atrP", "adx", "ema200",
)

def build_run_dataset(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Build reusable SuperTrend runs and their constituent bars."""
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    up = df["st_upTrend"].notna()
    down = df["st_downTrend"].notna()
    if (up & down).any() or (~up & ~down).any():
        raise ValueError("Each bar must have exactly one populated SuperTrend column.")

    work = df.copy()
    direction = pd.Series("short", index=work.index, dtype="object")
    direction.loc[up] = "long"

    flip = direction.ne(direction.shift(1))
    flip.iloc[0] = True

    work.insert(0, "run_id", flip.cumsum().astype(int))
    work.insert(1, "direction", direction)
    work.insert(2, "bar_idx", work.index)

    work["ema_side"] = "below"
    work.loc[work["dp_close"] > work["ema200"], "ema_side"] = "above"
    work.loc[work["dp_close"] == work["ema200"], "ema_side"] = "equal"
    work["dist_ema_pct"] = (
        (work["dp_close"] - work["ema200"]) / work["ema200"] * 100.0
    )

    rows = []
    for rid, g in work.groupby("run_id", sort=True):
        first, last = g.iloc[0], g.iloc[-1]
        rows.append({
            "run_id": int(rid),
            "direction": first["direction"],
            "start_idx": int(first["bar_idx"]),
            "end_idx": int(last["bar_idx"]),
            "start_time": first["ts_formatted"],
            "end_time": last["ts_formatted"],
            "default_entry_idx": int(first["bar_idx"]),
            "default_entry_time": first["ts_formatted"],
            "default_entry_price": float(first["dp_close"]),
        })

    return pd.DataFrame(rows)

if __name__ == "__main__":
    PG_CSV = r"C:\temp\pg.csv"
    RUNS_OUT = r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\runs.csv"

    df = pd.read_csv(PG_CSV)

    runs = build_run_dataset(df)

    runs.to_csv(RUNS_OUT, index=False)

    print(f"Source bars: {len(df):,}")
    print(f"Runs: {len(runs):,}")
    print(f"Output: {RUNS_OUT}")