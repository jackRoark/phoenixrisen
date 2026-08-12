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
  1. TR/RMA/Supertrend are recursive, infinite-memory calculations -- to
     match TradingView to within ~1e-9, pull a gap-free lead-in buffer
     BEFORE your window of interest (120 one-minute bars was proven
     sufficient for way beyond 4-decimal-place accuracy in testing).
  2. There must be NO missing candles anywhere in the queried range
     (lead-in + window). Gaps reintroduce error that takes ~100+ bars
     to decay back out.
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
LOOKBACK_BARS = 120  # gap-free 1-min bars to pull before `start`, for seed accuracy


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
    atr_length: int = ATR_LENGTH,
    st_factor: float = ST_FACTOR,
    validate_gap_free: bool = True,
) -> pd.DataFrame:
    """
    Pulls `lookback_bars` of 1-minute candles before `start` (for RMA/Supertrend
    seed accuracy), computes tr/atr/atrP/st_upTrend/st_downTrend over the full
    buffered range, then trims the result back down to [start, end] before
    returning.
    """
    df = _fetch_candles(table, symbol, start, end, lookback_bars)

    if df.empty:
        raise ValueError("No rows returned -- check symbol/date range/table name.")

    for c in ["dp_lastclose", "dp_open", "dp_high", "dp_low", "dp_close", "dp_volume", "dp_turnover"]:
        df[c] = df[c].astype(float)
    df["in_spacetime"] = df["in_spacetime"].astype(float)

    if validate_gap_free:
        check_gap_free(df)

    df = compute_tr_atr(df, length=atr_length)
    df = compute_supertrend(df, factor=st_factor)

    # trim back down to the requested window now that RMA/Supertrend has "warmed up"
    start_epoch = pd.Timestamp(start).timestamp()
    end_epoch = pd.Timestamp(end).timestamp()
    result = df[(df["in_spacetime"] >= start_epoch) & (df["in_spacetime"] <= end_epoch)].reset_index(drop=True)

    return result


if __name__ == "__main__":
    # Example usage -- update table/symbol/dates for your environment
    df = get_indicators(
        table="tb_ohlcv_phemex_usdt_1m",
        symbol="TSTUSDT",
        start="2026-08-10 13:27:00+00",
        end="2026-08-10 14:09:00+00",
    )
    
    # Add formatted time column
    df['ts_formatted'] = pd.to_datetime(df['in_spacetime'], unit='s').dt.strftime('%Y-%m-%d %H:%M')
    # Reorder to place it right after in_spacetime
    df = df[['in_spacetime', 'ts_formatted'] + [col for col in df.columns if col not in ['in_spacetime', 'ts_formatted']]]

    df['in_spacetime'] = df['in_spacetime'].astype('int64')


    print(df[["in_spacetime", "ts_formatted", "dp_close", "atrP", "st_upTrend", "st_downTrend"]])