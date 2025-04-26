import requests
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1] / 'commonToAll'))
from myFunctions import *
from time import sleep

def fn_liveSymbolsUSDT():
    phemexEndpointNewer     = "https://api.phemex.com/public/products"
    json_phemex = requests.get(phemexEndpointNewer).json()
    list_liveCoins = []
    for product in json_phemex['data']['perpProductsV2']:        
        list_liveCoins.append(product['symbol'])
    return list_liveCoins

# def getTurnovers(symbols):
base_url = "https://api.phemex.com"
endpoint = "/md/v2/ticker/24hr"
turnovers = {}

counter = 1
for symbol in fn_liveSymbolsUSDT():
    url = f"{base_url}{endpoint}?symbol={symbol}"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        turnover = data['result']['turnoverRv']
        turnovers[symbol] = turnover
    else:
        turnovers[symbol] = None  # or you can handle the error differently
    print(counter, symbol, turnover)
    counter += 1
    sleep(1)
    
    # return turnovers

# symbols = fn_liveSymbolsUSDT()
# turnovers = getTurnovers(symbols)

# for symbol, turnover in turnovers.items():
#     print(f"turnover for {symbol}: {turnover}")
    
printed2 = fn_jsonResultsToFile('turnovers', turnovers, 
                                    inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
print("open this file for json returned: ", printed2)
