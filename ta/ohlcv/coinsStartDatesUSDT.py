# from jsonFromURL_phemexPublicProducts.py
# new way
# see D:\_\gitRepos\phoenixRisen\ta\ohlcv\coinsStartDates.pgsql, which is now for
# usdt, if you're looking for dates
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
#   status         = perp.get('status'),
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
            'ListTime': dt.fromtimestamp(perp.get('listTime')/1000, tz=timezone.utc).strftime('%Y.%m.%d'),
            'status': status,
        #     'MajorSymbol': perp.get('majorSymbol'),
            'MaxLeverage': perp.get('maxLeverage')
        }
        table_data.append(row_data)

table_data.sort(key=lambda x: x['Symbol'])

# tabulate automatically uses dict keys as headers
print(tabulate(table_data, headers="keys", tablefmt="pipe"))