
import ccxt
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
import config
import time
import pandas as pd
pd.set_option('display.max_rows', 9)
pd.set_option('display.max_columns', 500)
pd.set_option('display.width', 1000)
pd.set_option('display.max_colwidth', 150)
exchange = ccxt.phemex({
    'apiKey': config.API_KEY__PHEMEX,
    'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap',
        'enableRateLimit': True, #default
        'verbose': True
    }
})

# needed for exchange.markets
markets = exchange.load_markets()

# hasFetchOhlc = exchange.has['fetchOHLCV']
# print(hasFetchOhlc)

# thisSingleInstrument = exchange.markets['LINK/USD:USD']
# print(thisSingleInstrument)

# fetchOHLCV (symbol, timeframe = '1m', since = undefined, limit = undefined, params = {})

symbol = 'LINKUSD'
timeframe = '5m'
since = 1655403300000 # 6/16/22 {2022-06-16 18:15:00}
numberOfLines = 10 # 6/17/22    1 day = 24 hours = 24*60 minutes = 24*60/5 5-min intervals = 288 (backwards:60/5*24) 2022-06-17 18:10:00
limit = numberOfLines
    # 1728 (288*6) passes
    # 2016 (288*7) fails
    # 2000 passes
    # 2001 fails
params = {}

# a list of lists is returned---------------------------------------------------
list_5minKlines = exchange.fetchOHLCV(symbol, timeframe, since, limit, params)
# print(list_5minKlines)
# quit()
# counter = 1
# for kline in list_5minKlines:
#     print(counter, kline)
#     counter +=1

# throw entire list into a dataframe--------------------------------------------
df_5mmiKlines = pd.DataFrame(list_5minKlines)
df_5mmiKlines.columns = ["date", "open", "high", "low", "close", "volume"]
# df_5mmiKlines.sort_values(by="date", inplace=True)
df_5mmiKlines['dateF'] = pd.to_datetime(df_5mmiKlines["date"], unit='ms')
print(df_5mmiKlines)

thisRate = exchange.rateLimit
print('thisRate:::', thisRate)











"""
for symbol in exchange.markets:
    time.sleep (exchange.rateLimit / 1000) # time.sleep wants seconds
    print (symbol, exchange.fetch_ohlcv (symbol, '1d')) # one day

no need for above with ccxt's enableRateLimit is true 
    
"""