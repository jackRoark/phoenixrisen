#!/usr/bin/env python3
"""Layer 2: reusable mid-run entry and target-vs-SuperTrend-stop evaluator."""

from __future__ import annotations
import argparse
import pandas as pd
from run_engine import build_run_dataset


def evaluate_mid_run(
    runs: pd.DataFrame,
    run_bars: pd.DataFrame,
    atrp_threshold: float = 0.50,
    adx_threshold: float = 30.0,
    target_pct: float = 0.0050,
) -> pd.DataFrame:
    """One mid-run entry per completed run: first bar meeting both thresholds."""
    if atrp_threshold < 0 or adx_threshold < 0 or target_pct <= 0:
        raise ValueError("Invalid threshold/target.")

    trades = []
    for run in runs.itertuples(index=False):
        bars = run_bars[run_bars["run_id"] == run.run_id]
        qualifying = bars[
            (bars["atrP"] >= atrp_threshold) &
            (bars["adx"] >= adx_threshold)
        ]
        if qualifying.empty:
            continue

        entry = qualifying.iloc[0]
        entry_idx = int(entry["bar_idx"])
        entry_price = float(entry["dp_close"])

        if run.direction == "long":
            target = entry_price * (1 + target_pct)
            stop_col = "st_upTrend"
        elif run.direction == "short":
            target = entry_price * (1 - target_pct)
            stop_col = "st_downTrend"
        else:
            raise ValueError(f"Unknown direction: {run.direction}")

        # Do not use the entry candle for target/stop ordering.
        future = bars[bars["bar_idx"] > entry_idx]
        result = "stopped"
        target_idx = stop_idx = None

        for row in future.itertuples(index=False):
            idx = int(row.bar_idx)
            high, low = row.dp_high, row.dp_low
            stop = getattr(row, stop_col)

            if run.direction == "long":
                target_hit = pd.notna(high) and high >= target
                stop_hit = pd.notna(low) and pd.notna(stop) and low <= stop
            else:
                target_hit = pd.notna(low) and low <= target
                stop_hit = pd.notna(high) and pd.notna(stop) and high >= stop

            if target_hit and stop_hit:
                result = "ambiguous_same_bar"
                target_idx = stop_idx = idx
                break
            if target_hit:
                result, target_idx = "target", idx
                break
            if stop_hit:
                result, stop_idx = "stopped", idx
                break

        trades.append({
            "run_id": int(run.run_id),
            "direction": run.direction,
            "run_start_idx": int(run.start_idx),
            "run_end_idx": int(run.end_idx),
            "entry_idx": entry_idx,
            "entry_time": entry.ts_formatted,
            "entry_price": entry_price,
            "atrP": float(entry.atrP),
            "adx": float(entry.adx),
            "ema200": float(entry.ema200),
            "dist_ema_pct": float(entry.dist_ema_pct),
            "ema_side": entry.ema_side,
            "target_price": target,
            "stop_col": stop_col,
            "result": result,
            "target_idx": target_idx,
            "stop_idx": stop_idx,
        })

    return pd.DataFrame(trades)


def summarize(trades: pd.DataFrame) -> dict:
    n = len(trades)
    success = int((trades["result"] == "target").sum()) if n else 0
    stopped = int((trades["result"] == "stopped").sum()) if n else 0
    ambiguous = int((trades["result"] == "ambiguous_same_bar").sum()) if n else 0
    return {
        "entries": n,
        "success": success,
        "stopped": stopped,
        "ambiguous": ambiguous,
        "hit_rate": success / n if n else 0.0,
    }


def print_report(trades: pd.DataFrame) -> None:
    s = summarize(trades)
    print("=" * 70)
    print("MID-RUN ENTRY -> TARGET vs SUPERTREND STOP")
    print("=" * 70)
    print(f"Entries             : {s['entries']}")
    print(f"Reached target      : {s['success']}")
    print(f"Stopped first       : {s['stopped']}")
    print(f"Ambiguous same bar  : {s['ambiguous']}")
    print(f"Success rate        : {s['hit_rate']:.2%}")
    for direction in ("long", "short"):
        d = trades[trades.direction == direction]
        n = len(d)
        success = int((d.result == "target").sum())
        print(f"\n{direction.upper()}")
        print(f"Entries             : {n}")
        print(f"Reached target      : {success}")
        print(f"Success rate        : {success/n:.2%}" if n else "Success rate        : N/A")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--pg-csv", default=r"C:\temp\pg.csv")
    p.add_argument("--atrp", type=float, default=0.50)
    p.add_argument("--adx", type=float, default=30.0)
    p.add_argument("--target-pct", type=float, default=0.0050)
    p.add_argument("--trades-out", default=r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\trades_out.csv")
    a = p.parse_args()

    runs, run_bars = build_run_dataset(pd.read_csv(a.pg_csv))
    trades = evaluate_mid_run(runs, run_bars, a.atrp, a.adx, a.target_pct)
    print_report(trades)
    if a.trades_out:
        trades.to_csv(a.trades_out, index=False)
