import pandas as pd

# get local data----------------------------------------------------------------
import config_ta
import time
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
df_btc_close  = pd.read_sql_query(sql, connection_SQLAlchemy, index_col='in_spacetime')#, parse_dates='ms'

# see dataframe with in_spacetime as index//it's type is '<class 'pandas.core.frame.DataFrame'>
print("dt from sql with in_spacetime as indexvvvvvvvvvvvvvvvvvvvvvvvvvvv\n", df_btc_close)
print("type(df_btc_close)>>>>>>>>>>", type(df_btc_close))
# see indexes//type: <class 'pandas.core.indexes.numeric.Int64Index'>
print("df_btc_close.index>>>>>>>>>>", df_btc_close.index)
print("TYPE df_btc_close.index>>>>>", type(df_btc_close.index))
# convert index type to '<class 'pandas.core.indexes.datetimes.DatetimeIndex'>'
df_btc_close.index = pd.to_datetime(df_btc_close.index, unit='ms')
print("TYPE2 df_btc_close.index>>>>>", type(df_btc_close.index))

print(df_btc_close)
# print(df_btc_close['dp_open'])
quit()
df_btc_close_dateColumn = list(df_btc_close['in_spacetime'])
print(df_btc_close_dateColumn)

# everything: ohlcv, etc--------------
# thad, ptl
# print(btc_price.get())
# phoenixRisen
print(df_btc_close)
print(df_btc_closeB)
quit()
# close only--------------------------
# thad
# ptl
closing_prices = btc_price.get('Close')
print(closing_prices)
# phoenixRisen
print(df_btc_close.get('dp_close'))



thisRsiIndicator = vbt.RSI.run(df_btc_close, 14, True)


# Inputs: close
# Parameters: window, ewm
# Outputs: rsi
# 19:00
# print("starting vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv", time.strftime("%H:%M:%S"))

# rsi only----------------------------
thisRsiIndicator = vbt.RSI.run(closing_prices)
print(thisRsiIndicator.rsi)

# true/false only---------------------
exits = thisRsiIndicator.rsi_below(30)
entries = thisRsiIndicator.rsi_above(70)
print(entries)
print(exits)

portfolio = vbt.Portfolio.from_signals(closing_prices, entries, exits, init_cash=10000) 
portfolio.plot().show()


quit()
# closesOnly = 
p = vbt.Portfolio.from_signals(df_btc_close.get('dp_close'), entries, exits, init_cash=10000)
p.plot().show()
# p
# print('enter:----------------------------------------\n', entries.tail(288))#prints the whole thing
# print('exit------------------------------------------\n',   exits.tail(288))

print("ended vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv", time.strftime("%H:%M:%S"))
