import vectorbt as vbt
import pandas as pd
# pd.set_option('display.max_rows', 1001)
# pd.set_option('display.max_columns', 500)
# pd.set_option('display.width', 1000)
# pd.set_option('display.max_colwidth', 150)
# incoming data-----------------------------------------------------------------
import config_ta
# import time
f = open("ta/SELECT.pgsql")
psSql_select = f.read()
f.close()
DB_HOST = '127.0.0.1'  
DB_NAME = 'postgres'  
DB_USER = 'postgres'      
DB_PASS = 'p7432ttP'      
DB_PORT = '5432'      
sql                   = psSql_select
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
df_ohlcv  = pd.read_sql_query(sql, connection_SQLAlchemy, index_col='in_spacetime')#, parse_dates='ms'
df_ohlcv.index = pd.to_datetime(df_ohlcv.index, unit='ms')

# the above dataframe isn't set up for multiple coins, so the sql query would 
# need to filter by one coin before creating the df (for multi-coin df, see
# vbt_aipricepaterns_87.py)
print(df_ohlcv)
quit()

df_ohlcv_close = df_ohlcv.get('dp_close')
# print(df_ohlcv_close.head(25))

# thisRsiIndicator = vbt.RSI.run(df_ohlcv_close, [2, 3, 5, 8, 13, 21, 34])
# thisRsiIndicator = vbt.RSI.run(df_ohlcv_close, [9, 11, 13, 17, 21])
thisRsiIndicator = vbt.RSI.run(df_ohlcv_close, [12, 13, 14, 15])
# thisRsiIndicator = vbt.RSI.run(df_ohlcv_close, 13)
# print(thisRsiIndicator.rsi.head(25))

# true/false only---------------------
entries = thisRsiIndicator.rsi_crossed_below(30)
exits   = thisRsiIndicator.rsi_crossed_above(70)

portfolio = vbt.Portfolio.from_signals(df_ohlcv_close, entries, exits, init_cash=20000) 
# print(portfolio.stats())
print(portfolio.total_profit())
# portfolio.plot().show()
# print(portfolio.orders.records_readable)

