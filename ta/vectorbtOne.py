# import sys
# print(sys.version)
import vectorbt as vbt
import pandas as pd
# import sqlalchemy

import config_ta
import psycopg2
import pandas.io.sql as psql

connection = psycopg2.connect(
    user     = config_ta.DB_USER,
    password = config_ta.DB_PASS,
    host     = config_ta.DB_HOST,
    port     = config_ta.DB_PORT,
    database = config_ta.DB_NAME
)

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

# engine = pg.connect("dbname='my_db_name' user='pguser' host='127.0.0.1' port='15432' password='pgpassword'")
df1 = pd.read_sql(sql, con=connection)
print('read_sql', df1.head())

df2 = psql.read_sql(sql, connection)
print('psql', df2.head())

# engine = pg.connect("dbname='my_db_name' user='pguser' host='127.0.0.1' port='15432' password='pgpassword'")
# df = pd.read_sql('select * from Stat_Table', con=engine)
df3 = pd.read_sql_query(sql, connection)
print('read_sql_query', df3.head())

connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}'
df4 = pd.read_sql_query(sql, connection_SQLAlchemy )
print('read_sql_query SQLAlchemy ', df4.head())

quit()


import psycopg2 as pg
import pandas.io.sql as psql
connection = pg.connect("host=localhost dbname=kinder user=your_username password=your_password")
dataframe = psql.read_sql('SELECT * FROM product_product', connection)
# product_category = psql.read_sql_query('select * from product_category', connection)


btc_price = vbt.YFData.download('BTC-USD', missing_index='drop',start="2022-05-01").get('Close')

# print((btc_price))
# print(type(btc_price))
# print(btc_price.get('Close'))

thisRsiIndicator = vbt.RSI.run(btc_price, window=14)
# Inputs: close
# Parameters: window, ewm
# Outputs: rsi
# 19:00
print(thisRsiIndicator.rsi)



# # import python library
# import pandas as pd
# # assign a variable that contains a string of your credentials
# credentials = "postgresql://username:password@your_sql_connection_url:port_number/database_name"
# # read in your SQL query results using pandas
# dataframe = pd.read_sql("""
#             SELECT column_1, column_2
#             FROM Table
#             WHERE column_1 > number
#             ORDER BY column_1
#             """, con = credentials)
# # return your first five rows
# dataframe.head()