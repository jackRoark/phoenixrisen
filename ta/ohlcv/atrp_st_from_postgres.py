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
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_placeOrderLoop'))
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
    plus_dm = [0.0 if i == 0 else (up[i] if (up[i] > down[i] and up[i] > 0) else 0.0) for i in range(n)]
    minus_dm = [0.0 if i == 0 else (down[i] if (down[i] > up[i] and down[i] > 0) else 0.0) for i in range(n)]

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
    Adds a 'pct_alpha' column.

    Requires df to already have:
        'st_direction', 'st_upTrend', and 'st_downTrend'
    columns from compute_supertrend().

    The run START logic is identical to compute_supertrend_pct():

        - The entry price is the close of the flip bar.
        - That entry becomes active on the following bar.

    The run EXIT logic differs:

        - Long run:
            exit immediately when the bar's low touches/crosses
            the active Supertrend price:
                low <= st_upTrend

        - Short run:
            exit immediately when the bar's high touches/crosses
            the active Supertrend price:
                high >= st_downTrend

        - Exit price is the Supertrend price that was crossed.

    If no wick crosses the Supertrend before the normal direction
    change, the run exits exactly as compute_supertrend_pct():
        endPrice = supertrend[prior bar]

    Once an alpha exit occurs, the run is considered complete.
    pct_alpha holds the resulting percentage until the next run's
    result is recorded, matching the persistent/var behavior of pct.
    """
    df = df.copy()
    n = len(df)

    high = df["dp_high"].to_numpy()
    low = df["dp_low"].to_numpy()
    close = df["dp_close"].to_numpy()

    direction = df["st_direction"].tolist()
    st_up = df["st_upTrend"].tolist()
    st_down = df["st_downTrend"].tolist()

    # Reconstruct the combined Supertrend line.
    supertrend = [
        st_up[i] if not _is_missing(st_up[i]) else st_down[i]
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

    start_price = None
    run_direction = None
    run_active = False

    pct_alpha_plot = None
    pct_alpha_col = [None] * n

    for i in range(n):

        # ------------------------------------------------------------
        # Start a new run.
        #
        # Same start logic as compute_supertrend_pct():
        # the run's entry price is the close of the flip bar,
        # and becomes active on the following bar.
        # ------------------------------------------------------------
        if i >= 1 and (first_valid[i - 1] or dir_change[i - 1]):
            start_price = close[i - 1]
            run_direction = direction[i - 1]
            run_active = start_price is not None

        if run_active and start_price is not None:

            # --------------------------------------------------------
            # First, check for a wick-based alpha exit.
            #
            # We only test the ST belonging to the CURRENT run.
            # Therefore:
            #
            #   long  -> current st_upTrend
            #   short -> current st_downTrend
            #
            # A direction flip is handled separately below because
            # the current bar's ST has already switched to the new
            # direction.
            # --------------------------------------------------------
            alpha_exit = False
            end_price = None

            if run_direction < 0:
                # Long run: wick touches/crosses trailing ST.
                if not _is_missing(st_up[i]) and low[i] <= st_up[i]:
                    alpha_exit = True
                    end_price = st_up[i]

            else:
                # Short run: wick touches/crosses trailing ST.
                if not _is_missing(st_down[i]) and high[i] >= st_down[i]:
                    alpha_exit = True
                    end_price = st_down[i]

            if alpha_exit:
                sign = 1 if run_direction < 0 else -1

                pct_alpha_plot = (
                    (end_price - start_price)
                    / start_price
                    * 100
                    * sign
                )

                run_active = False

            # --------------------------------------------------------
            # No wick exit occurred.
            #
            # If the direction flips, this is the normal Supertrend
            # exit. The old run's ST is the PRIOR bar's ST, exactly
            # as compute_supertrend_pct() does.
            # --------------------------------------------------------
            elif dir_change[i]:

                end_price = supertrend[i - 1]

                if not _is_missing(end_price):
                    sign = 1 if run_direction < 0 else -1

                    pct_alpha_plot = (
                        (end_price - start_price)
                        / start_price
                        * 100
                        * sign
                    )

                run_active = False

        pct_alpha_col[i] = pct_alpha_plot

    df["pct_alpha"] = pct_alpha_col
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
def get_indicators(
    table: str,
    symbol: str,
    start: str,
    end: str,
    lookback_bars: int = LOOKBACK_BARS,
    ema_lookback_bars: int = EMA_LOOKBACK_BARS,
    atr_length: int = ATR_LENGTH,
    st_factor: float = ST_FACTOR,
    ema_length: int = EMA_LENGTH,
    validate_gap_free: bool = True,
) -> pd.DataFrame:
    """
    Pulls enough 1-minute candles before `start` to seed every indicator
    accurately, computes tr/atr/atrP/st_upTrend/st_downTrend/pct/adx/ema200
    over the full buffered range, then trims the result back down to
    [start, end] before returning.

    `ema_lookback_bars` defaults larger than `lookback_bars` because
    ta.ema seeds from a single bar (not an SMA like ta.rma), so it decays
    much more slowly -- the actual fetch uses whichever of the two is
    larger, so every indicator gets as much history as it needs from one
    query.
    """
    fetch_lookback = max(lookback_bars, ema_lookback_bars)
    df = _fetch_candles(table, symbol, start, end, fetch_lookback)

    if df.empty:
        raise ValueError("No rows returned -- check symbol/date range/table name.")

    for c in ["dp_lastclose", "dp_open", "dp_high", "dp_low", "dp_close", "dp_volume", "dp_turnover"]:
        df[c] = df[c].astype(float)
    df["in_spacetime"] = df["in_spacetime"].astype(float)

    if validate_gap_free:
        check_gap_free(df)

    df = compute_tr_atr(df, length=atr_length)
    df = compute_supertrend(df, factor=st_factor)
    df = compute_supertrend_pct(df)
    df = compute_supertrend_pct_alpha(df)
    df = compute_adx(df, dilen=atr_length, adxlen=atr_length)
    df = compute_ema(df, length=ema_length, out_col="ema200")

    # trim back down to the requested window now that RMA/Supertrend, etc has "warmed up"
    start_epoch = pd.Timestamp(start).timestamp()
    end_epoch = pd.Timestamp(end).timestamp()
    result = df[(df["in_spacetime"] >= start_epoch) & (df["in_spacetime"] <= end_epoch)].reset_index(drop=True)

    return result

if __name__ == "__main__":
    coin       = "near".upper()
    date_start = "2026-07-20 11:00"
    date_end   = "2026-08-19 17:19"
    fileName = fr"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\csvs_pg\pg_{coin}_{date_start[2:4]}{date_start[5:7]}{date_start[8:10]}_{date_start[11:13]}{date_start[14:16]}__{date_end[2:4]}{date_end[5:7]}{date_end[8:10]}_{date_end[11:13]}{date_end[14:16]}.csv"

    # Example usage -- update table/symbol/dates for your environment
    df = get_indicators(
        table  = "tb_ohlcv_phemex_usdt_1m",
        symbol = fn_phemexSymbolFromTVsymbol(coin),
        start  = date_start,
        end    = date_end,
    )
    
    # Add formatted time column
    df['ts_formatted'] = pd.to_datetime(df['in_spacetime'], unit='s').dt.strftime('%Y-%m-%d %H:%M')
    # Reorder to place it right after in_spacetime
    df = df[['in_spacetime', 'ts_formatted'] + [col for col in df.columns if col not in ['in_spacetime', 'ts_formatted']]]
    # was dispalying in scientific notation, now whole 10-char displays
    df['in_spacetime'] = df['in_spacetime'].astype('int64')
    
    # col_list = df.columns.tolist()
    # print(col_list)
    # in_spacetime	ts_formatted	dp_lastclose    dp_open         dp_high     dp_low
    # dp_close	    dp_volume	    dp_turnover     vc_symbol       tr          atr
    # atrP	        st_direction	st_upTrend      st_downTrend	pct	        
    # plusDI          minusDI	        adx	            ema200
    # print(df[["in_spacetime", "ts_formatted", "st_upTrend", "st_downTrend", "dp_close", "atrP", "pct", "adx", "ema200"]])
    # df.to_csv(r'C:\temp\pg.csv', index=False)
    cols = [
    "in_spacetime","ts_formatted","dp_close",
    "st_upTrend","st_downTrend",
    "atrP","pct","pct_alpha","adx","ema200",
    ]

    print(df[cols])
    df.to_csv(fileName, columns=cols, index=False)
    print(f"Saved {len(df)} rows to {fileName}")