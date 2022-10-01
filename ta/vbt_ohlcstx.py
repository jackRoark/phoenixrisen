
import vectorbt as vbt
import pandas as pd
pd.set_option('display.max_rows', 1001)
pd.set_option('display.max_columns', 1002)
pd.set_option('display.width', 1003)
pd.set_option('display.max_colwidth', 150)
import numpy as np
import datetime, time
timeStart = datetime.datetime.utcnow()
print("start", timeStart, flush=True)
import talib 
import config_ta
from numba import njit
#### f = open("ta/SELECT.pgsql")         #dev ------------
###f = open("ta/SELECT_4months.pgsql") #prod -----------
###psSql_select = f.read()
###f.close()
###DB_HOST = '127.0.0.1'  
###DB_NAME = 'postgres'  
###DB_USER = 'postgres'      
###DB_PASS = 'p7432ttP'      
###DB_PORT = '5432'      
###sql                   = psSql_select
###connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
###df_ohlcv  = pd.read_sql_query(sql, connection_SQLAlchemy, index_col='in_spacetime')#, parse_dates='ms'
###df_ohlcv.index = pd.to_datetime(df_ohlcv.index, unit='ms')
#### ohlcv 5m, 30m 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
###df_ohlcv_close5m = df_ohlcv.copy()\
###                .groupby('vc_coin')['dp_close']\
###                .resample('5min')\
###                .last()\
###                .unstack()\
###                .T 
###df_ohlcv_high5m = df_ohlcv.copy()\
###                .groupby('vc_coin')['dp_high']\
###                .resample('5min')\
###                .last()\
###                .unstack()\
###                .T 
###df_ohlcv_low5m = df_ohlcv.copy()\
###                .groupby('vc_coin')['dp_low']\
###                .resample('5min')\
###                .last()\
###                .unstack()\
###                .T 
###df_ohlcv_close30m = df_ohlcv.copy()\
###                .groupby('vc_coin')['dp_close']\
###                .resample('30min')\
###                .last()\
###                .unstack()\
###                .T 
# begin here below =============================================================


entries = pd.Series([True, False, False, False, False, False])
price = pd.DataFrame({
    'high': [99, 88, 77, 22, 55, 66],
    'close':[22, 22, 23, 22, 22, 20]
    ,
    'open': [10, 11, 12, 11, 10,  9],
    'low':  [ 1,  2,  3,  4,  5,  6]
})
thisClose = price['close']
TPs = thisClose * 2
# print(TPs)
# quit()
# print(price)
ohlcstx = vbt.OHLCSTX.run(
    entries,
    open=price['open'], high=price['high'], low=price['low'], 
    close = TPs
    # ,
    # sl_stop=[0.1*3, 0.1, np.nan],
    # sl_trail=[False, True, False],
    # tp_stop=[5, 6, 0.1]
    )

# print(ohlcstx.entries)
print(ohlcstx.exits)
# print(ohlcstx.stop_price)
# print(ohlcstx)
# print(price['close']