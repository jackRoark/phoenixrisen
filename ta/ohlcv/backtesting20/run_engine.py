from __future__ import annotations

import numpy as np
import pandas as pd
from pathlib import Path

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
    side = pd.Series(
        np.where(df["st_upTrend"].notna(), "long", "short"),
        index=df.index,
        dtype="object",
    )
    new_run = side.ne(side.shift(1))
    new_run.iloc[0] = True
    run_number = new_run.cumsum()

    rows = []
    groups = [
        run
        for _, run in df.groupby(run_number, sort=True)
    ]

    for i, run in enumerate(groups):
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

        # pct belongs to the first bar of the NEXT run. iow,
        # the pct of the first bar of the next run is this run's pct
        if i + 1 < len(groups):
            next_run_first = groups[i + 1].iloc[0]
            pct = next_run_first["pct"]
        else:
            pct = None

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
            "pct": pct,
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
    coin = "icp".upper()
    folder = Path(r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\csvs_pg")
    PG_CSV = next(folder.glob(f"*{coin}*"))
    fileName = fr'D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\csvs_runs\runs_{coin}.csv'
    print(f"Processing: {fileName}")
    RUNS_OUT = fileName

    df = pd.read_csv(PG_CSV)
    runs = build_run_dataset(df)

    runs.to_csv(RUNS_OUT, index=False)
    print(f"Source bars: {len(df):,}")
    print(f"Runs: {len(runs):,}")
    print(f"Output: {RUNS_OUT}")
