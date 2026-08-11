# from jsonFromURL_phemexPublicProducts.py
# new way
# see D:\_\gitRepos\phoenixRisen\ta\ohlcv\coinsStartDates.pgsql, which is now for
# usdt, if you're looking for dates
# major update from https://chat.deepseek.com/a/chat/s/97ee7b7a-7218-4683-87af-39e63acd7e20
import requests
from datetime import datetime as dt, timezone
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * # fn_epochIso
from tabulate import tabulate

# jsonJson = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").json()
# jsonJson = requests.get("https://api.phemex.com/public/products").json()
jsonJson = requests.get("https://api.phemex.com/public/products-plus").json()

jsonDict = jsonJson
counter = 1
table_data = []

for perp in jsonDict['data']['perpProductsV2']:
    settleCurrency = perp['settleCurrency']
#   status         = perp.get('status'), returns diff
    status         = perp['status']
    subType        = perp['perpProductSubType']
    
    if (settleCurrency == "USDT"     and 
        status         == "Listed"   #and
        # subType        == "Normal"
        ):
        row_data = {
            '#': len(table_data) + 1,
            'Symbol': perp.get('symbol'),
            'SubType': subType,
        #     'TickSize': perp.get('tickSize'),
            'ListTime': dt.fromtimestamp(perp.get('listTime')/1000, tz=timezone.utc).strftime('%Y.%m.%d %H:%M'),
            'Status': status,
        #     'MajorSymbol': perp.get('majorSymbol'),
            'MaxLeverage': perp.get('maxLeverage')
        }
        table_data.append(row_data)

table_data.sort(key=lambda x: x['Symbol'])

# tabulate automatically uses dict keys as headers
# print(tabulate(table_data, headers="keys", tablefmt="pipe"))

# turnover -------------------------------------------------------------------------------------------------------------
symbolsPrefered = [row['Symbol'] for row in table_data]
from time import sleep

base_url = "https://api.phemex.com"
endpoint = "/md/v2/ticker/24hr"
# ex: https://api.phemex.com/md/v2/ticker/24hr?symbol=TSTUSDT

counter = 1
for symbol in symbolsPrefered:
    url = f"{base_url}{endpoint}?symbol={symbol}"
    response = requests.get(url)
    
    if response.status_code == 200:
        data24 = response.json()['result']
        turnover       = data24['turnoverRv']
        volume         = data24['volumeRq']
        openInterestRv = data24['openInterest']
        timestamp      = data24['timestamp']
    else:
        print(response.status_code)
        
    print(counter, symbol, turnover, volume, openInterestRv, timestamp)
    counter += 1
    sleep(1)