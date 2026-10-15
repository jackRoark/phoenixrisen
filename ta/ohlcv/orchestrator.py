"""
Thin batch driver for the Supertrend / atrP / ADX pipeline.

For every symbol in the grad list:
  1. Resolve via fn_phemexSymbolFromTVsymbol(..., returnRootOnly=True)
  2. Produce pg_{COIN}_*.csv          (atrp_st_from_postgres.py)
  3. Produce runs_{COIN}.csv          (run_engine.py)
  4. Produce 6 histogram plots        (plot_hist_.py)
       XAXIS_BUCKETS × bucketNumber = {start_atrP, start_adx} × {8, 15, 30}

All heavy logic stays in the three original modules; this file only
coordinates paths, symbol resolution, and the combinatorial loop.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import time
from itertools import product
from pathlib import Path

# ---------------------------------------------------------------------------
# Shared configuration (edit these, not the three worker scripts)
# ---------------------------------------------------------------------------
BASE = Path(r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20")

DATE_START = "2026-07-20 11:00"
DATE_END   = "2026-08-19 17:19"

DIR_PG         = BASE / "csvs_pg"
DIR_RUNS       = BASE / "csvs_runs"
DIR_PLOTS      = BASE / "plots_hist"
DIR_TRADES     = BASE / "csvs_trades" / "buckets"
DIR_WATCHLISTS = BASE / "watchlists"

GRAD_FILE  = DIR_WATCHLISTS / "grad_f16ca.txt"

# The three worker scripts live next to this orchestrator after you copy them
# into the same folder (or adjust these paths).
SCRIPT_ATRP  = Path(__file__).resolve().parent / "atrp_st_from_postgres.py"
SCRIPT_RUNS  = Path(__file__).resolve().parent / "backtesting20" / "run_engine.py"
SCRIPT_PLOT  = Path(__file__).resolve().parent / "backtesting20" / "plot_hist_.py"

# Plot matrix
XAXIS_CHOICES   = ("start_atrP", "start_adx")
BUCKET_CHOICES  = (8, 15, 30)
PCT_COL_DEFAULT = "pct_omega"

# ---------------------------------------------------------------------------
# Symbol resolution (user's function)
# ---------------------------------------------------------------------------
def _import_phemex_symbol_fn():
    """Mirror the original sys.path dance so fn_phemexSymbolFromTVsymbol is found."""
    # Adjust the relative depth if your repo layout differs when this file
    # lives in a different place.  The original atrp script used:
    #   parents[2] / 'ordersCreating/gcf_placeOrderLoop'
    repo_root_candidate = Path(__file__).resolve().parents[2]  # adjust if needed
    gcf_path = repo_root_candidate / "ordersCreating" / "gcf_placeOrderLoop"
    if str(gcf_path) not in sys.path:
        sys.path.insert(0, str(gcf_path))
    from fns_misc import fn_phemexSymbolFromTVsymbol
    return fn_phemexSymbolFromTVsymbol


def resolve_symbol(raw: str) -> str | None:
    """
    Returns the clean root ticker, or None if the symbol is not live / not found.
    Uses the caller's preferred signature:
        fn_phemexSymbolFromTVsymbol(symbol_raw, returnRootOnly=True)
    """
    fn = _import_phemex_symbol_fn()
    result = fn(raw, returnRootOnly=True)
    if result is None:
        return None
    s = str(result).strip()
    if "not found!" in s.lower():
        return None
    # defensive: if the function ever returns a list-like string "[FOO]"
    if s.startswith("[") and s.endswith("]"):
        s = s[1:-1].strip()
    return s.upper() if s else None


# ---------------------------------------------------------------------------
# Path helpers (identical naming convention to the original hard-coded paths)
# ---------------------------------------------------------------------------
def _date_suffix(start: str, end: str) -> str:
    """Reproduce the original slice-based filename fragment."""
    # start/end are "YYYY-MM-DD HH:MM"
    return (
        f"{start[2:4]}{start[5:7]}{start[8:10]}_{start[11:13]}{start[14:16]}"
        f"__"
        f"{end[2:4]}{end[5:7]}{end[8:10]}_{end[11:13]}{end[14:16]}"
    )


def pg_csv_path(coin: str) -> Path:
    return DIR_PG / f"pg_{coin}_{_date_suffix(DATE_START, DATE_END)}.csv"


def runs_csv_path(coin: str) -> Path:
    return DIR_RUNS / f"runs_{coin}.csv"


def plot_figure_path(coin: str, xaxis: str, buckets: int, pct_col: str) -> Path:
    indic = xaxis.replace("start_", "")
    # keep the original "plot_hist_" stem so filenames stay recognizable
    return DIR_PLOTS / f"plot_hist_{coin}_{indic}_{buckets}__{pct_col}.png"


def trades_csv_path(coin: str, xaxis: str, buckets: int) -> Path:
    indic = xaxis.replace("start_", "")
    return DIR_TRADES / f"plot_hist_{coin}_{indic}_{buckets}.csv"


# ---------------------------------------------------------------------------
# Stage runners (subprocess so each stage has a clean interpreter state)
# ---------------------------------------------------------------------------
def run_stage(cmd: list[str], label: str) -> bool:
    print(f"\n>>> {label}")
    print("    " + " ".join(str(c) for c in cmd))
    t0 = time.perf_counter()
    try:
        proc = subprocess.run(cmd, check=False)
        elapsed = time.perf_counter() - t0
        if proc.returncode != 0:
            print(f"    FAILED (rc={proc.returncode}) after {elapsed:.1f}s")
            return False
        print(f"    OK ({elapsed:.1f}s)")
        return True
    except Exception as exc:
        print(f"    EXCEPTION: {exc}")
        return False


def stage_atrp(coin: str, symbol: str) -> bool:
    out = pg_csv_path(coin)
    cmd = [
        sys.executable, str(SCRIPT_ATRP),
        "--symbol", symbol,
        "--coin", coin,
        "--start", DATE_START,
        "--end", DATE_END,
        "--out", str(out),
    ]
    return run_stage(cmd, f"atrp  {coin}")


def stage_runs(coin: str) -> bool:
    pg = pg_csv_path(coin)
    out = runs_csv_path(coin)
    if not pg.exists():
        print(f"    SKIP runs: missing {pg}")
        return False
    cmd = [
        sys.executable, str(SCRIPT_RUNS),
        "--pg-csv", str(pg),
        "--out", str(out),
    ]
    return run_stage(cmd, f"runs  {coin}")


def stage_plots(coin: str, pct_col: str = PCT_COL_DEFAULT) -> int:
    """Returns number of successful plot combinations (0..6)."""
    runs = runs_csv_path(coin)
    if not runs.exists():
        print(f"    SKIP plots: missing {runs}")
        return 0
    ok = 0
    for xaxis, n in product(XAXIS_CHOICES, BUCKET_CHOICES):
        fig = plot_figure_path(coin, xaxis, n, pct_col)
        trades = trades_csv_path(coin, xaxis, n)
        cmd = [
            sys.executable, str(SCRIPT_PLOT),
            "--coin", coin,
            "--xaxis", xaxis,
            "--buckets", str(n),
            "--pct-col", pct_col,
            "--runs-csv", str(runs),
            "--figure-out", str(fig),
            "--trades-out", str(trades),
        ]
        if run_stage(cmd, f"plot  {coin}  {xaxis}  buckets={n}"):
            ok += 1
    return ok


# ---------------------------------------------------------------------------
# Main loop
# ---------------------------------------------------------------------------
def load_raw_symbols(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8").strip()
    # single-line comma-separated or one-per-line both OK
    if "," in text and "\n" not in text.strip():
        parts = [p.strip() for p in text.split(",") if p.strip()]
    else:
        parts = [ln.strip() for ln in text.splitlines() if ln.strip()]
    return parts


def main() -> None:
    parser = argparse.ArgumentParser(description="Batch Supertrend pipeline orchestrator")
    parser.add_argument(
        "--grad",
        type=Path,
        default=GRAD_FILE,
        help="Path to the symbol list (default: 🏆grad_f16ca.txt next to this script)",
    )
    parser.add_argument(
        "--only",
        nargs="*",
        help="Optional subset of raw symbols to process (still passed through the resolver)",
    )
    parser.add_argument(
        "--skip-atrp",
        action="store_true",
        help="Skip the Postgres / indicator stage (use existing pg_*.csv)",
    )
    parser.add_argument(
        "--skip-runs",
        action="store_true",
        help="Skip the run-building stage",
    )
    parser.add_argument(
        "--skip-plots",
        action="store_true",
        help="Skip all histogram plots",
    )
    parser.add_argument(
        "--pct-col",
        default=PCT_COL_DEFAULT,
        choices=["pct_new", "pct_omega", "pct", "pct_alpha"],
        help="Which pct column the histograms should aggregate",
    )
    args = parser.parse_args()

    raw_list = load_raw_symbols(args.grad)
    if args.only:
        only_set = {s.strip() for s in args.only}
        raw_list = [r for r in raw_list if r in only_set]

    print(f"Loaded {len(raw_list)} raw symbols from {args.grad}")
    print(f"Date window: {DATE_START}  ->  {DATE_END}")
    print(f"BASE: {BASE}")

    # ensure output roots exist
    for d in (DIR_PG, DIR_RUNS, DIR_PLOTS, DIR_TRADES):
        d.mkdir(parents=True, exist_ok=True)

    status: list[dict] = []
    t_global = time.perf_counter()

    for i, raw in enumerate(raw_list, 1):
        print("\n" + "=" * 72)
        print(f"[{i}/{len(raw_list)}] raw = {raw}")
        coin = resolve_symbol(raw)
        if coin is None:
            print(f"  SKIP (not found / delisted): {raw}")
            status.append({"raw": raw, "coin": None, "ok": False, "reason": "not found"})
            continue

        print(f"  resolved coin = {coin}")
        # For the DB query we pass the same resolved root.  If your function
        # needs a different form when returnRootOnly=False, change the call
        # below to a second invocation without the flag.
        symbol_for_db = coin

        ok_atrp = True
        if not args.skip_atrp:
            ok_atrp = stage_atrp(coin, symbol_for_db)
        else:
            print("  (skip atrp)")

        ok_runs = True
        if not args.skip_runs and ok_atrp:
            ok_runs = stage_runs(coin)
        elif args.skip_runs:
            print("  (skip runs)")
        else:
            ok_runs = False

        n_plots = 0
        if not args.skip_plots and ok_runs:
            n_plots = stage_plots(coin, pct_col=args.pct_col)
        elif args.skip_plots:
            print("  (skip plots)")

        status.append({
            "raw": raw,
            "coin": coin,
            "ok": ok_atrp and ok_runs and (n_plots == 6 or args.skip_plots),
            "atrp": ok_atrp,
            "runs": ok_runs,
            "plots": n_plots,
        })

    elapsed = time.perf_counter() - t_global
    print("\n" + "=" * 72)
    print(f"Finished in {elapsed/60:.1f} min")
    ok_count = sum(1 for s in status if s.get("ok"))
    print(f"Symbols OK: {ok_count} / {len(status)}")
    for s in status:
        if not s.get("ok"):
            print(f"  FAIL  {s.get('raw')}  ->  {s}")


if __name__ == "__main__":
    main()
