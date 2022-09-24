''' from vbt_indFac_EnSlTp_TEST_STATS.py
test multi-timeframe resample
'''
import vectorbt as vbt
import pandas as pd
pd.set_option('display.max_rows', 1001)
pd.set_option('display.max_columns', 1002)
pd.set_option('display.width', 1003)
pd.set_option('display.max_colwidth', 150)
import numpy as np
import datetime, time
import talib 
import config_ta
print("waiting...")
timeStart = datetime.datetime.utcnow()
print("start", timeStart, flush=True)
f = open("ta/SELECT.pgsql")         #dev
# f = open("ta/SELECT_4months.pgsql") #prod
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
# close 5m, 30m=================================================================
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
df_ohlcv_close30m = df_ohlcv.copy()\
                .groupby('vc_coin')['dp_close']\
                .resample('30min')\
                .last()\
                .unstack()\
                .T 
# macd 30 min===================================================================
# spread 30m data throughout 5m intervals (used for this macd only)
df_ohlcv_close30m_filledIn, _ = df_ohlcv_close30m.align(df_ohlcv_close5m, broadcast_axis=0, method='ffill', join='right')
# BASE
macdBASE_indResults = vbt.MACD.run(
                close=df_ohlcv_close30m_filledIn,
                fast_window=12,
                slow_window=26,
                signal_window=9,
                macd_ewm=False,
                signal_ewm=False,
                short_name='sn_macd30',
                hide_params=None,
                hide_default=True)
# the 3 values
macdMACD_np_30 = macdBASE_indResults.macd.to_numpy()
macdSGNL_np_30 = macdBASE_indResults.signal.to_numpy()
macdHIST_np_30 = macdMACD_np_30 - macdSGNL_np_30
# the 3 values, previous
macdMACD_np_30_roll6 = np.roll(macdBASE_indResults.macd  , 6, axis=0)
macdSGNL_np_30_roll6 = np.roll(macdBASE_indResults.signal, 6, axis=0)
macdHIST_np_30_roll6 = macdMACD_np_30_roll6 - macdSGNL_np_30_roll6
# the increase is either true or false
hist30Increase = macdHIST_np_30_roll6 < macdHIST_np_30
# stoch cross===================================================================
# from soheil v=uv4wRxJLmPU
periodK = 13
smoothK = 8
periodD = 3
# from tradingview
# k_pre = ta.stoch(close, high, low, periodK)
# k = ta.sma(k_pre, smoothK)
# d = ta.sma(k, periodD)
k_pre = vbt.STOCH.run(
                high=df_ohlcv_high5m,
                low=df_ohlcv_low5m,
                close=df_ohlcv_close5m,
                k_window=periodK,
                d_window=periodD,
                d_ewm=False,
                short_name='sn_stoch',
                hide_params=None,
                hide_default=True)
k = vbt.MA.run(
                close=k_pre.percent_k,
                window=smoothK,
                ewm=False,
                short_name='sn_ma_k',
                hide_params=None,
                hide_default=True)
d = vbt.MA.run(
                close=k.ma,
                window=periodD,
                ewm=False,
                short_name='sn_ma_d',
                hide_params=None,
                hide_default=True)
stoch_crossover  = k.ma_crossed_above(d).to_numpy()
stoch_crossunder = k.ma_crossed_below(d).to_numpy()
# stoch LT 50===================================================================
stochLT50 = (k.ma < 50).to_numpy()
# rsi GT 50=====================================================================
# talib gives better results than vbt.RSI ex: ADA: almost, DOT: exact
# h-ttps://github.com/polakowo/vectorbt/issues/113#issuecomment-798974097
RSI_indic = vbt.IndicatorFactory.from_talib('RSI')
rsi_indicResults = RSI_indic.run(df_ohlcv_close5m)
rsiGT50 = (rsi_indicResults.real > 50).to_numpy()



# the function 11111111111111111111111111111111111111111111111111111111111111111

print('stoch_crossovervvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv')
print(stoch_crossover)
print('stoch_crossundervvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv')
print(stoch_crossunder)
print('stochLT50vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv')
print(stochLT50)
print('hist30Increasevvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv')
print(hist30Increase)
print('rsiGT50vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv')
print(rsiGT50)

quit()
# all must be true for long
long  == stoch_crossover  &                stochLT50 &                 hist30Increase  &                rsiGT50
# crossUNDER this time and NOT true for the rest
short == stoch_crossunder & np.logical_not(stochLT50) & np.logical_not(hist30Increase) & np.logical_not(rsiGT50)