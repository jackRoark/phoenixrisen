# 1.)
# 2.) pct_new: https://www.perplexity.ai/search/214b0707-a22e-48b2-85e7-0f0ec947f2f2
from __future__ import annotations

import numpy as np
import pandas as pd
from pathlib import Path

# REQUIRED_COLUMNS = (
#     "st_upTrend",
#     "st_downTrend",
#     "dp_close",
#     "ts_formatted",
#     "atrP",
#     "pct",
#     "adx",
#     "ema200",
# )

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
            pct       = next_run_first["pct"]
            pct_alpha = next_run_first["pct_alpha"]
            pct_omega = next_run_first["pct_omega"]
            pct_new   = pct_alpha if pd.notna(pct_alpha) else pct # pct_alpha if it exists, otherwise it's pct
        else:
            pct       = np.nan
            pct_alpha = np.nan
            pct_omega = np.nan
            pct_new   = np.nan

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
            "pct":       pct,
            "pct_alpha": pct_alpha,
            "pct_omega": pct_omega,
            "pct_new":   pct_new,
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
            "pct_alpha",
            "pct_omega",
            "pct_new",
        ],
    )

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Build runs_*.csv from a pg_*.csv")
    parser.add_argument("--pg-csv", required=True, help="Exact path to the source pg_*.csv")
    parser.add_argument("--out",    required=True, help="Full path for the output runs_*.csv")
    args = parser.parse_args()

    pg_path = Path(args.pg_csv)
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"[runs] reading {pg_path}")
    df = pd.read_csv(pg_path)
    df_runs = build_run_dataset(df)

    df_runs.to_csv(out_path, index=False)
    print(f"Source bars: {len(df):,}")
    print(f"Runs: {len(df_runs):,}")
    print(f"Output: {out_path}")

    # Individual column totals (NaN values are skipped by default)
    pct_total       = df_runs["pct"].sum()
    pct_new_total   = df_runs["pct_new"].sum()
    pct_omega_total = df_runs["pct_omega"].sum()

    print(f"pct       total: {pct_total}")
    print(f"pct_new   total: {pct_new_total}")
    print(f"pct_omega total: {pct_omega_total}")
    # machine-readable line for the orchestrator
    print(f"METRICS_RUNS total_pct={pct_total} total_pct_new={pct_new_total} total_pct_omega={pct_omega_total}")
