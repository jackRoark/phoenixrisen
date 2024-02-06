# get the whole structure of the two phemex products jsonJson
import requests
import json
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroonHTFs_v2')) # fns_misc
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll')) # fn_epochIso
from fns_misc import * # fn_maxLeverage
import pandas as pd

json_phemex = requests.get("https://api.phemex.com/public/products").json()

jsonDict = json_phemex
counter = 1
phemexSymbol = fn_phemexSymbolFromTVsymbol('WLD')                     #|||||
print('thisSymbol:::', phemexSymbol)

list_contractVars = []
for product_USDT in jsonDict['data']['perpProductsV2']:
    counter += 1
    if (
        # product_USDT.get("maxLeverage")  == 20        and

        # product_USDT.get("symbol")         == phemexSymbol  and
        product_USDT.get("type")           == "PerpetualV2" and
        product_USDT.get("settleCurrency") == "USDT"        and
        product_USDT.get("quoteCurrency")  == "USDT"        and
        product_USDT.get("status")         == "Listed"
        ):
        symbol              = product_USDT.get("symbol")
        maxLeverage         = product_USDT.get("maxLeverage")
        leverageMargin      = product_USDT.get("leverageMargin")
        maxOrderQtyRq       = int(product_USDT.get("maxOrderQtyRq"))
        maxPriceRp          = product_USDT.get("maxPriceRp")
        minOrderValueRv     = product_USDT.get('minOrderValueRv')
        minPriceRp          = float(product_USDT.get('minPriceRp'))
        qtyPrecision        = product_USDT.get('qtyPrecision')
        qtyStepSize         = product_USDT.get('qtyStepSize')
        tipOrderQtyRq       = int(product_USDT.get('tipOrderQtyRq'))
        maxOpenPosLeverage  = product_USDT.get('maxOpenPosLeverage')
        maxLeverageDEP      = fn_intialAndMaintMargin_DEP(symbol).get('maxLeverage') #DEP
        # make sure you're getting the symbol from the json and not the var before it:
        maxLeverage         = fn_maxLeverage(symbol) 
        if (1 == 1 
            and maxOpenPosLeverage != maxLeverageDEP
            ):
            list_contractVars.append(
                {
                    'symbol' :             symbol            ,
                    # 'maxLeverage' :        maxLeverage       ,
                    # 'leverageMargin' :     leverageMargin    ,
                    # 'maxOrderQtyRq' :      maxOrderQtyRq     ,
                    # 'maxPriceRp' :         maxPriceRp        ,
                    # 'minOrderValueRv' :    minOrderValueRv   , always 1
                    'minPriceRp' :         minPriceRp        ,
                    'qtyPrecision' :       qtyPrecision      ,
                    'qtyStepSize' :        qtyStepSize       ,
                    'tipOrderQtyRq' :      tipOrderQtyRq     ,
                    'maxOpenPosLeverage' : maxOpenPosLeverage, 
                    'maxLeverageDEP'     : maxLeverageDEP, 
                    'maxLeverage'        : maxLeverage

                }
            )
df_contractVars = pd.DataFrame(list_contractVars)
print(df_contractVars)
quit()
# print(df_contractVars['maxLeverage'].drop_duplicates().sort_values()       , '\n')
# print(df_contractVars['leverageMargin'].drop_duplicates().sort_values()    , '\n')
# print(df_contractVars['maxOrderQtyRq'].drop_duplicates().sort_values()     , '\n')
# print(df_contractVars['maxPriceRp'].drop_duplicates().sort_values()        , '\n')
# print(df_contractVars['minOrderValueRv'].drop_duplicates().sort_values()   , '\n')
# print(df_contractVars['minPriceRp'].drop_duplicates().sort_values()        , '\n')
# print(df_contractVars.groupby(['minPriceRp']).size().rename('counts') ,'\n')
# print(df_contractVars['qtyPrecision'].drop_duplicates().sort_values()      , '\n')
print(df_contractVars['qtyStepSize'].drop_duplicates().sort_values()       , '\n')
# print(df_contractVars['tipOrderQtyRq'].drop_duplicates().sort_values()     , '\n')
print(df_contractVars['maxOpenPosLeverage'].drop_duplicates().sort_values() , '\n')
print(df_contractVars.groupby(['maxOpenPosLeverage']).size().rename('counts') ,'\n')