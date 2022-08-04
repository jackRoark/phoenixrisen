'''from thad_timescale.py
following ptl's
47-Alpaca API, PostgreSQL, and TimescaleDB
https://youtu.be/RAIqlK5K7-s?t=1150
inserting without async
inserting only one row at a time
'''
import ccxt
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
import config
import config_ta
import time
import pandas as pd
import psycopg2
exchange = ccxt.phemex({
    # 'apiKey': config.API_KEY__PHEMEX,
    # 'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap',
        'enableRateLimit': True, #default
        'verbose': True
    }
})
connection = psycopg2.connect(
    user     = config_ta.DB_USER,
    password = config_ta.DB_PASS,
    host     = config_ta.DB_HOST,
    port     = config_ta.DB_PORT,
    database = config_ta.DB_NAME
)
cursor = connection.cursor()

symbol = 'LINKUSD'
timeframe = '5m'
since = 1655403300000 # 6/16/22 2022-06-16 18:15:00
limit = 288 # 6/17/22    1 day = 24 hours = 24*60 minutes = 24*60/5 5-min intervals = 288 (backwards:60/5*24) 2022-06-17 18:10:00
params = {}
list_5minKlines = exchange.fetchOHLCV(symbol, timeframe, since, limit, params)

counter = 1
for kline in list_5minKlines:
    print('inserted', counter, kline)
    counter +=1
    cursor.execute("""
        INSERT INTO tb_kleintest(
            ut_spacetime, tx_symbol, dp_open, dp_high
        )VALUES(
            %s, %s, %s, %s
        )
        """, (kline[0]/1000, symbol, kline[1], kline[2]) )
        # int was out of range so took off milliseconds instead of changing^^^

connection.commit()
'''
----------------------------------
CREATE TABLE tb_kleintest(
    ut_spacetime INT              NOT NULL,
    dp_open      DOUBLE PRECISION NOT NULL,
    dp_high      DOUBLE PRECISION NOT NULL,
    tx_symbol    TEXT             NOT NULL
);
SELECT create_hypertable('tb_kleintest','ut_spacetime', chunk_time_interval => 86400000);
CREATE INDEX ix_symbol_time ON tb_kleintest (tx_symbol, ut_spacetime DESC);
did 3 above, then I ran this template
'''