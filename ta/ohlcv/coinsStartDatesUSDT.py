# from jsonFromURL_phemexPublicProducts.py
# new way
import requests
from datetime import datetime as dt, timezone
###
###jsonJson = requests.get("https://api.phemex.com/public/products").json()
###
###jsonDict = jsonJson
###counter = 1
###
###for symbol in jsonDict['data']['perpProductsV2']:
###    listTime = symbol.get('listTime')
###    listTime = dt.fromtimestamp(listTime/1000, tz=timezone.utc).strftime('%Y.%m.%d %H:%M')
###    status   = symbol.get('status')
###    print(counter, symbol['symbol'], listTime, 'status:::', status)
###    counter += 1


#region: cgf/v2
jsonJson = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").json()
# jsonJson = requests.get("https://api.phemex.com/public/products").json()

jsonDict = jsonJson
counter = 1

for symbol in jsonDict['data']['products']:
    if symbol['type'] == 'PerpetualV2':
        print(counter, symbol['symbol'], symbol['status'], symbol.get('listTime') )
        counter += 1
#endregion

# see D:\_\gitRepos\phoenixRisen\ta\ohlcv\coinsStartDates.pgsql, which is now for
# usdt, if you're looking for dates