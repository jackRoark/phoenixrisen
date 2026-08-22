from __future__ import annotations

import numpy as np
import pandas as pd


REQUIRED_COLUMNS = (
    "st_upTrend",
    "st_downTrend",
    "dp_close",
    "ts_formatted",
    "atrP",
    "pct",
    "adx",
    "ema200",
)


def build_run_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """Build the reusable run-level dataset from pg.csv."""
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    side = pd.Series(
        np.where(df["st_upTrend"].notna(), "long", "short"),
        index=df.index,
        dtype="object",
    )

    up = df["st_upTrend"].notna()
    down = df["st_downTrend"].notna()

    if (up & down).any() or (~up & ~down).any():
        raise ValueError(
            "Each bar must have exactly one populated SuperTrend column."
        )

    new_run = side.ne(side.shift(1))
    new_run.iloc[0] = True
    run_number = new_run.cumsum()

    rows = []

    for _, run in df.groupby(run_number, sort=True):
        first = run.iloc[0]
        last = run.iloc[-1]

        ema200 = first["ema200"]

        if pd.isna(ema200) or ema200 == 0:
            start_ema200_side = None
            start_ema200_distP = None
        else:
            start_ema200_side = (
                "above" if first["dp_close"] > ema200 else "below"
            )
            start_ema200_distP = (
                abs(first["dp_close"] - ema200) / ema200 * 100.0
            )

        rows.append({
            "time_start": first["ts_formatted"],
            "time_end": last["ts_formatted"],
            "side": (
                "long"
                if pd.notna(first["st_upTrend"])
                else "short"
            ),
            "start_adx": first["adx"],
            "start_atrP": first["atrP"],
            "start_ema200_side": start_ema200_side,
            "start_ema200_distP": start_ema200_distP,
            "pct": first["pct"],
        })

    return pd.DataFrame(
        rows,
        columns=[
            "time_start",
            "time_end",
            "side",
            "start_adx",
            "start_atrP",
            "start_ema200_side",
            "start_ema200_distP",
            "pct",
        ],
    )


if __name__ == "__main__":
    PG_CSV = r"C:\temp\pg.csv"
    RUNS_OUT = r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\runs.csv"

    df = pd.read_csv(PG_CSV)

    runs = build_run_dataset(df)

    runs.to_csv(RUNS_OUT, index=False)

    print(f"Source bars: {len(df):,}")
    print(f"Runs: {len(runs):,}")
    print(f"Output: {RUNS_OUT}")
