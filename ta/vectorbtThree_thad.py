''' the stop loss (Order Types) part of
Vectorbt for beginners - Full Python Course
'''
import vectorbt as vbt
import pandas as pd
import numpy as np
import datetime 
import talib 
import config_ta

end_time   = datetime.datetime.now()
start_time = end_time - datetime.timedelta(days=10)

# yahoo's data------------------------------------------------------------------
btc_price = vbt.YFData.download(
        ['BTC-USD'],
        interval = "5m",
        start = start_time,
        end = end_time, 
        missing_index ='drop').get('Close')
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
MYdata = df_ohlcv.copy().\
            groupby('vc_coin')['dp_close']\
                .resample('5min')\
                .last()\
                .unstack()\
                .T 

#                      RSI.run(    close, window=Default(14), ewm=Default(False), short_name='rsi', hide_params=None, hide_default=True, **kwargs )
thisRsiIndicator = vbt.RSI.run(btc_price, 21)
# thisRsiIndicator = vbt.RSI.run(btc_price, 21, ewm=False).rsi
entries = thisRsiIndicator.rsi_crossed_below(30)
exits   = thisRsiIndicator.rsi_crossed_above(70)

pf = vbt.Portfolio.from_signals(
        btc_price, 
        entries, 
        exits,
        # short_entries, 
        # short_exits,
        sl_stop=0.005,
        tp_stop=0.001) 

# pf.plot().show()
# print(f'pf.trades.winning.count():::{pf.trades.winning.count()}')
someEntries = pf.entry_trades.records_readable
someExits   = pf.exit_trades.records_readable
# ^^^^^same thing
# print(someExits)
# print(pf.positions.records_readable)
# what about portfolio.orders()?
# print(f'len(pf.orders()) {len(pf.orders())}')
# print(f'pf.orders.buy.count():::{pf.orders.buy.count()}')
# print(pf.orders.records_readable)
print(pf.stats(metrics=['sharpe_ratio', 'sortino_ratio'], column=10))
# entry, tp, sl, fees