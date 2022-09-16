import vectorbt as vbt
import pandas as pd
import numpy as np
import datetime, time
import talib 
import config_ta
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
# MY data-----------------------------------------------------------------------
df_ohlcv_close = df_ohlcv.copy().\
            groupby('vc_coin')['dp_close']\
                .resample('5min')\
                .last()\
                .unstack()\
                .T 

ema_100 = vbt.MA.run(df_ohlcv_close, 100).ma
emaFast = vbt.MA.run(df_ohlcv_close, 21).ma

ema_100_np = vbt.MA.run(df_ohlcv_close, 100).ma.to_numpy()
emaFast_np = vbt.MA.run(df_ohlcv_close, 21).ma.to_numpy()

# Percentage Increase = [ (Final Value - Starting Value) / |Starting Value| ] × 100
# pi = ((emaFast - ema_100) / ema_100) * 100

mul_DF = ema_100 * emaFast
mul_NP = ema_100_np * emaFast_np

# print("df_ohlcv_closevvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv", df_ohlcv_close)
# print("ema_100vvvvvvvvvvvvvvvvvvvvvvvvvvv", ema_100)
# print("emaFastvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv", emaFast)
print("ema_100_np vvvvvvvvvvvvvvvvvvvvvvvvvv")
print(ema_100_np)
print(ema_100_np.shape)
print("emaFast_np vvvvvvvvvvvvvvvvvvvv")
print(emaFast_np)
print(emaFast_np.shape)

# print("mul_DF vvvvvvvvvvvvvvvvvvvv\n")
# print(mul_DF)
print("mul_NP vvvvvvvvvvvvvvvvvvvv\n")
print(mul_NP)


