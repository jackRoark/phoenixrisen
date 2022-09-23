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
# MY data-----------------------------------------------------------------------
df_ohlcv_close5m = df_ohlcv.copy()\
                .groupby('vc_coin')['dp_close']\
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

# close as df
# print("vvvvvvvvvvvvvvv df_ohlcv_close5m vvvvvvvvvvvvvv")
# print(df_ohlcv_close5m)
print("vvvvvvvvvvvvvvv df_ohlcv_close5m.tail(20) vvvvvvvvvvvvvv")
print(df_ohlcv_close5m.tail(20))
print("vvvvvvvvvvvvvvv df_ohlcv_close30m.tail(20) vvvvvvvvvvvvvv")
print(df_ohlcv_close30m.tail(20))

df_ohlcv_close30m_filledIn, _ = df_ohlcv_close30m.align(df_ohlcv_close5m, broadcast_axis=0, method='ffill', join='right')
print("vvvvvvvvvvvvvvv df_ohlcv_close30m_filledIn.tail(20) vvvvvvvvvvvvvv")
print(df_ohlcv_close30m_filledIn.tail(20))

np_ohlcv_close30m_filledIn = df_ohlcv_close30m_filledIn.to_numpy()
print("vvvvvvvvvvvvvvv np.roll(np_ohlcv_close30m_filledIn, 6, axis=0)[-20:] vvvvvvvvvvvvvv")
print(np.roll(np_ohlcv_close30m_filledIn, 6, axis=0)[-20:])


quit()
# close as np
# np_ohlcv_close5m  = df_ohlcv_close5m.to_numpy()
# np_ohlcv_close30m = df_ohlcv_close30m.to_numpy()
# print(np_ohlcv_close5m)
# print(np_ohlcv_close30m)
s
# macd 30 min===================================================================
# BASE
macdBASE_np_30 = vbt.MACD.run(
                close=df_ohlcv_close30m,
                fast_window=12,
                slow_window=26,
                signal_window=9,
                macd_ewm=False,
                signal_ewm=False,
                short_name='sn_macd30',
                hide_params=None,
                hide_default=True
)

macdMACD_np_30 = macdBASE_np_30.macd.to_numpy()
macdSGNL_np_30 = macdBASE_np_30.signal.to_numpy()
macdHIST_np_30 = macdMACD_np_30 - macdSGNL_np_30
# print('vvvvvvvvvvvvvvvvvvvvv macdMACD_np_30 vvvvvvvvvvvvvvvvvvvvvv')
# print(macdMACD_np_30)
# print('vvvvvvvvvvvvvvvvvvvvvv macdSIGNAL_np_30 vvvvvvvvvvvvvvvvvvvvv')
# print(macdSGNL_np_30)
# print('vvvvvvvvvvvvvvvvvvvvvv macdHIST_np_30 vvvvvvvvvvvvvvvvvvvvvv')
# print(macdHIST_np_30)#.to_numpy()[-10:,:]
# roll roll roll roll roll roll roll roll roll roll roll roll roll roll roll roll 
macdMACD_np_30_roll1 = np.roll(macdBASE_np_30.macd  , 1, axis=0)
macdSGNL_np_30_roll1 = np.roll(macdBASE_np_30.signal, 1, axis=0)
macdHIST_np_30_roll1 = macdMACD_np_30_roll1 - macdSGNL_np_30_roll1
# print('vvvvvvvvvvvvvvvvvvvvv macdMACD_np_30_roll1 vvvvvvvvvvvvvvvvvvvvvv')
# print(macdMACD_np_30_roll1[-10:,:])
# print('vvvvvvvvvvvvvvvvvvvvvv macdSGNL_np_30_roll1 vvvvvvvvvvvvvvvvvvvvv')
# print(macdSGNL_np_30_roll1[-10:,:])
# print('vvvvvvvvvvvvvvvvvvvvvv macdHIST_np_30_roll1 vvvvvvvvvvvvvvvvvvvvvv')
# print(macdHIST_np_30_roll1[-10:,:])

hist30Increase == macdHIST_np_30_roll1 < macdHIST_np_30 
print(hist30Increase)

quit()
long  == stoch_crossover  &     stochLT50 &     hist30Increase &     rsiGT50
short == stoch_crossunder & np.logical_not(stochLT50)  & someFunction(hist30Increase) & someFunction(rsiGT50)