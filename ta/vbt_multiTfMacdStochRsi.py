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
# stochBASE_indResults = vbt.STOCH.run(
#                 high=df_ohlcv_high5m,
#                 low=df_ohlcv_low5m,
#                 close=df_ohlcv_close5m,
#                 k_window=13,
#                 d_window=3,
#                 d_ewm=False,
#                 short_name='sn_stoch',
#                 hide_params=None,
#                 hide_default=True)
# stochK = stochBASE_indResults.percent_k
# stockD = stochBASE_indResults.percent_d
# print('stochK----------------------------------------')
# print(stochK.tail())
# print('stochD----------------------------------------')
# print(stockD.tail())

periodK = 13
smoothK = 8
periodD = 3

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

# print('kkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkk')
# print(k.ma)
# print('ddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddd')
# print(d.ma)

# stoch_crossover = k_pre.percent_k_crossed_above(
#                                 d.ma,
#                                 level_name=None,
#                                 allow_multiple=True)
stoch_crossover = k.ma_crossed_above(d)
print(stoch_crossover)


quit()

# the function 11111111111111111111111111111111111111111111111111111111111111111

long  == stoch_crossover  &                stochLT50 &                 hist30Increase  &                rsiGT50
# crossUNDER this time and NOT true for the rest
short == stoch_crossunder & np.logical_not(stochLT50) & np.logical_not(hist30Increase) & np.logical_not(rsiGT50)