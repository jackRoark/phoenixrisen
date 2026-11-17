"""
https://grok.com/c/17070746-e4ca-40ad-868e-8ad5223ff559?rid=25ee602f-3035-4063-b008-6bc4a458224f
Thin batch driver for the Supertrend / atrP / ADX pipeline.

For every symbol in the grad list:
  1. Resolve via fn_phemexSymbolFromTVsymbol(..., returnRootOnly=True)
  2. Produce pg_{COIN}_*.csv          (atrp_st_from_postgres.py)   [once]
  3. Produce runs_{COIN}.csv          (run_engine.py)              [once]
       -> total_pct, total_pct_new, total_pct_omega
  4. Produce 6 histogram plots with pct_omega + 6 with pct_new
       XAXIS_BUCKETS × bucketNumber = {start_atrP, start_adx} × {8, 15, 30}
       -> max_atrP_8_omega, max_adx_8_omega, max_atrP_8_new, max_adx_8_new
  5. Append one combined row to log.csv

All heavy logic stays in the three original modules; this file only
coordinates paths, symbol resolution, and the combinatorial loop.
"""

from __future__ import annotations

import argparse
import csv
import subprocess
import sys
import time
from itertools import product
from pathlib import Path

# ---------------------------------------------------------------------------
# Shared configuration (edit these, not the three worker scripts)
# ---------------------------------------------------------------------------
BASE = Path(r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20")

DATE_START = "2026-07-20 11:00"                                                              # |||||||||||||||||||||||
DATE_END   = "2026-08-19 17:19"                                                              # |||||||||||||||||||||||

DIR_PG         = BASE / "csvs_pg"
DIR_RUNS       = BASE / "csvs_runs"
DIR_PLOTS      = BASE / "plots_hist"
DIR_TRADES     = BASE / "csvs_trades" / "buckets"
DIR_WATCHLISTS = BASE / "watchlists"
DIR_LOGS       = BASE / "logs"

GRAD_FILE  = DIR_WATCHLISTS / "grad_f16ca.txt"
LOG_CSV    = DIR_LOGS / "log_sums_8.csv"

# The three worker scripts live next to this orchestrator after you copy them
# into the same folder (or adjust these paths).
SCRIPT_ATRP  = Path(__file__).resolve().parent / "atrp_st_from_postgres.py"
SCRIPT_RUNS  = Path(__file__).resolve().parent / "backtesting20" / "run_engine.py"
SCRIPT_PLOT  = Path(__file__).resolve().parent / "backtesting20" / "plot_hist_.py"

# Plot matrix
XAXIS_CHOICES  = ("start_atrP", "start_adx")
BUCKET_CHOICES = (8, 15, 30)
# Both pct columns are always run for plots + logging.
PCT_COLS       = ("pct_omega", "pct_new")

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
def trades_csv_path(coin: str, xaxis: str, buckets: int, pct_col: str) -> Path:
    indic = xaxis.replace("start_", "")
    return DIR_TRADES / f"plot_hist_{coin}_{indic}_{buckets}__{pct_col}.csv"

# ---------------------------------------------------------------------------
# Stage runners (subprocess so each stage has a clean interpreter state)
# ---------------------------------------------------------------------------
def run_stage(cmd: list[str], label: str) -> tuple[bool, str]:
    """Run a stage. Returns (success, combined stdout+stderr text)."""
    print(f"\n>>> {label}")
    print("    " + " ".join(str(c) for c in cmd))
    t0 = time.perf_counter()
    try:
        proc = subprocess.run(
            cmd,
            check=False,
            capture_output=True,
            text=True,
        )
        elapsed = time.perf_counter() - t0
        # still show the child output so the console stays informative
        if proc.stdout:
            print(proc.stdout, end="" if proc.stdout.endswith("\n") else "\n")
        if proc.stderr:
            print(proc.stderr, end="" if proc.stderr.endswith("\n") else "\n")
        if proc.returncode != 0:
            print(f"    FAILED (rc={proc.returncode}) after {elapsed:.1f}s")
            return False, (proc.stdout or "") + (proc.stderr or "")
        print(f"    OK ({elapsed:.1f}s)")
        return True, (proc.stdout or "") + (proc.stderr or "")
    except Exception as exc:
        print(f"    EXCEPTION: {exc}")
        return False, str(exc)
def _parse_kv_line(line: str, prefix: str) -> dict[str, float]:
    """Parse 'PREFIX key=val key2=val2' into a dict of floats."""
    if not line.startswith(prefix):
        return {}
    out: dict[str, float] = {}
    for token in line[len(prefix):].split():
        if "=" not in token:
            continue
        k, v = token.split("=", 1)
        try:
            out[k] = float(v)
        except ValueError:
            out[k] = float("nan")
    return out
def stage_atrp(coin: str) -> bool:
    out = pg_csv_path(coin)
    cmd = [
        sys.executable, str(SCRIPT_ATRP),
        "--coin", coin,
        "--start", DATE_START,
        "--end", DATE_END,
        "--out", str(out),
    ]
    ok, _ = run_stage(cmd, f"atrp  {coin}")
    return ok
def stage_runs(coin: str) -> tuple[bool, dict]:
    """Returns (success, metrics dict with total_pct / total_pct_new / total_pct_omega)."""
    pg = pg_csv_path(coin)
    out = runs_csv_path(coin)
    metrics: dict = {}
    if not pg.exists():
        print(f"    SKIP runs: missing {pg}")
        return False, metrics
    cmd = [
        sys.executable, str(SCRIPT_RUNS),
        "--pg-csv", str(pg),
        "--out", str(out),
    ]
    ok, output = run_stage(cmd, f"runs  {coin}")
    for line in output.splitlines():
        if line.startswith("METRICS_RUNS"):
            metrics = _parse_kv_line(line, "METRICS_RUNS")
            break
    return ok, metrics
def stage_plots(coin: str, pct_col: str) -> tuple[int, dict]:
    """
    Run the 6 plot combinations for one pct column.
    Returns (num_successful_plots, metrics with max_atrP_8 / max_adx_8 for this pct_col).
    """
    runs = runs_csv_path(coin)
    metrics: dict = {}
    if not runs.exists():
        print(f"    SKIP plots ({pct_col}): missing {runs}")
        return 0, metrics
    ok = 0
    for xaxis, n in product(XAXIS_CHOICES, BUCKET_CHOICES):
        fig = plot_figure_path(coin, xaxis, n, pct_col)
        trades = trades_csv_path(coin, xaxis, n, pct_col)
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
        success, output = run_stage(cmd, f"plot  {coin}  {xaxis}  buckets={n}  pct={pct_col}")
        if success:
            ok += 1
            if n == 8:
                for line in output.splitlines():
                    if line.startswith("METRICS_PLOT"):
                        parsed = _parse_kv_line(line, "METRICS_PLOT")
                        if xaxis == "start_atrP":
                            metrics["max_atrP_8"] = parsed.get("max_pct_mean")
                        elif xaxis == "start_adx":
                            metrics["max_adx_8"] = parsed.get("max_pct_mean")
                        break
    return ok, metrics
def stage_inspect_bucket(
    coin: str,
    xaxis: str,
    buckets: int,
    pct_col: str,
    left_edge: float,
) -> bool:
    """
    One targeted plot_hist call that dumps trades for the bucket whose
    left edge equals `left_edge`. Paths are built the same way as the
    normal plot stage.
    """
    runs = runs_csv_path(coin)
    if not runs.exists():
        print(f"    SKIP inspect: missing {runs}")
        return False
    fig = plot_figure_path(coin, xaxis, buckets, pct_col)
    trades = trades_csv_path(coin, xaxis, buckets, pct_col)
    # distinct trades file so inspect doesn't clobber the normal one
    trades = trades.with_name(
        trades.stem + f"_bucket_{left_edge:g}" + trades.suffix
    )
    cmd = [
        sys.executable, str(SCRIPT_PLOT),
        "--coin", coin,
        "--xaxis", xaxis,
        "--buckets", str(buckets),
        "--pct-col", pct_col,
        "--runs-csv", str(runs),
        "--figure-out", str(fig),
        "--trades-out", str(trades),
        "--show-bucket-trades", str(left_edge),
    ]
    ok, _ = run_stage(
        cmd,
        f"inspect  {coin}  {xaxis}  buckets={buckets}  pct={pct_col}  left={left_edge}",
    )
    return ok
def _append_log_row(row: dict) -> None:
    """Append one coin summary row to LOG_CSV (create with header if needed)."""
    fieldnames = [
        "coin",
        "total_pct",
        "total_pct_new",
        "total_pct_omega",
        "max_atrP_8_omega",
        "max_adx_8_omega",
        "max_atrP_8_new",
        "max_adx_8_new",
    ]
    LOG_CSV.parent.mkdir(parents=True, exist_ok=True)
    write_header = not LOG_CSV.exists() or LOG_CSV.stat().st_size == 0
    with LOG_CSV.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        if write_header:
            w.writeheader()
        w.writerow({k: row.get(k) for k in fieldnames})
    print(f"  log.csv <- {row}")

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
        help="Optional subset of raw symbols or roots (e.g. PHEMEX:HYPEUSDT.P  or  hype)",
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
    # --- inspect-bucket mode (all four required together, or none) ---
    parser.add_argument(
        "--show-bucket-trades",
        type=float,
        default=None,
        help="Left edge of the bucket whose trades to dump (inspect mode)",
    )
    parser.add_argument(
        "--inspect-xaxis",
        choices=["start_atrP", "start_adx", "pct"],
        default=None,
        help="Required with --show-bucket-trades",
    )
    parser.add_argument(
        "--inspect-buckets",
        type=int,
        choices=[8, 15, 30],
        default=None,
        help="Required with --show-bucket-trades",
    )
    parser.add_argument(
        "--inspect-pct",
        choices=["pct_omega", "pct_new", "pct", "pct_alpha"],
        default=None,
        help="Required with --show-bucket-trades",
    )
    args = parser.parse_args()

    # Validate inspect quartet: all four or none
    inspect_flags = (
        args.show_bucket_trades,
        args.inspect_xaxis,
        args.inspect_buckets,
        args.inspect_pct,
    )
    n_set = sum(v is not None for v in inspect_flags)
    if n_set not in (0, 4):
        parser.error(
            "--show-bucket-trades, --inspect-xaxis, --inspect-buckets, and "
            "--inspect-pct must all be provided together (or none of them)."
        )
    inspect_mode = n_set == 4

    raw_list = load_raw_symbols(args.grad)
    if args.only:
        # Accept either the full raw form (PHEMEX:HYPEUSDT.P) or just the root (hype / HYPE).
        # Matching is case-insensitive on the root side.
        only_raw = {s.strip() for s in args.only}
        only_roots = {s.strip().upper() for s in args.only}
        filtered = []
        for r in raw_list:
            if r in only_raw:
                filtered.append(r)
                continue
            # try resolving so --only hype also works
            root = resolve_symbol(r)
            if root is not None and root.upper() in only_roots:
                filtered.append(r)
        raw_list = filtered

    print(f"Loaded {len(raw_list)} raw symbols from {args.grad}")
    print(f"Date window: {DATE_START}  ->  {DATE_END}")
    print(f"BASE: {BASE}")
    if inspect_mode:
        print(
            f"INSPECT MODE: xaxis={args.inspect_xaxis}  buckets={args.inspect_buckets}  "
            f"pct={args.inspect_pct}  left_edge={args.show_bucket_trades}"
        )
    else:
        print(f"Plot pct columns: {PCT_COLS}")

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

        # ----- 1. atrp (once) -----
        ok_atrp = True
        if not args.skip_atrp:
            ok_atrp = stage_atrp(coin)
        else:
            print("  (skip atrp)")

        # ----- 2. runs (once) -> all three totals -----
        ok_runs = True
        run_metrics: dict = {}
        if not args.skip_runs and ok_atrp:
            ok_runs, run_metrics = stage_runs(coin)
        elif args.skip_runs:
            print("  (skip runs)")
        else:
            ok_runs = False

        # ----- 3 + 4. plots OR inspect-bucket mode -----
        n_plots = 0
        plot_metrics_omega: dict = {}
        plot_metrics_new: dict = {}
        ok_inspect = True

        if inspect_mode:
            # One targeted plot_hist call; paths auto-built; trades dumped.
            if not ok_runs and not args.skip_runs:
                ok_inspect = False
            else:
                ok_inspect = stage_inspect_bucket(
                    coin=coin,
                    xaxis=args.inspect_xaxis,
                    buckets=args.inspect_buckets,
                    pct_col=args.inspect_pct,
                    left_edge=args.show_bucket_trades,
                )
        elif not args.skip_plots and ok_runs:
            # Normal dual pass: 6 plots × 2 pct columns = 12
            n_omega, plot_metrics_omega = stage_plots(coin, pct_col="pct_omega")
            n_new,   plot_metrics_new   = stage_plots(coin, pct_col="pct_new")
            n_plots = n_omega + n_new
        elif args.skip_plots:
            print("  (skip plots)")

        # ----- 5. one combined log row (skip in pure inspect mode) -----
        if not inspect_mode:
            row = {
                "coin": coin,
                "total_pct":         run_metrics.get("total_pct"),
                "total_pct_new":     run_metrics.get("total_pct_new"),
                "total_pct_omega":   run_metrics.get("total_pct_omega"),
                "max_atrP_8_omega":  plot_metrics_omega.get("max_atrP_8"),
                "max_adx_8_omega":   plot_metrics_omega.get("max_adx_8"),
                "max_atrP_8_new":    plot_metrics_new.get("max_atrP_8"),
                "max_adx_8_new":     plot_metrics_new.get("max_adx_8"),
            }
            _append_log_row(row)
        else:
            row = {"coin": coin}

        if inspect_mode:
            ok_status = ok_atrp and ok_inspect and (ok_runs or args.skip_runs)
        else:
            ok_status = ok_atrp and ok_runs and (n_plots == 12 or args.skip_plots)

        status.append({
            "raw": raw,
            "coin": coin,
            "ok": ok_status,
            "atrp": ok_atrp,
            "runs": ok_runs,
            "plots": n_plots if not inspect_mode else (1 if ok_inspect else 0),
            **{k: row[k] for k in row if k != "coin"},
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
