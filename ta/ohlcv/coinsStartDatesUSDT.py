# from jsonFromURL_phemexPublicProducts.py
# new way
# see D:\_\gitRepos\phoenixRisen\ta\ohlcv\coinsStartDates.pgsql, which is now for
# usdt, if you're looking for dates
# major update from https://chat.deepseek.com/a/chat/s/97ee7b7a-7218-4683-87af-39e63acd7e20
# two main things:
#	1. coinsStartDatesUSDT.py
#		a. get live coins from perpProductsV2
#			§ exclude Delisted
#			§ output:
#				table_data (tabulate)
#		b. get 24h 
#			§ turnover
#			§ volume
#			§ openInterest
#			§ output:
#                turnoverVolOI.csv
# see onenote 8/11/26 1:13P Tuesday


import requests
from datetime import datetime as dt, timezone
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * # fn_epochIso
from tabulate import tabulate
import time
t=time.perf_counter()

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
print(tabulate(table_data, headers="keys", tablefmt="pipe"))

# turnover -------------------------------------------------------------------------------------------------------------
symbolsPrefered = [(row['Symbol'], row['ListTime']) for row in table_data]
from time import sleep
import csv

base_url = "https://api.phemex.com"
endpoint = "/md/v2/ticker/24hr"
# ex: https://api.phemex.com/md/v2/ticker/24hr?symbol=TSTUSDT
file_output = r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\turnoverVolOI.csv"

with open(file_output, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)

    # Header — first line of the CSV
    writer.writerow([
        "Counter",
        "Symbol",
        "ListTime",
        "Turnover",
        "Volume",
        "OpenInterestRv",
        "MarkPrice",
        "Timestamp"
    ])

    counter = 1
    for symbol, listTime in symbolsPrefered:
        url = f"{base_url}{endpoint}?symbol={symbol}"
        response = requests.get(url)

        if response.status_code == 200:
            data24 = response.json()['result']

            turnover     = data24['turnoverRv']
            volume       = data24['volumeRq']
            openInterest = data24['openInterestRv']
            markPrice    = data24['markPriceRp']
            timestamp    = data24['timestamp']

            writer.writerow([
                counter,
                symbol,
                listTime,
                turnover,
                volume,
                openInterest,
                markPrice,
                timestamp
            ])
            f.flush()
        else:
            print(response.status_code)

        counter += 1
        sleep(1)
        
print(r"printed D:\_\gitRepos\phoenixRisen\ta\ohlcv", file_output)

elapsed_seconds = time.perf_counter() - t
elapsed_minutes = int(elapsed_seconds // 60)
elapsed_seconds_remaining = int(elapsed_seconds % 60)

print(f"""
Start: {t}
End: {time.perf_counter()}
Took: {elapsed_minutes} min {elapsed_seconds_remaining} sec
""")