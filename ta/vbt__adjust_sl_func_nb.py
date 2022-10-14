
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
df_ohlcv_high5m = df_ohlcv.copy()\
                .groupby('vc_coin')['dp_high']\
                .resample('5min')\
                .last()\
                .unstack()\
                .T 
df_ohlcv_low5m = df_ohlcv.copy()\
                .groupby('vc_coin')['dp_low']\
                .resample('5min')\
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
np_ohlc_close5m = df_ohlcv_close5m.to_numpy()
np_ohlcv_high5m = df_ohlcv_high5m.to_numpy()
np_ohlcv_low5m = df_ohlcv_low5m.to_numpy()
# atr ======================================================================
ATR_indic = vbt.IndicatorFactory.from_talib('ATR')
atr_indicResults = ATR_indic.run(
                high=df_ohlcv_high5m,
                low=df_ohlcv_low5m,
                close=close,
                timeperiod=14)
atr = atr_indicResults.real
bandUpper = (close + atr * atrMultiplier).to_numpy()
bandLower = (close - atr * atrMultiplier).to_numpy()

@njit
def adjust_sl_func_nb(c):
    current_profit = (c.val_price_now - c.init_price) / c.init_price
    if current_profit >= 0.40:
        return 0.25, True
    elif current_profit >= 0.25:
        return 0.15, True
    elif current_profit >= 0.20:
        return 0.07, True
    return c.curr_stop, c.curr_trail


close = pd.Series([10, 11, 12, 11, 10])
pf = vbt.Portfolio.from_signals(
            close, 
            adjust_sl_func_nb=adjust_sl_func_nb, 
            adjust_sl_args=(bandUpper)
            )
print(pf.asset_flow())
print(pf.orders.records_readable)
print(pf.trades.records_readable)



quit()


@njit
def adjust_sl_func_nb(c):
    # atr ======================================================================
    atr = vbt.indicators.nb.atr_apply_nb(
                high=df_ohlcv_high5m,
                low=df_ohlcv_low5m,
                close=close,
                window=14)
    # atr = atr_indicResults.real
    # bandLower = (close - atr * atrMultiplier).to_numpy()    
    a = 1
    if a == 1:
        return atr, False
    return c.curr_stop#, c.curr_trail
@njit
def adjust_tp_func_nb(d):
    a = 1
    b = 13.5
    if a == 1:
        return b
    return d.curr_stop

close = pd.Series([100, 11, 120, 13, 10])
pf = vbt.Portfolio.from_signals(
            close, 
            adjust_sl_func_nb=adjust_sl_func_nb, 
            adjust_tp_func_nb=adjust_tp_func_nb
            )
print(pf.asset_flow())
print(pf.orders.records_readable)
print(adjust_sl_func_nb())
print(adjust_tp_func_nb())

