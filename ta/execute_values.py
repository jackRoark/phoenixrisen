'''from phemexKline_ptl.py
'''
import config_ta

# ccxt stuff------------------------------------------------------------------------------------------------------------
import ccxt
exchange = ccxt.phemex({
    # 'apiKey': config.API_KEY__PHEMEX,
    # 'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap',
        'enableRateLimit': True, #default
        'verbose': True
    }
})

symbol = 'LINKUSD'
timeframe = '5m'
since = 1655403300000 # 6/16/22 2022-06-16 18:15:00
numberOfKlines = 2000 # 6/17/22    1 day = 24 hours = 24*60 minutes = 24*60/5 5-min intervals = 288 (backwards:60/5*24) 2022-06-17 18:10:00
params = {}
list_5minKlines = exchange.fetchOHLCV(symbol, timeframe, since, numberOfKlines, params)

# psycopg2 stuff--------------------------------------------------------------------------------------------------------
import psycopg2
from psycopg2.extras import execute_values
connection = psycopg2.connect(
    user     = config_ta.DB_USER,
    password = config_ta.DB_PASS,
    host     = config_ta.DB_HOST,
    port     = config_ta.DB_PORT,
    database = config_ta.DB_NAME
)
cursor = connection.cursor()
# execute_values stuff``````````````````````````````````````````````````````````
sql_insertListOfLists = '''
        INSERT INTO tb_link(
            in_spacetime, dp_open, dp_high, dp_low, dp_close, in_volume
        )VALUES
            %s
        '''
cur      = cursor
sql      = sql_insertListOfLists
argslist = list_5minKlines
template = "[[%s, %s, %s, %s, %s, %s]]"

execute_values(cur, sql, argslist, template=None, page_size=100, fetch=False)
# execute_values(cur, sql, argslist, template)
connection.commit()
