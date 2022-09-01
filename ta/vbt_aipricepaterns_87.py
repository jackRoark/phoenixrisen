import pandas as pd
pd.set_option('display.max_rows', 300)
import numpy as np
import vectorbt as vbt
import pandas_ta as ta
import config_ta
#region: data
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
#endregion
# MY data-----------------------------------------------------------------------
data = df_ohlcv.copy().\
            groupby('vc_coin')['dp_close']\
                .resample('5min')\
                .last()\
                .unstack()\
                .T 
# HIS data----------------------------------------------------------------------
# dataset = pd.read_csv('ta/dataset_5m_180day_tickers.csv' , index_col=0)
# dataset.index = pd.to_datetime(dataset.index)
# data = dataset.copy().\
#     groupby('symbol')['close']\
#     .resample('30Min')\
#     .last()\
#     .unstack()\
#     .T
# print(data)
# quit()
grid = np.arange(10,250, 10)
fast, slow = vbt.MA.run_combs(
    data, 
    window=grid,
    r=2,
    short_names=['fa', 'lo']
)
entries = fast.ma_crossed_above(slow)
exits   = fast.ma_crossed_below(slow)

pf = vbt.Portfolio.from_signals(data, entries, exits, fees=0.001, init_cash=20000)
comb = pf.total_return().unstack('vc_coin')
# comb = pf.total_return().unstack('symbol')
print(comb)
max_return = pf.total_return().groupby('vc_coin').max()
print(max_return)
max_vals = pf.total_return().groupby('vc_coin').idxmax()
print(max_vals)
winrates = pf.trades.win_rate().groupby('vc_coin').max()
print(winrates)
winrates.vbt.barplot(xaxis_title='vc_coin', yaxis_title='Max total return', height=400, width=1200).show()
