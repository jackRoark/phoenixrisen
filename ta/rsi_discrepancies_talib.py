''' from vectorbtThree_thad.py
rsi values aren't matchin each other vbt v. talib
'''
import vectorbt as vbt
import pandas as pd
import numpy as np
import datetime 
import talib 
import config_ta

end_time   = datetime.datetime.now()
start_time = end_time - datetime.timedelta(days=1)

# yahoo's data------------------------------------------------------------------
btc_price = vbt.YFData.download(
        ['BTC-USD'],
        interval = "5m",
        start = start_time,
        end = end_time, 
        missing_index ='drop').get('Close')
# ^^^when there's more than one ticker, type goes from 
# <class 'pandas.core.series.Series'> to <class 'pandas.core.frame.DataFrame'>
# print(type(btc_price))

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

print("btc_price vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
print(btc_price)

print("MYdata vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
print(MYdata)

thisRsiIndicator = vbt.RSI.run(btc_price, 21, ewm=False).rsi
print("ewm=Falsevvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
print(thisRsiIndicator)

thisRsiIndicator = vbt.RSI.run(btc_price, 21, ewm=True).rsi
print("ewm=True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
print(thisRsiIndicator)

thisRsiIndicator = talib.RSI(btc_price, 21) 
print("talib vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
print(thisRsiIndicator)

# https://github.com/mrjbq7/ta-lib#supported-indicators-and-functions
print('get_functions')
print(talib.get_functions())

print('get_function_groups')
print(talib.get_function_groups())


# from some other scratch
talib_indicators = vbt.IndicatorFactory.get_talib_indicators() 
for talib_indicator in talib_indicators:
    if talib_indicator.find('RSI') > -1: # uppercase case sensitive
        print(talib_indicator)
    else:
        # print("nothing")
        pass


# adxResults = vbt.ADX.run(

    
print("timeStart", timeStart)
print("time__End", datetime.datetime.utcnow())