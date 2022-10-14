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

stops = [np.float32(x / 1000) for x in range(1, 101)]
exits = vbt.OHLCSTX.run(entries,
                       open=ohlcv['Open'],
                       high=ohlcv['High'],
                       low=ohlcv['Low'],
                       close=ohlcv['Close'],
                       sl_stop=stops,
                       sl_trail=True,
                       reverse=True,
                       stop_type=None,
                       stop_price=None
                       ).exits

pf = vbt.Portfolio.from_signals(
        close, adjust_sl_func_nb=adjust_sl_func_nb)