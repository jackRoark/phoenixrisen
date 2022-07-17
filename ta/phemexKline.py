
import ccxt
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
import config
import time
exchange = ccxt.phemex({
    'apiKey': config.API_KEY__PHEMEX,
    'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap',
        'enableRateLimit': True,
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
since = 1655403300000 # 6/16/22
limit = 1 # 6/17/22
params = {}


a5minKline = exchange.fetchOHLCV(symbol, timeframe, since, limit, params)
print(a5minKline)

"""

thisRate = exchange.rateLimit
print(thisRate)

for symbol in exchange.markets:
    time.sleep (exchange.rateLimit / 1000) # time.sleep wants seconds
    print (symbol, exchange.fetch_ohlcv (symbol, '1d')) # one day
    
"""