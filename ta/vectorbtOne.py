# import sys
# print(sys.version)
import vectorbt as vbt
btc_price = vbt.YFData.download('BTC-USD', missing_index='drop',start="2022-05-01").get('Close')
import pandas as pd
# # import sqlalchemy don't need it?

import config_ta
sql = '''            
    SELECT 
        to_timestamp(in_spacetime/1000) date,
        dp_close
    FROM
        tb_ohlcv
    WHERE
        vc_coin = 'BTC'
    -- AND 
    -- 	in_spacetime > 1654056000
    LIMIT 50
'''
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}'
df_btc_close = pd.read_sql_query(sql, connection_SQLAlchemy, index_col='date' )
print('read_sql_query SQLAlchemy ', df_btc_close.head())


print((btc_price))
# print(type(btc_price))
# print(btc_price.get('Close'))

thisRsiIndicator = vbt.RSI.run(df_btc_close, window=14)
# Inputs: close
# Parameters: window, ewm
# Outputs: rsi
# 19:00
print(thisRsiIndicator.rsi)

