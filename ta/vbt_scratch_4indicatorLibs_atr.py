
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
import pandas_ta
from ta import add_all_ta_features
from ta.utils import dropna
# f = open("ta/SELECT.pgsql")         #dev ------------
# f = open("ta/SELECT_4months.pgsql") #prod -----------
f = open("SELECT_topCoinsUSDT.pgsql") #prod -----------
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
# ohlcv 5m, 30m 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
df_ohlcv_close10m = df_ohlcv.copy()\
                .groupby('vc_symbol')['dp_close']\
                .resample('10min')\
                .last()\
                .unstack()\
                .T 
df_ohlcv_high10m = df_ohlcv.copy()\
               .groupby('vc_symbol')['dp_high']\
               .resample('10min')\
               .last()\
               .unstack()\
               .T 
df_ohlcv_low10m = df_ohlcv.copy()\
               .groupby('vc_symbol')['dp_low']\
               .resample('10min')\
               .last()\
               .unstack()\
               .T 
###df_ohlcv_close30m = df_ohlcv.copy()\
###                .groupby('vc_coin')['dp_close']\
###                .resample('30min')\
###                .last()\
###                .unstack()\
###                .T 
# begin here below =============================================================

close = df_ohlcv_close10m
high  = df_ohlcv_high10m
low  = df_ohlcv_low10m
atrWindow = 14
# tradingview uses rma, which uses ema

# vbt ==========================================================================
# ATR.run(
#     high,
#     low,
#     close,
#     window=Default(14),
#     ewm=Default(True),
#     short_name='atr',
#     hide_params=None,
#     hide_default=True,
#     **kwargs
# )
ATR_indic = vbt.ATR
atr_indicResults = ATR_indic.run(high=high, low=low, close=close, window=atrWindow, ewm=False)
atr_values = atr_indicResults.atr
# print("vbt__atr_values vvvvvvvvvvvvvvvvvvvvvv ewm False vvvvvvvv")
# print(atr_values.iloc[0:30])

atr_indicResults = ATR_indic.run(high=high, low=low, close=close, window=atrWindow, ewm=True)
atr_values = atr_indicResults.atr
# print("vbt__atr_values vvvvvvvvvvvvvvvvvvvvvv ewm True  vvvvvvvv")
# print(atr_values.iloc[0:30])

# talib ========================================================================
talib__ATR_indic = vbt.IndicatorFactory.from_talib('ATR')
# print('help below--------------talib')
# help(talib__ATR_indic.run)
# print('doc below--------------talib')
# print(talib__ATR_indic.__doc__)
talib__atr_indicResults = talib__ATR_indic.run(high=high, low=low, close=close, timeperiod=atrWindow)
talib__atr_values = talib__atr_indicResults.real
# print("talib__atr_values vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
# print(talib__atr_values.iloc[0:30])

# # pandas ========================================================same as talib
pandas__ATR_indic = vbt.IndicatorFactory.from_pandas_ta('ATR')
# print('help below--------------pandas')
# help(pandas__ATR_indic.run)
# print('doc below--------------pandas')
# print(pandas__ATR_indic.__doc__)
pandas__atr_indicResults = pandas__ATR_indic.run(high=high, low=low, close=close, length=atrWindow, mamode='rma', talib=False, drift=1, offset=0 )
pandas__atr_values = pandas__atr_indicResults.atrr

print("pandas__atr_values vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv rma talib=FALSE")
print(pandas__atr_values.iloc[0:30])

pandas__atr_indicResults = pandas__ATR_indic.run(high=high, low=low, close=close, length=atrWindow, mamode='rma', talib=True, drift=1, offset=0 )
pandas__atr_values = pandas__atr_indicResults.atrr
print("pandas__atr_values vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv   'rma', talib=True")
print(pandas__atr_values.iloc[0:30])

# ta ===========================================================================
ta__ATR_indic = vbt.IndicatorFactory.from_ta('AverageTrueRange')
# print('help below--------------ta')
# help(ta__ATR_indic.run)
# print('doc below--------------ta')
# print(ta__ATR_indic.__doc__)
ta__atr_indicResults = ta__ATR_indic.run(high=high, low=low, close=close, window=atrWindow, fillna=False)
ta__atr_values = ta__atr_indicResults.average_true_range
# print('ta__atr_values vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv')
# print(ta__atr_values.iloc[0:30])
