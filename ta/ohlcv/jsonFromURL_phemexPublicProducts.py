# new way
import requests

jsonJson = requests.get("https://api.phemex.com/public/products").json()

jsonDict = jsonJson
counter = 1

for symbol in jsonDict['data']['perpProductsV2']:
    print(counter, symbol['symbol'], symbol['status'], symbol.get('listTime'))
    counter += 1


#region: cgf/v2
### jsonJson = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").json()
### # jsonJson = requests.get("https://api.phemex.com/public/products").json()
### 
### jsonDict = jsonJson
### counter = 1
### 
### for symbol in jsonDict['data']['products']:
###     if symbol['type'] == 'PerpetualV2':
###         print(counter, symbol['symbol'], symbol['status'], symbol.get('listTime') )
###         counter += 1
#endregion