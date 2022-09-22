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
# print(df_ohlcv_close5m)
# print(df_ohlcv_close30m)
# close as np
np_ohlcv_close5m  = df_ohlcv_close5m.to_numpy()
np_ohlcv_close30m = df_ohlcv_close30m.to_numpy()
# print(np_ohlcv_close5m)
# print(np_ohlcv_close30m)


theseRSIs_np_30 = vbt.MACD.run(
    close=np_ohlcv_close30m,
    fast_window=12,
    slow_window=26,
    signal_window=9,
    macd_ewm=False,
    signal_ewm=False,
    short_name='sn_macd30',
    hide_params=None,
    hide_default=True
).macd
#region: foo
# theseRSIs_np_30_roll5 = vbt.MACD.run(
#     close=np_ohlcv_close30m.roll(5),
#     fast_window=12,
#     slow_window=26,
#     signal_window=9,
#     macd_ewm=False,
#     signal_ewm=False,
#     short_name='sn_macd30r5',
#     hide_params=None,
#     hide_default=True
# ).macd

#endregion
theseRSIs_np_30_roll5 = np.roll(theseRSIs_np_30, 1, axis=0)
#region: foo
# theseRSIs_np = vbt.ma mac .nb.macd_apply_nb(
#     close=df_ohlcv_close30m,
#     fast_window=12,
#     slow_window=26,
#     signal_window=9,
#     macd_ewm=True,
#     signal_ewm=True)
#endregion
theseRSIs_np_5m = vbt.MACD.run(
    np_ohlcv_close5m,
    fast_window=12,
    slow_window=26,
    signal_window=9,
    macd_ewm=False,
    signal_ewm=False,
    short_name='sn_macd',
    hide_params=None,
    hide_default=True
).macd

print('vvvvvvvvvvvvvvvvvvvvvvtheseRSIs_np_30vvvvvvvvvvvvvvvvvvvvvv')
print(theseRSIs_np_30.to_numpy()[-10:,:])
print('^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^')
print('vvvvvvvvvvvvvvvvvvvvvvtheseRSIs_np_30_roll5vvvvvvvvvvvvvvvvvv')
print(theseRSIs_np_30_roll5[-10:,:])
print('^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^')

quit()
# macd_apply_nb(
#     close=df_ohlcv_close30m,
#     fast_window=12,
#     slow_window=26,
#     signal_window=9,
#     macd_ewm=True,
#     signal_ewm=True,
#     adjust,
#     cache_dict
# )

# .run
# rolling_mean_nb 
# vbt.nb.rolling_mean_nb