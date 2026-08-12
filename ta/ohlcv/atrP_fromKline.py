import pandas as pd
import numpy as np
import psycopg
from datetime import datetime, timezone

from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))
import config_ta
connection = psycopg.connect(
    user     = config_ta.DB_USER,
    password = config_ta.DB_PASS,
    host     = config_ta.DB_HOST,
    port     = config_ta.DB_PORT,
    dbname   = config_ta.DB_NAME  
)

def calculate_tv_atr_percent(high, low, close, length=14):
    """
    Calculates ATR% exactly like TradingView's Pine Script:
    atr = ta.rma(ta.tr(true), 14)
    atrP = atr / close * 100
    """
    n = len(close)
    tr = np.zeros(n)
    rma = np.zeros(n)
    atr_p = np.zeros(n)
    
    # 1. True Range with handle_na = True
    tr = high - low
    for i in range(1, n):
        hl = high[i] - low[i]
        h_pc = abs(high[i] - close[i-1])
        l_pc = abs(low[i] - close[i-1])
        tr[i] = max(hl, h_pc, l_pc)
        
    # 2. Relative Moving Average (RMA)
    alpha = 1.0 / length
    for i in range(n):
        if i < length - 1:
            rma[i] = np.nan
        elif i == length - 1:
            rma[i] = np.mean(tr[:length])
        else:
            rma[i] = (alpha * tr[i]) + ((1.0 - alpha) * rma[i-1])
            
    # 3. Compute ATR% 
    for i in range(n):
        if np.isnan(rma[i]):
            atr_p[i] = np.nan
        else:
            atr_p[i] = (rma[i] / close[i]) * 100
            
    return atr_p

def fetch_dataframe_with_atr_p(symbol, start_date, length=14, warmup_bars=300):
    # start_date = int(datetime.fromisoformat(start_date).replace(tzinfo=timezone.utc).timestamp())
    start_dt = datetime.fromisoformat(start_date).replace(tzinfo=timezone.utc)
    start_timestamp = int(start_dt.timestamp())
    """
    Queries Postgres, handles the 300-bar warmup period, and returns
    the DataFrame with an accurate TradingView-matched atrP column.
    """
    # SQL query fetches 300 bars before the required start_date to warm up the RMA
    query = """
        WITH TargetData AS (
            SELECT in_spacetime, dp_high, dp_low, dp_close, vc_symbol
            FROM tb_ohlcv_phemex_usdt_1m
            WHERE vc_symbol = %s AND in_spacetime >= %s
        ),
        WarmupData AS (
            SELECT in_spacetime, dp_high, dp_low, dp_close, vc_symbol
            FROM tb_ohlcv_phemex_usdt_1m
            WHERE vc_symbol = %s AND in_spacetime < %s
            ORDER BY in_spacetime DESC
            LIMIT %s
        ),
        CombinedData AS (
            SELECT * FROM TargetData
            UNION ALL
            SELECT * FROM WarmupData
        )
        SELECT * FROM CombinedData
        ORDER BY in_spacetime ASC;
    """
    
    # Establish connection and load data
    params = (symbol, start_timestamp, symbol, start_timestamp, warmup_bars)


    with connection.cursor() as cursor:
        cursor.execute(query, params)
        columns = [col.name for col in cursor.description]
        df = pd.DataFrame(cursor.fetchall(), columns=columns)

    # Convert columns to float numpy arrays for calculation speed
    high = df['dp_high'].to_numpy(dtype=float)
    low = df['dp_low'].to_numpy(dtype=float)
    close = df['dp_close'].to_numpy(dtype=float)
    
    # Run the TradingView math engine
    df['atrP'] = calculate_tv_atr_percent(high, low, close, length=length)
    
    # Optional: Filter out the 300 warmup bars if you only want the target window
    # df = df[df['in_spacetime'] >= pd.to_datetime(start_date)].reset_index(drop=True)
    df = df[df['in_spacetime'] >= start_timestamp].reset_index(drop=True)
    
    # add a formatted col for easy data read
    df.insert(
        1,
        'in_spacetime_formatted',
        pd.to_datetime(df['in_spacetime'], unit='s', utc=True).dt.strftime('%Y-%m-%d %H:%M')
    )
    
    return df

# Fetch accurate ATR% for Apple starting from a specific point
df_result = fetch_dataframe_with_atr_p(
    symbol="TSTUSDT", 
    start_date="2026-08-01"
)

# start_date       = "2026-08-01"       ← human-readable string
# start_dt         = datetime object    ← useful if needed elsewhere
# start_timestamp  = Unix timestamp     ← what your PostgreSQL column expects

print(df_result[['in_spacetime', 'in_spacetime_formatted', 'dp_close', 'atrP']].tail(50))
