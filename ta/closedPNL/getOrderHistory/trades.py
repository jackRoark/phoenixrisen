# fetchMyTrades ****************************************************************
#region: foo
# instead of as in closedOrders.py, create df from json, after first creating new
# json with only 'info' keys
# from scratch_jsonDataframeApplyFunctionColumn.py
# I started doing this because I didn't want to deal with the download limit and 
# waiting of Closed PNL (and I couldn't sort the web version), up I'm just going 
# to pause here and use the downloaded csv
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[3] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[3] / 'ordersCreating/gcf_aroonHTFs_v2'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
import pandas as pd
import json

#endregion
thisSubAcct = 'neun' #|||||||||||||||||||||||||||||||| 
#region: foo
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

#endregion
coin          = 'ondo' #||||||||||||||||||||||||||||||||
#region: foo
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)

#endregion
params_fetchMyTrades = {
                              'symbol': symbol_phemex, # comment out for all (1of2) #||||||||||||||||||||||||||||||||
                              'currency': 'USDT', 
                              'ordType'  : '', # see below for number
                              'start': fn_epochIso('2024-11-20 09:00:00'), 
                            #   'end'  : fn_epochIso('2024-03-25 12:59:59'), 
                              'offset': 0, 'limit': 200, 'withCount':''
                              } # currency*, start*, end*, offset*, limit*

list_fetchMyTrades = exchange.fetchMyTrades(
                                                symbol_phemex,  # comment out for all (2of2) #||||||||||||||||||||||||||||||||
                                                params=params_fetchMyTrades)
#region: foo
if len(list_fetchMyTrades) == 0:print('empty');quit()

list_justInfo = []
for infoKey in list_fetchMyTrades:
    list_justInfo.append(
        infoKey['info']
    )

df_trades = pd.DataFrame(list_justInfo)

# df_trades = df_trades.apply(lambda x: fn_epochIso(x) if x.name == 'createdAt' else x)


# df_jsonFile.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/trades240325.csv')
# print(df_fixed.createdAt)
# df_fixed.to_csv('data.txt')

#endregion
df_trades['createdAt'] = df_trades['createdAt'].apply(fn_epochIso)

# side = ('Buy the'  if side == '1' else 
#         'Sell the' if side == '2' else 
#         'error_side')    
df_trades['side'] = df_trades['side'].apply(lambda x: 'Buy the'  if x == '1' else
                                                      'Sell the' if x == '2' else 'error_side')
df_trades['posSide'] = df_trades['posSide'].apply(lambda posSide: 'Long (merged)'    if posSide == '1' else 
                                                                  'Short (merged)'   if posSide == '2' else 
                                                                  'Merged (onewway)' if posSide == '3' else 'error_posSide')

# df_trades = df_trades.sort_values(by=['symbol', 'createdAt'], ascending=[True, True])
df_trades = df_trades[['createdAt', 'symbol', 'orderQtyRq', 'side', 'posSide', 'priceRp', 'execPriceRp', 'execFeeRv', 'feeRateRr']]
print(df_trades)
# df_trades.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/fetchMyTrades_241123_141238.txt.csv')
