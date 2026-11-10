"""
Query Postgres OHLCV data (via psycopg 3) and add atrP (ATR%), st_upTrend,
and st_downTrend columns that match TradingView's Pine Script formulas
exactly:

    atr  = ta.rma(ta.tr(true), 14)
    atrP = atr / close * 100

    [stPrice, stDirection] = ta.supertrend(3.0, 14)
    st_upTrend   = stDirection < 0 ? stPrice : na
    st_downTrend = stDirection < 0 ? na      : stPrice

Key requirements (established by testing against tv.csv):
  1. TR/RMA/Supertrend/ADX are recursive, infinite-memory calculations --
     to match TradingView closely, pull a gap-free lead-in buffer BEFORE
     your window of interest. 1000 gap-free 1-min bars was validated to
     give exact (atrP/Supertrend) to near machine-precision (adx, ~1e-14)
     agreement with TradingView on real data. adx needs the larger buffer
     specifically -- its nested rma-of-a-ratio can transiently amplify
     residual seed error by 1000x+ during low-trend/choppy stretches,
     whereas atrP/Supertrend converge cleanly with far less lead-in.
  2. There must be NO missing candles anywhere in the queried range
     (lead-in + window). Gaps reintroduce error that takes many bars
     to decay back out, and can reintroduce the same kind of adx
     amplification risk described above.
  3. After computing on the full (buffered) range, trim back down to
     the window you actually want.

Usage:
    df = get_indicators(
        table="your_table_name",
        symbol="TSTUSDT",
        start="2026-08-10 13:27:00+00",
        end="2026-08-10 14:09:00+00",
    )
"""

import math

import pandas as pd
import psycopg

from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))
import config_ta
sys.path.append(str(Path(__file__).resolve().parents[2] / "ordersCreating/gcf_placeOrderLoop"))
from fns_misc import fn_phemexSymbolFromTVsymbol

connection = psycopg.connect(
    user=config_ta.DB_USER,
    password=config_ta.DB_PASS,
    host=config_ta.DB_HOST,
    port=config_ta.DB_PORT,
    dbname=config_ta.DB_NAME,
)

def _is_missing(x) -> bool:
    """True for both Python None and float NaN (pandas coerces None -> NaN
    when a list containing None is assigned into a numeric dataframe column,
    so both forms need to be treated as 'not yet available')."""
    return x is None or (isinstance(x, float) and math.isnan(x))

ATR_LENGTH = 14
ST_FACTOR = 3.0
EMA_LENGTH = 200
LOOKBACK_BARS = 1000  # gap-free 1-min bars to pull before `start`, for seed accuracy.
EMA_LOOKBACK_BARS = 2000  # ema200 decays much slower (rate = 1-alpha ≈ 0.99005/bar);
# ~1300 bars needed for a <0.00005 residual on a ~$65k price, 1400 gives margin.
ADX_LOOKBACK_BARS = 3000  # separate, larger default for adx specifically. Its
# rma(rma(rma(...))) nesting plus the plus/(plus+minus) division can amplify a
# tiny residual error by 1000x+ during choppy/low-trend stretches -- confirmed
# on real NEARUSDT data where a cluster of 3 gapped bars within 15 minutes left
# adx off by ~2.3 even with a fully-converged 1000-bar lookback that already
# had atrP/st_upTrend/st_downTrend matching TradingView to ~7 decimal places.
# This is NOT yet validated to fully resolve that residual -- start here and
# increase further if needed; unlike atrP/Supertrend, adx has no guaranteed
# convergence bound because of its nonlinearity.
# Empirically validated: atrP/st_upTrend/st_downTrend match TradingView to
# 0 diff and adx matches to ~1e-14 (float noise) with this lookback, using a
# real BTCUSDT window (2026-08-09 21:29 -> 2026-08-10 14:09, 1000 lead-in
# bars before a 13:27-14:09 comparison window). adx in particular needed the
# larger buffer: its rma(rma(rma(...))) nesting and a plus+minus ~ 0
# division can transiently amplify seed error by 1000x+ during low-trend
# (choppy) stretches, so the smaller 120-bar buffer that was plenty for
# atrP/Supertrend left adx off by as much as 0.7 at a volatility event.

def compute_tr_atr(df: pd.DataFrame, length: int = ATR_LENGTH) -> pd.DataFrame:
    """
    Adds 'tr', 'atr', and 'atrP' columns to a dataframe that has
    dp_high, dp_low, dp_close columns, sorted ascending by time.
    Implements TradingView's ta.tr(true) + ta.rma(src, length):

        tr[0]   = high[0] - low[0]
        tr[i]   = max(high[i]-low[i], |high[i]-close[i-1]|, |low[i]-close[i-1]|)

        rma[length-1] = SMA(tr, length)                          (seed)
        rma[i]        = (rma[i-1]*(length-1) + tr[i]) / length   for i > length-1

        atrP = rma / close * 100
    """
    df = df.copy()
    high = df["dp_high"].to_numpy()
    low = df["dp_low"].to_numpy()
    close = df["dp_close"].to_numpy()
    n = len(df)

    tr = [0.0] * n
    tr[0] = high[0] - low[0]
    for i in range(1, n):
        tr[i] = max(
            high[i] - low[i],
            abs(high[i] - close[i - 1]),
            abs(low[i] - close[i - 1]),
        )

    atr = [None] * n
    for i in range(n):
        if i < length - 1:
            atr[i] = None
        elif i == length - 1:
            atr[i] = sum(tr[0:length]) / length
        else:
            atr[i] = (atr[i - 1] * (length - 1) + tr[i]) / length

    atrp = [None if a is None else a / close[idx] * 100 for idx, a in enumerate(atr)]

    df["tr"] = tr
    df["atr"] = atr
    df["atrP"] = atrp
    return df
def compute_supertrend(df: pd.DataFrame, factor: float = ST_FACTOR) -> pd.DataFrame:
    """
    Adds 'st_direction', 'st_upTrend', and 'st_downTrend' columns.
    Requires df to already have an 'atr' column (from compute_tr_atr).
    Implements TradingView's ta.supertrend(factor, atrPeriod):

        hl2 = (high + low) / 2
        basicUpperBand = hl2 + factor * atr
        basicLowerBand = hl2 - factor * atr

        finalUpperBand[i] =
            (basicUpperBand[i] < finalUpperBand[i-1]) or (close[i-1] > finalUpperBand[i-1])
                ? basicUpperBand[i] : finalUpperBand[i-1]
        finalLowerBand[i] =
            (basicLowerBand[i] > finalLowerBand[i-1]) or (close[i-1] < finalLowerBand[i-1])
                ? basicLowerBand[i] : finalLowerBand[i-1]

        direction[i] =
            supertrend[i-1] == finalUpperBand[i-1]
                ? (close[i] > finalUpperBand[i] ? -1 : 1)
                : (close[i] < finalLowerBand[i] ? 1 : -1)

        supertrend[i] = direction[i] == -1 ? finalLowerBand[i] : finalUpperBand[i]
        st_upTrend    = direction < 0 ? supertrend : na
        st_downTrend  = direction < 0 ? na : supertrend
    """
    df = df.copy()
    high = df["dp_high"].to_numpy()
    low = df["dp_low"].to_numpy()
    close = df["dp_close"].to_numpy()
    atr = df["atr"].tolist()
    n = len(df)

    hl2 = (high + low) / 2.0

    basic_upper = [None] * n
    basic_lower = [None] * n
    final_upper = [None] * n
    final_lower = [None] * n
    supertrend = [None] * n
    direction = [None] * n

    for i in range(n):
        if _is_missing(atr[i]):
            continue
        basic_upper[i] = hl2[i] + factor * atr[i]
        basic_lower[i] = hl2[i] - factor * atr[i]

        prev = i - 1 if (i - 1 >= 0 and not _is_missing(atr[i - 1])) else None

        if prev is None:
            final_upper[i] = basic_upper[i]
            final_lower[i] = basic_lower[i]
            direction[i] = 1
        else:
            final_upper[i] = (
                basic_upper[i]
                if (basic_upper[i] < final_upper[prev] or close[prev] > final_upper[prev])
                else final_upper[prev]
            )
            final_lower[i] = (
                basic_lower[i]
                if (basic_lower[i] > final_lower[prev] or close[prev] < final_lower[prev])
                else final_lower[prev]
            )

            if supertrend[prev] == final_upper[prev]:
                direction[i] = -1 if close[i] > final_upper[i] else 1
            else:  # supertrend[prev] == final_lower[prev]
                direction[i] = 1 if close[i] < final_lower[i] else -1

        supertrend[i] = final_lower[i] if direction[i] == -1 else final_upper[i]

    st_up = [supertrend[i] if (direction[i] is not None and direction[i] < 0) else None for i in range(n)]
    st_down = [supertrend[i] if (direction[i] is not None and direction[i] >= 0) else None for i in range(n)]

    df["st_direction"] = direction
    df["st_upTrend"] = st_up
    df["st_downTrend"] = st_down
    return df
def compute_adx(df: pd.DataFrame, dilen: int = ATR_LENGTH, adxlen: int = ATR_LENGTH) -> pd.DataFrame:
    """
    Adds an 'adx' column. Requires df to already have a 'tr' column
    (from compute_tr_atr). Implements TradingView's dirmov()/adx():

        up   = ta.change(high)
        down = -ta.change(low)
        plusDM  = up > down and up > 0 ? up : 0     (na on first bar)
        minusDM = down > up and down > 0 ? down : 0  (na on first bar)

        truerange = ta.rma(tr, dilen)                (same as our 'atr' col)
        plus  = fixnan(100 * ta.rma(plusDM, dilen)  / truerange)
        minus = fixnan(100 * ta.rma(minusDM, dilen) / truerange)

        sum = plus + minus
        adx = 100 * ta.rma(|plus - minus| / (sum == 0 ? 1 : sum), adxlen)
    """
    df = df.copy()
    high = df["dp_high"].to_numpy()
    low = df["dp_low"].to_numpy()
    tr = df["tr"].tolist()
    n = len(df)

    up = [None] + [high[i] - high[i - 1] for i in range(1, n)]
    down = [None] + [low[i - 1] - low[i] for i in range(1, n)]

    # Round before comparing up vs down. A genuine tie (price moved by the
    # exact same tick-size amount in both directions) should give +DM=-DM=0,
    # but binary floating point can't represent most decimal prices exactly,
    # so `high[i]-high[i-1]` and `low[i-1]-low[i]` for a true tie can land
    # 1 ULP apart (e.g. 0.001000000000000112 vs 0.0009999999999998899)
    # purely from subtraction rounding -- with no rounding step, `up > down`
    # then resolves that 1-ULP noise as a real winner, one-sidedly favoring
    # plusDM over minusDM every time it happens. On a coarse-tick instrument
    # (NEAR trades in flat $0.001 increments) this occurs often enough to
    # inject a small but non-decaying excess into plusDM specifically,
    # confirmed against real TradingView +DM/-DM data: -DM matched exactly
    # while +DM carried a persistent bias traced to exactly this artifact.
    # Rounding to 10 decimal places is far finer than any real instrument's
    # tick size, so it only ever collapses floating-point noise, never a
    # genuine price difference.
    up_r = [None if u is None else round(u, 10) for u in up]
    down_r = [None if d is None else round(d, 10) for d in down]

    plus_dm = [0.0 if i == 0 else (up_r[i] if (up_r[i] > down_r[i] and up_r[i] > 0) else 0.0) for i in range(n)]
    minus_dm = [0.0 if i == 0 else (down_r[i] if (down_r[i] > up_r[i] and down_r[i] > 0) else 0.0) for i in range(n)]

    def rma(src, length):
        out = [None] * n
        for i in range(n):
            if i < length - 1:
                out[i] = None
            elif i == length - 1:
                out[i] = sum(src[0:length]) / length
            else:
                out[i] = (out[i - 1] * (length - 1) + src[i]) / length
        return out

    truerange = rma(tr, dilen)
    rma_plus_dm = rma(plus_dm, dilen)
    rma_minus_dm = rma(minus_dm, dilen)

    plus, minus = [None] * n, [None] * n
    last_plus, last_minus = None, None
    for i in range(n):
        raw_plus = None
        if not _is_missing(truerange[i]) and truerange[i] != 0 and not _is_missing(rma_plus_dm[i]):
            raw_plus = 100 * rma_plus_dm[i] / truerange[i]
        last_plus = raw_plus if raw_plus is not None else last_plus
        plus[i] = last_plus

        raw_minus = None
        if not _is_missing(truerange[i]) and truerange[i] != 0 and not _is_missing(rma_minus_dm[i]):
            raw_minus = 100 * rma_minus_dm[i] / truerange[i]
        last_minus = raw_minus if raw_minus is not None else last_minus
        minus[i] = last_minus

    dx = [None] * n
    for i in range(n):
        if plus[i] is not None and minus[i] is not None:
            s = plus[i] + minus[i]
            dx[i] = abs(plus[i] - minus[i]) / (1 if s == 0 else s)

    # rma(dx, adxlen) -- dx has a leading run of None, so seed once adxlen
    # consecutive non-None values are available
    adx = [None] * n
    first_dx = next((i for i, v in enumerate(dx) if v is not None), None)
    if first_dx is not None:
        for i in range(n):
            if i < first_dx + adxlen - 1:
                adx[i] = None
            elif i == first_dx + adxlen - 1:
                adx[i] = 100 * (sum(dx[first_dx:first_dx + adxlen]) / adxlen)
            else:
                prior = adx[i - 1] / 100
                adx[i] = 100 * ((prior * (adxlen - 1) + dx[i]) / adxlen)

    df["plusDI"] = plus
    df["minusDI"] = minus
    df["adx"] = adx
    return df
def compute_supertrend_pct(df: pd.DataFrame) -> pd.DataFrame:
    """
    Adds a 'pct' column. Requires df to already have 'st_direction',
    'st_upTrend', and 'st_downTrend' columns (from compute_supertrend).
    Implements the trade-simulation logic from _Supertrend.pine:

        firstValid = not na(supertrend) and na(supertrend[1])
        dirChange  = not na(direction[1]) and direction != direction[1]

        # entry: 2nd bar of the new run, priced at the flip bar's own close
        if firstValid[1] or dirChange[1]
            startPrice := close[1]

        # exit: on the *next* flip, priced at the prior bar's supertrend
        # (the trailing stop level that was just breached)
        if dirChange
            endPrice = supertrend[1]
            pct = (endPrice - startPrice) / startPrice * 100
                  * (direction[1] < 0 ? 1 : -1)   # uptrend exit: +, downtrend exit: -
            pctPlot := pct   # "var" semantics: holds this value on all
                              # subsequent bars until the next dirChange
    """
    df = df.copy()
    n = len(df)
    close     = df["dp_close"].to_numpy()
    direction = df["st_direction"].tolist()
    st_up     = df["st_upTrend"].tolist()
    st_down   = df["st_downTrend"].tolist()
    # reconstruct the single combined supertrend line (ta.supertrend's
    # `supertrend`), since compute_supertrend already split it into the
    # two separate up/down columns
    supertrend = [st_up[i] if not _is_missing(st_up[i]) else st_down[i] for i in range(n)]

    first_valid = [False] * n
    dir_change = [False] * n
    for i in range(n):
        first_valid[i] = (not _is_missing(supertrend[i])) and (i == 0 or _is_missing(supertrend[i - 1]))
        dir_change[i] = (i > 0) and (not _is_missing(direction[i - 1])) and (direction[i] != direction[i - 1])

    start_price = None
    pct_plot = None
    pct_col = [None] * n

    for i in range(n):
        if i >= 1 and (first_valid[i - 1] or dir_change[i - 1]):
            start_price = close[i - 1]
        if dir_change[i]:
            end_price = supertrend[i - 1]
            if start_price is not None and not _is_missing(end_price):
                sign = 1 if direction[i - 1] < 0 else -1
                pct_plot = (end_price - start_price) / start_price * 100 * sign
        pct_col[i] = pct_plot

    df["pct"] = pct_col
    return df
def compute_supertrend_pct_alpha(df: pd.DataFrame) -> pd.DataFrame:
    """
    Adds a 'pct_alpha' column. Requires df to already have 'st_direction',
    'st_upTrend', and 'st_downTrend' columns (from compute_supertrend).

    Same entry logic as compute_supertrend_pct (2nd bar of the new run,
    priced at the flip bar's own close). But instead of always waiting for
    the *next* close-based flip, this exits the run the moment price wicks
    through the current Supertrend stop line intrabar:

        long run:  low[i]  <= st_upTrend[i]    -> stopped out at st_upTrend[i]
        short run: high[i] >= st_downTrend[i]  -> stopped out at st_downTrend[i]

    This check only applies on bars where the official (close-based)
    direction has NOT yet flipped (dirChange[i] is False) -- on the actual
    flip bar itself, direction[i] has already switched to the new trend, so
    st_upTrend[i]/st_downTrend[i] no longer describe the run that's ending;
    the standard close-based exit (identical to compute_supertrend_pct)
    already handles that bar correctly.

    There is 0 or 1 pct_alpha value per run: once a run's outcome is
    determined (either by an early wick or by the eventual real flip),
    it is never overwritten again until the next run starts. Most runs
    never wick through their own stop before the real flip, so pct_alpha
    equals pct in the common case; they differ only on runs where a wick
    closed the trade earlier than the close-based flip would have.
    """
    df = df.copy()
    n = len(df)
    close = df["dp_close"].to_numpy()
    low = df["dp_low"].to_numpy()
    high = df["dp_high"].to_numpy()
    direction = df["st_direction"].tolist()
    st_up = df["st_upTrend"].tolist()
    st_down = df["st_downTrend"].tolist()
    supertrend = [st_up[i] if not _is_missing(st_up[i]) else st_down[i] for i in range(n)]

    first_valid = [False] * n
    dir_change = [False] * n
    for i in range(n):
        first_valid[i] = (not _is_missing(supertrend[i])) and (i == 0 or _is_missing(supertrend[i - 1]))
        dir_change[i] = (i > 0) and (not _is_missing(direction[i - 1])) and (direction[i] != direction[i - 1])

    start_price = None
    run_closed = True  # no active run before the first entry
    pct_alpha_plot = None
    pct_alpha_col = [None] * n

    for i in range(n):
        # entry: same trigger and price as compute_supertrend_pct
        if i >= 1 and (first_valid[i - 1] or dir_change[i - 1]):
            start_price = close[i - 1]
            run_closed = False
            pct_alpha_plot = None  # reset for the new run

        # early wick-based exit -- skip on the flip bar itself, since
        # direction[i]/st_upTrend[i]/st_downTrend[i] already reflect the
        # NEW trend there, not the run that's ending
        if (not dir_change[i]) and (not run_closed) and start_price is not None and not _is_missing(direction[i]):
            if direction[i] < 0:  # long / uptrend run
                level = st_up[i]
                if not _is_missing(level) and low[i] <= level:
                    pct_alpha_plot = (level - start_price) / start_price * 100 * 1
                    run_closed = True
            else:  # short / downtrend run
                level = st_down[i]
                if not _is_missing(level) and high[i] >= level:
                    pct_alpha_plot = (level - start_price) / start_price * 100 * -1
                    run_closed = True

        ## # standard close-based exit, only if this run hasn't already been           ## I want None in pct_alpha if it never closed early by a wick
        ## # closed early by a wick                                                    ## I want None in pct_alpha if it never closed early by a wick
        ## if dir_change[i] and not run_closed:                                        ## I want None in pct_alpha if it never closed early by a wick
        ##     end_price = supertrend[i - 1]                                           ## I want None in pct_alpha if it never closed early by a wick
        ##     if start_price is not None and not _is_missing(end_price):              ## I want None in pct_alpha if it never closed early by a wick
        ##      sign = 1 if direction[i - 1] < 0 else -1                               ## I want None in pct_alpha if it never closed early by a wick
        ##      pct_alpha_plot = (end_price - start_price) / start_price * 100 * sign  ## I want None in pct_alpha if it never closed early by a wick
        ##     run_closed = True                                                       ## I want None in pct_alpha if it never closed early by a wick
        
        pct_alpha_col[i] = pct_alpha_plot

    df["pct_alpha"] = pct_alpha_col
    return df
def compute_supertrend_pct_omega(df: pd.DataFrame) -> pd.DataFrame:
    """
    Adds a 'pct_omega' column.

    Uses the same run-entry logic as compute_supertrend_pct:
      - entry is the close of the flip bar                       ==>yes
      - the run begins on the following bar                      ==>yes

    The run's exit is the close of the last bar before the next
    Supertrend direction change.                                 ==>no, that woudl be pct, not pct_omega

    pct_omega is stored only on that final bar of the run.       ==>?
    This is a hindsight/backtesting metric.                      ==>?
    """
    df = df.copy()
    n = len(df)

    close = df["dp_close"].to_numpy()
    direction = df["st_direction"].tolist()
    supertrend = [
        df["st_upTrend"].iloc[i]
        if not _is_missing(df["st_upTrend"].iloc[i])
        else df["st_downTrend"].iloc[i]
        for i in range(n)
    ]

    first_valid = [False] * n
    dir_change = [False] * n

    for i in range(n):
        first_valid[i] = (
            not _is_missing(supertrend[i])
            and (i == 0 or _is_missing(supertrend[i - 1]))
        )

        dir_change[i] = (
            i > 0
            and not _is_missing(direction[i - 1])
            and direction[i] != direction[i - 1]
        )

    pct_omega_col = [None] * n
    start_price = None

    for i in range(n):
        # Entry: same as compute_supertrend_pct.
        if i >= 1 and (first_valid[i - 1] or dir_change[i - 1]):
            start_price = close[i - 1]

        # Traditional close-based ST exit:                    ==>yes
        # the flip bar's close is the exit price.             ==>yes
        if dir_change[i]:
            end_price = close[i]

            if start_price is not None and not _is_missing(end_price):
                sign = 1 if direction[i - 1] < 0 else -1
                pct_omega_col[i] = (
                    (end_price - start_price) / start_price * 100 * sign
                )

    df["pct_omega"] = pct_omega_col
    return df
def compute_ema(df: pd.DataFrame, length: int = EMA_LENGTH, col: str = "dp_close", out_col: str = "ema200") -> pd.DataFrame:
    """
    Adds an EMA column matching TradingView's ta.ema(source, length):

        alpha  = 2 / (length + 1)
        ema[0] = source[0]                              (seed = first value itself)
        ema[i] = alpha * source[i] + (1 - alpha) * ema[i-1]

    Note the seed differs from ta.rma: rma seeds with an SMA of the first
    `length` bars, but ema seeds with just the very first bar's value. This
    also means ema needs noticeably MORE lead-in than atr/supertrend/adx to
    converge to the same tolerance -- confirmed by measuring its decay rate
    at (1 - alpha), e.g. ~0.990050 for length=200, vs ~0.9286 (13/14) for a
    14-period rma. For a 200-length EMA, ~1300+ gap-free lead-in bars are
    needed to get the residual under 0.00005; LOOKBACK_BARS=1000 alone
    leaves a small (~0.001 on a ~$65k price, ~1.7e-8 relative) residual.
    """
    df = df.copy()
    src = df[col].to_numpy()
    n = len(df)
    alpha = 2 / (length + 1)

    ema = [None] * n
    if n > 0:
        ema[0] = src[0]
        for i in range(1, n):
            ema[i] = alpha * src[i] + (1 - alpha) * ema[i - 1]

    df[out_col] = ema
    return df
def check_gap_free(df: pd.DataFrame, ts_col: str = "in_spacetime", freq_seconds: int = 60):
    """
    Raises if there are any missing bars in the range. `in_spacetime` is
    assumed to be a unix-epoch-seconds column (as in the sample schema).

    This checks that the underlying TABLE has a row for every calendar
    minute -- it intentionally runs BEFORE drop_zero_volume_bars(), and is
    unaffected by that filtering. A minute with dp_volume == 0 still counts
    as "present" here; what this catches is a minute with NO row at all,
    which would mean data was actually lost, not just quiet.
    """
    diffs = df[ts_col].diff().dropna()
    bad = diffs[diffs != freq_seconds]
    if not bad.empty:
        bad_idx = bad.index
        gap_info = [(df.loc[i - 1, ts_col], df.loc[i, ts_col]) for i in bad_idx]
        raise ValueError(
            f"Gaps found in data -- atrP/Supertrend will not match TradingView closely. "
            f"Missing bars between: {gap_info}"
        )
def drop_zero_volume_bars(df: pd.DataFrame, volume_col: str = "dp_volume") -> pd.DataFrame:
    """
    Drops bars with zero trading volume, so the recursive indicators
    (ta.rma/ta.ema/Supertrend/adx) step from one REAL trade to the next --
    matching TradingView's own behavior, which simply does not draw a bar
    for a minute with no trades, rather than inserting a flat
    open=high=low=close placeholder the way many OHLCV pipelines do.

    On illiquid symbols this matters a lot: every dropped/kept bar shifts
    how many steps each recursive calculation has taken, so a series that
    is "calendar-complete" (one row per minute, per check_gap_free) can
    still diverge sharply from TradingView if it includes synthetic
    no-trade candles that TradingView's own chart never had.

    The very first row is always kept regardless of its volume, since it's
    needed as the TR/EMA seed value and has no prior close to fall back on.

    IMPORTANT: run this AFTER check_gap_free (which verifies the table
    itself has no missing calendar minutes), not instead of it -- this
    function creates calendar gaps on purpose; check_gap_free existing
    beforehand is what tells you those gaps are real zero-volume minutes
    and not lost data.
    """
    df = df.reset_index(drop=True)
    if df.empty:
        return df
    keep = df[volume_col] != 0
    keep.iloc[0] = True
    return df[keep].reset_index(drop=True)
def _fetch_candles(table: str, symbol: str, start: str, end: str, lookback_bars: int) -> pd.DataFrame:
    """Runs the buffered query against Postgres via psycopg 3 and returns a DataFrame."""
    query = f"""
        SELECT in_spacetime, dp_lastclose, dp_open, dp_high, dp_low,
               dp_close, dp_volume, dp_turnover, vc_symbol
        FROM {table}
        WHERE vc_symbol = %(symbol)s
          AND in_spacetime >= extract(epoch FROM (%(start_ts)s::timestamptz - (%(lookback_min)s || ' minutes')::interval))
          AND in_spacetime <= extract(epoch FROM %(end_ts)s::timestamptz)
        ORDER BY in_spacetime ASC
    """
    params = {
        "symbol": symbol,
        "start_ts": start,
        "end_ts": end,
        "lookback_min": lookback_bars,
    }

    with connection.cursor() as cur:
        cur.execute(query, params)
        colnames = [desc.name for desc in cur.description]
        rows = cur.fetchall()

    return pd.DataFrame(rows, columns=colnames)
def _diagnose_empty_result(table: str, symbol: str, start: str, end: str, lookback_bars: int) -> str:
    """
    Builds a detailed error message when a query returns 0 rows. An empty
    result is silent about *why* -- wrong symbol, an out-of-range date
    window, and swapped start/end all look identical from the outside.
    Runs a couple of cheap follow-up queries to narrow it down.
    """
    start_ts = pd.Timestamp(start)
    end_ts = pd.Timestamp(end)
    lookback_start_ts = start_ts - pd.Timedelta(minutes=lookback_bars)

    lines = [
        "No rows returned for this query:",
        f"  table            = {table}",
        f"  symbol           = {symbol!r}",
        f"  requested start  = {start}",
        f"  requested end    = {end}",
        f"  lookback_bars    = {lookback_bars}",
        f"  actual queried range = [{lookback_start_ts} , {end_ts}]  (lookback-adjusted start -> end)",
    ]

    if start_ts > end_ts:
        lines.append(
            "  !! start is AFTER end -- the WHERE clause is self-contradictory and will "
            "always return 0 rows regardless of what data exists. Check for swapped arguments."
        )
        return "\n".join(lines)

    # cheap follow-up queries to narrow down symbol vs. date-range as the cause
    try:
        with connection.cursor() as cur:
            cur.execute(f"SELECT 1 FROM {table} WHERE vc_symbol = %(symbol)s LIMIT 1", {"symbol": symbol})
            symbol_exists = cur.fetchone() is not None

            cur.execute(
                f"SELECT min(in_spacetime), max(in_spacetime) FROM {table} WHERE vc_symbol = %(symbol)s",
                {"symbol": symbol},
            )
            row = cur.fetchone()
            min_epoch, max_epoch = row if row else (None, None)
    except Exception as diag_err:  # don't let diagnostics mask the original problem
        lines.append(f"  (could not run follow-up diagnostics: {diag_err})")
        return "\n".join(lines)

    if not symbol_exists:
        lines.append(f"  !! No rows at all for symbol={symbol!r} in {table} -- check spelling/case.")
    elif min_epoch is not None:
        available_start = pd.Timestamp(min_epoch, unit="s", tz="UTC")
        available_end = pd.Timestamp(max_epoch, unit="s", tz="UTC")
        lines.append(f"  {symbol} data available in {table}: [{available_start} , {available_end}]")
        lines.append("  !! Your requested (lookback-adjusted) range falls outside that available data.")

    return "\n".join(lines)
def get_indicators(
    table: str,
    symbol: str,
    start: str,
    end: str,
    lookback_bars: int = LOOKBACK_BARS,
    ema_lookback_bars: int = EMA_LOOKBACK_BARS,
    adx_lookback_bars: int = ADX_LOOKBACK_BARS,
    atr_length: int = ATR_LENGTH,
    st_factor: float = ST_FACTOR,
    ema_length: int = EMA_LENGTH,
    validate_gap_free: bool = True,
    mirror_tv_gaps: bool = True,
    reindex_full_grid: bool = False,
) -> pd.DataFrame:
    """
    Pulls enough 1-minute candles before `start` to seed every indicator
    accurately, computes tr/atr/atrP/st_upTrend/st_downTrend/pct/adx/ema200
    over the full buffered range, then trims the result back down to
    [start, end] before returning.

    `ema_lookback_bars` defaults larger than `lookback_bars` because
    ta.ema seeds from a single bar (not an SMA like ta.rma), so it decays
    much more slowly. `adx_lookback_bars` defaults larger still, since adx's
    nested rma-of-a-ratio can transiently amplify residual error by 1000x+
    during choppy/low-trend stretches -- unlike atrP/Supertrend/ema, it has
    no guaranteed convergence bound, so a bigger buffer is a mitigation to
    test empirically, not a proven fix. The actual fetch uses whichever of
    the three lookback settings is largest, so every indicator gets as much
    history as it needs from one query.

    `mirror_tv_gaps` (default True): drops zero-volume bars before running
    any indicator math, via drop_zero_volume_bars(). TradingView doesn't
    draw a bar for a minute with no trades; if your table inserts a flat
    open=high=low=close placeholder for those minutes instead, the two bar
    sequences fall out of sync and every recursive indicator (rma/ema/
    Supertrend/adx) diverges -- not from insufficient lookback, but because
    they're stepping through a different number of bars to reach the same
    calendar timestamp. This matters most on illiquid symbols; it's a
    no-op on symbols that trade every single minute (dp_volume never 0),
    which is why it defaults on.

    `reindex_full_grid` (default False): when mirror_tv_gaps drops bars,
    the returned frame by default only contains the real (traded) minutes
    within [start, end] -- exactly TradingView's own bar sequence. Set this
    True to forward-fill the computed indicator values back onto the full
    one-row-per-calendar-minute grid instead (useful if something
    downstream expects a value for every minute), at the cost of no longer
    matching TradingView's bar count/index one-to-one.
    """
    fetch_lookback = max(lookback_bars, ema_lookback_bars, adx_lookback_bars)
    df = _fetch_candles(table, symbol, start, end, fetch_lookback)

    if df.empty:
        raise ValueError(_diagnose_empty_result(table, symbol, start, end, fetch_lookback))

    for c in ["dp_lastclose", "dp_open", "dp_high", "dp_low", "dp_close", "dp_volume", "dp_turnover"]:
        df[c] = df[c].astype(float)
    df["in_spacetime"] = df["in_spacetime"].astype(float)

    if validate_gap_free:
        check_gap_free(df)  # must run BEFORE dropping zero-volume bars -- see docstring

    full_grid_epochs = df["in_spacetime"].copy() if reindex_full_grid else None

    if mirror_tv_gaps:
        df = drop_zero_volume_bars(df)

    df = compute_tr_atr(df, length=atr_length)
    df = compute_supertrend(df, factor=st_factor)
    df = compute_supertrend_pct(df)
    df = compute_supertrend_pct_alpha(df)
    df = compute_supertrend_pct_omega(df)
    df = compute_adx(df, dilen=atr_length, adxlen=atr_length)
    df = compute_ema(df, length=ema_length, out_col="ema200")
    if reindex_full_grid:
        df = df.set_index("in_spacetime").reindex(full_grid_epochs).ffill().reset_index()

    # trim back down to the requested window now that everything has "warmed up"
    start_epoch = pd.Timestamp(start).timestamp()
    end_epoch = pd.Timestamp(end).timestamp()
    result = df[(df["in_spacetime"] >= start_epoch) & (df["in_spacetime"] <= end_epoch)].reset_index(drop=True)

    return result

def _save_indicators(df: pd.DataFrame, out_path: str | Path) -> None:
    """Format and write the standard column subset used by the downstream pipeline."""
    df = df.copy()
    df["ts_formatted"] = pd.to_datetime(df["in_spacetime"], unit="s").dt.strftime("%Y-%m-%d %H:%M")
    df = df[
        ["in_spacetime", "ts_formatted"]
        + [c for c in df.columns if c not in ("in_spacetime", "ts_formatted")]
    ]
    df["in_spacetime"] = df["in_spacetime"].astype("int64")

    cols = [
        "ts_formatted",
        "dp_open", "dp_high", "dp_low", "dp_close", "dp_volume",
        "st_upTrend", "st_downTrend",
        "pct", "pct_alpha", "pct_omega",
        "atrP", "adx",
        "ema200",
    ]
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, columns=cols, index=False)
    print(f"Saved {len(df)} rows to {out_path}")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Compute atrP / Supertrend / ADX / EMA200 from Postgres and write pg_*.csv"
    )
    parser.add_argument("--coin",  required=True, help="Root ticker (e.g. PUMP). Full DB symbol is resolved via fn_phemexSymbolFromTVsymbol(coin)")
    parser.add_argument("--start", required=True, help='e.g. "2026-07-20 11:00"')
    parser.add_argument("--end",   required=True, help='e.g. "2026-08-19 17:19"')
    parser.add_argument("--out",   required=True, help="Full path for the output pg_*.csv")
    parser.add_argument(
        "--table",
        default="tb_ohlcv_phemex_usdt_1m",
        help="Postgres OHLCV table name",
    )
    args = parser.parse_args()

    # coin is the clean root; resolve the full exchange symbol needed by the DB
    symbol = fn_phemexSymbolFromTVsymbol(args.coin)
    print(f"[atrp] coin={args.coin}  symbol={symbol}  {args.start} -> {args.end}")
    df = get_indicators(
        table=args.table,
        symbol=symbol,
        start=args.start,
        end=args.end,
    )
    _save_indicators(df, args.out)
