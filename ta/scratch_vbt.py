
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
# previous, used in finding crossover calculation
df_ohlcv_close2 = df_ohlcv.shift(-1).copy().\
            groupby('vc_coin')['dp_close']\
                .resample('5min')\
                .last()\
                .unstack()\
                .T
                
dt_21     = vbt.MA.run(df_ohlcv_close,  21).ma            # <class 'pandas.core.frame.DataFrame'>    print(type(dt_21))   
dt_21pre  = vbt.MA.run(df_ohlcv_close2, 21).ma            # <class 'pandas.core.frame.DataFrame'>    print(type(dt_21))   
print(dt_21.sort_values())
print(dt_21pre.sort_values())
crossing = (((df['SMA_15'] <= df['SMA_45']) & (previous_15 >= previous_45)) | ((df['SMA_15'] >= df['SMA_45']) & (previous_15 <= previous_45)))
crossing = (((df['SMA_15'] <  df['SMA_45']) & (previous_15 >= previous_45)) | ((df['SMA_15'] >  df['SMA_45']) & (previous_15 <= previous_45)))
crossing = (((df['SMA_15'] <= df['SMA_45']) & (previous_15 >= previous_45)) | ((df['SMA_15'] >= df['SMA_45']) & (previous_15 <= previous_45)))

vbt_21 = vbt.MA.run(df_ohlcv_close,  21)               # <class 'vectorbt.indicators.basic.MA'>   print(type(vbt_21)) 
np_21  = vbt.MA.run(df_ohlcv_close,  21).ma.to_numpy() # <class 'numpy.ndarray'>                  print(type(np_21)) 
np_21  = vbt.MA.run(df_ohlcv_close2, 21).ma.to_numpy() # <class 'numpy.ndarray'>                  print(type(np_21)) 

quit()


# Percentage Increase = [ (Final Value - Starting Value) / |Starting Value| ] × 100
pi = ((emaFast - ema_100) / ema_100) * 100


print(type(ema_100))
print(ema_100)
print(type(pi))
print(pi)

foo = 15
deltaPercent = 16.8
deltaPercent_bool = pi.vbt.crossed_above(deltaPercent)
# df['a'].vbt.crossed_above(df['b'])
print(deltaPercent_bool)
quit()

ema_100 = vbt.MA.run(df_ohlcv_close, 100).ma
emaFast = vbt.MA.run(df_ohlcv_close, 21).ma

deltaPercent_bool = ema_100.crossed_above(pie)
# deltaPercent_bool = pi.crossed_below(-deltaPercent)

print(deltaPercent_bool)


pi[-1] < deltaPercent < pi