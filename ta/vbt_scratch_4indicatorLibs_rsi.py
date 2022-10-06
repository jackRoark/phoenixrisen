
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
f = open("ta/SELECT.pgsql")         #dev ------------
# f = open("ta/SELECT_4months.pgsql") #prod -----------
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
df_ohlcv_close5m = df_ohlcv.copy()\
                .groupby('vc_coin')['dp_close']\
                .resample('5min')\
                .last()\
                .unstack()\
                .T 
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

close = df_ohlcv_close5m
rsiWindow = 3
# tradingview uses rma, which uses ema

# vbt ==========================================================================
# RSI.run(
#     close,
#     window=Default(14),
#     ewm=Default(False),
#     short_name='rsi',
#     hide_params=None,
#     hide_default=True,
#     **kwargs
# )
RSI_indic = vbt.RSI
rsi_indicResults = RSI_indic.run(close, rsiWindow, False)
rsi_values = rsi_indicResults.rsi
print("vbt__rsi_values vvvvvvvvvvvvvvvvvvvvvv ewm False vvvvvvvv")
print(rsi_values.iloc[0:20])

rsi_indicResults = RSI_indic.run(close, rsiWindow, True)
rsi_values = rsi_indicResults.rsi
print("vbt__rsi_values vvvvvvvvvvvvvvvvvvvvvv ewm True  vvvvvvvv")
print(rsi_values.iloc[0:20])

# talib ========================================================================
# run(close, timeperiod=Default(14), short_name='rsi', hide_params=None, hide_default=True, **kwargs)
#     * Inputs: `close`
#     * Parameters: `timeperiod`
#     * Outputs: `real
talib__RSI_indic = vbt.IndicatorFactory.from_talib('RSI')
# help(talib__RSI_indic.run)
# print(talib__RSI_indic.__doc__)
talib__rsi_indicResults = talib__RSI_indic.run(close, rsiWindow)
talib__rsi_values = talib__rsi_indicResults.real
print("talib__rsi_values vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
print(talib__rsi_values.iloc[0:20])

# pandas =======================================================================
# run(close, length=Default(None), scalar=Default(None), talib=Default(None), drift=Default(None), offset=Default(None), short_name='rsi', hide_params=None, hide_default=True, **kwargs) method of vectorbt.indicators.factory.MetaIndicatorBase instance
#     * Inputs: `close`
#     * Parameters: `length`, `scalar`, `talib`, `drift`, `offset`
#     * Outputs: `rsi`
pandas__RSI_indic = vbt.IndicatorFactory.from_pandas_ta('RSI')
# help(pandas__RSI_indic.run)
# print(pandas__RSI_indic.__doc__)
pandas__rsi_indicResults = pandas__RSI_indic.run(close, rsiWindow)
pandas__rsi_values = pandas__rsi_indicResults.rsi
print("pandas__rsi_values vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
print(pandas__rsi_values.iloc[0:20])

# ta
ta__RSI_indic = vbt.IndicatorFactory.from_ta('RSIIndicator')
# run(close, window=Default(14), fillna=Default(False), short_name='rsiindicator', hide_params=None, hide_default=True, **kwargs) method of vectorbt.indicators.factory.MetaIndicatorBase instance
#     * Inputs: `close`
#     * Parameters: `window`, `fillna`
#     * Outputs: `rsi`
# help(ta__RSI_indic.run)
# print(ta__RSI_indic.__doc__)
ta__rsi_indicResults = ta__RSI_indic.run(close, rsiWindow, fillna=False)
ta__rsi_values = ta__rsi_indicResults.rsi
print('ta__rsi_values vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv')
print(ta__rsi_values.iloc[0:20])
