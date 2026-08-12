import pandas as pd
import numpy as np
import psycopg

connection = psycopg.connect(
    user     = config_ta.DB_USER,
    password = config_ta.DB_PASS,
    host     = config_ta.DB_HOST,
    port     = config_ta.DB_PORT,
    dbname   = config_ta.DB_NAME   # note: parameter name is "dbname" in Psycopg 3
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

def fetch_dataframe_with_atr_p(symbol, start_date, conn_params, length=14, warmup_bars=300):
    """
    Queries Postgres, handles the 300-bar warmup period, and returns
    the DataFrame with an accurate TradingView-matched atrP column.
    """
    # SQL query fetches 300 bars before the required start_date to warm up the RMA
    query = """
        WITH TargetData AS (
            SELECT in_spacetime, dp_high, dp_low, dp_close, vc_symbol
            FROM your_table_name
            WHERE vc_symbol = %s AND in_spacetime >= %s
        ),
        WarmupData AS (
            SELECT in_spacetime, dp_high, dp_low, dp_close, vc_symbol
            FROM your_table_name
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
    conn = psycopg2.connect(**conn_params)
    df = pd.read_sql_query(
        query, 
        conn, 
        params=(symbol, start_date, symbol, start_date, warmup_bars)
    )
    conn.close()
    
    if df.empty:
        print("No data returned from database.")
        return df

    # Convert columns to float numpy arrays for calculation speed
    high = df['dp_high'].to_numpy(dtype=float)
    low = df['dp_low'].to_numpy(dtype=float)
    close = df['dp_close'].to_numpy(dtype=float)
    
    # Run the TradingView math engine
    df['atrP'] = calculate_tv_atr_percent(high, low, close, length=length)
    
    # Optional: Filter out the 300 warmup bars if you only want the target window
    df = df[df['in_spacetime'] >= pd.to_datetime(start_date)].reset_index(drop=True)
    
    return df

# --- Usage Example ---
db_config = {
    "dbname": "your_db",
    "user": "your_user",
    "password": "your_password",
    "host": "localhost",
    "port": "5432"
}

# Fetch accurate ATR% for Apple starting from a specific point
df_result = fetch_dataframe_with_atr_p(
    symbol="AAPL", 
    start_date="2026-01-01", 
    conn_params=connection
)

print(df_result[['in_spacetime', 'dp_close', 'atrP']].tail(10))
