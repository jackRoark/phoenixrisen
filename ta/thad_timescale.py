'''from phemexKline.py (maybe should've been called phemexKline_thad)
doing thad's
59-TimescaleDB for Algotrading - Full course in Python
inserting without async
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

symbol = 'LINKUSD'
timeframe = '5m'
since = 1655403300000 # 6/16/22 2022-06-16 18:15:00
limit = 288 # 6/17/22    1 day = 24 hours = 24*60 minutes = 24*60/5 5-min intervals = 288 (backwards:60/5*24) 2022-06-17 18:10:00
params = {}


list_5minKlines = exchange.fetchOHLCV(symbol, timeframe, since, limit, params)
print(list_5minKlines)
quit()
counter = 1
'''for kline in list_5minKlines:
    print(counter, kline)
    counter +=1'''
# put the whole list of 288 in a dataframe
df_5mmiKlines = pd.DataFrame(list_5minKlines)
df_5mmiKlines.columns = ["date", "open", "high", "low", "close", "volume"]
# if you wanna sort:
# df_5mmiKlines.sort_values(by="date", inplace=True)
# add a human-readable date column for now
df_5mmiKlines['dateFormatted'] = pd.to_datetime(df_5mmiKlines["date"], unit='ms')
print(df_5mmiKlines)
def main():
    connection = psycopg2.connect(
        user     = config_ta.DB_USER,
        password = config_ta.DB_PASS,
        host     = config_ta.DB_HOST,
        port     = config_ta.DB_PORT,
        database = config_ta.DB_NAME
    )
    cursor = connection.cursor()

def handle_message(oneKline):
    pass