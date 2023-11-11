
import vectorbt as vbt
import pandas as pd
import numpy as np
import datetime, time
import talib 
import config_ta
'''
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
# previous with shift(), used in finding crossover calculation-->don't need another set of 
# data--just get the previous of the existing set with roll()
# df_ohlcv_closePre = df_ohlcv.shift(1).copy().\
#             groupby('vc_coin')['dp_close']\
#                 .resample('5min')\
#                 .last()\
#                 .unstack()\
#                 .T
# -->instead of creating another dataframe, you could've used shift() on the line
# below, but even better is to use numpy's version of shift(), which is roll()


emaFastLen = 21

ema_100 = vbt.MA.run(df_ohlcv_close, 100       ).ma.to_numpy()
ema_100roll = np.roll(ema_100, 1, axis=0)
emaFast = vbt.MA.run(df_ohlcv_close, emaFastLen).ma.to_numpy()
emaFastRoll = np.roll(emaFast, 1, axis=0)
# print(ema_100[1000])
# print(ema_100roll[1000])


pi     = ((emaFast    - ema_100   ) / ema_100   ) * 100
# piRoll = ((emaFastRoll - ema_100roll) / ema_100roll) * 100

piRoll = np.roll(pi, 1, axis=0)
print(pi)
print(piRoll)


quit()
'''
'''

crossing = (((df['SMA_15'] <= df['SMA_45']) & (previous_15 >= previous_45)) | ((df['SMA_15'] >= df['SMA_45']) & (previous_15 <= previous_45)))
crossing = (((df['SMA_15'] <  df['SMA_45']) & (previous_15 >= previous_45)) | ((df['SMA_15'] >  df['SMA_45']) & (previous_15 <= previous_45)))
crossing = (((df['SMA_15'] <= df['SMA_45']) & (previous_15 >= previous_45)) | ((df['SMA_15'] >= df['SMA_45']) & (previous_15 <= previous_45)))

crossover  = p

crossunder = 
'''
foo = 15
deltaPercent = 16.8
deltaPercent_bool = foo.crossed_above(deltaPercent)
# df['a'].vbt.crossed_above(df['b'])
print(deltaPercent_bool)
'''
ema_100 = vbt.MA.run(df_ohlcv_close, 100).ma
emaFast = vbt.MA.run(df_ohlcv_close, 21).ma

deltaPercent_bool = ema_100.crossed_above(pie)
# deltaPercent_bool = pi.crossed_below(-deltaPercent)

print(deltaPercent_bool)


pi[-1] < deltaPercent < pi
there skip row0 which came from the bottom
'''