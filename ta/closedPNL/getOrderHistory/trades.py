# fetchMyTrades ****************************************************************
print("haven't implementents pagination loop that continues fetching until the API" \
" reports no more results, yet, like closedOrders.py  does")
#region: foo
# instead of as in closedOrders.py, create df from json, after first creating new
# json with only 'info' keys
# from scratch_jsonDataframeApplyFunctionColumn.py
# I started doing this because I didn't want to deal with the download limit and 
# waiting of Closed PNL (and I couldn't sort the web version), up I'm just going 
# to pause here and use the downloaded csv
# 1/31/26 10:41A Saturday
# trades are Fills, orders that happened--buys and sells. and including partial
# fills.
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[3] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[3] / 'ordersCreating/gcf_placeOrderLoop'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
import pandas as pd
import json

#endregion
thisSubAcct = 'gift' #|||||||||||||||||||||||||||||||| 
coin        = ''.upper() # ||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
dateStart   = '260215_2256'  #||||||||||||||||||||||||||||||||
dateEnd     = ''  #|||||||||||||| leave empty when not needed
dateStart_epoch = fn_epochIso(dateStart)
dateEnd_epoch   = fn_epochIso(dateEnd) if dateEnd != '' else dateEnd
exchange        = fn_getExchangeForThisSubAcct(thisSubAcct)

params_fetchMyTrades = {
                        'symbol': 'deleteOrReplaceBelow', # comment out for all (1of2) #|||||||||||||||||||||||||||||||| DEP
                        'currency': 'USDT', 
                        'ordType'  : '', # see below for number          # these 3 aren't even in the docs --this one seems to be ignored if I enter a value-->4/08/25 9:57A Tuesday:yep
                        # these 3 aren't even in the docs --this one is obviously working
                        'start': dateStart_epoch,
                        'end'  : dateEnd_epoch,
                        'offset': 0, 'limit': '200', 'withCount':'true' } # currency*, start*, end*, offset*, limit*
if coin == '':
    del params_fetchMyTrades['symbol']
else:
    symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
    params_fetchMyTrades['symbol'] = symbol_phemex
    
json_fetchMyTrades = exchange.fetchMyTrades(
                                                # symbol_phemex,  # comment out for all (2of2) #|||||||||||||||||||||||||||||||| DEP
                                                params=params_fetchMyTrades)
#region: see ta\closedPNL\closedPNL_I_compact.py
all_trades = []
while True:
    json_fetchMyTrades = exchange.fetch_my_trades(params=params_fetchMyTrades)
    total_count = json_fetchMyTrades['total_count']
    trades      = json_fetchMyTrades['trades']
    all_trades.extend(trades)
    params_fetchMyTrades['offset'] += 200  # Move to the next batch
    if len(trades) < 200:
        break # this would be the last one
totalTrades = len(all_trades);print(f'all_trades running total::{totalTrades}')
quit() if totalTrades == 0 else None

#endregion
# region just info key, which is phemex's--don't need/want ccxt's
list_justInfo = []
for infoKey in all_trades:
    list_justInfo.append(
        infoKey['info']
    )
df_trades = pd.DataFrame(list_justInfo)
#endregion
#region: json ------------------------------------------------------------------
# printed2 = fn_jsonResultsToFile('fetchMyTrades_ZEC', json_fetchMyTrades, inboundIsJSON=True, appendDateSuffix=True, sort_keys=False)
# print("open this file for json returned: ", printed2)
# ------- csv-------------------------------------------------------------------
# df_trades.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/fetchMyTrades_2250315_210320.csv')
#endregion

df_trades['createdAt'] = df_trades['createdAt'].apply(lambda x: str(fn_epochIso(x))[5:23])

# df_trades = df_trades.apply(lambda x: fn_epochIso(x) if x.name == 'createdAt' else x)
 
df_trades['side']       = df_trades['side'].apply(lambda x: 'Buy the'  if x == '1' else
                                                            'Sell the' if x == '2' else 'error_side')
df_trades['posSide']    = df_trades['posSide'].apply(lambda posSide: 'Long'   if posSide == '1' else                   # 'Long (merged)'   
                                                                     'Short'  if posSide == '2' else                   # 'Short (merged)'  
                                                                     'Merged' if posSide == '3' else 'error_posSide')  # 'Merged (onewway)'
df_trades['execStatus'] = df_trades['execStatus'].apply(lambda execStatus: 'Maker' if execStatus == '6' else    
                                                                           'Taker' if execStatus == '7' else  'other::'+execStatus) # , see phemex-docs.github.io/#overview'
df_trades['ordType']    = df_trades['ordType'].apply(lambda ordType: 'Market'          if ordType == '1' else                   
                                                                     'Limit'           if ordType == '2' else                   
                                                                     'Stop'            if ordType == '3' else                    
                                                                     'StopLimit'       if ordType == '4' else                    
                                                                     'MarketIfTouched' if ordType == '5' else                    
                                                                     'LimitIfTouched'  if ordType == '6' else 'error_ordType::'+ordType)
# df_trades = df_trades.sort_values(by=['symbol', 'createdAt'], ascending=[True, True])
df_trades = df_trades[['createdAt', 'symbol', 'orderQtyRq', 'execQtyRq', 'side', 'posSide', 'priceRp', 'execPriceRp', 'execFeeRv', 'feeRateRr', 'execStatus', 'ordType']]
print(df_trades)

# csv---------------------------------------------------------------------------
fullPath = 'D:/_/gitRepos/phoenixRisen/ta/f_write/' + 'fetchMyTrades_' + dateStart + '.csv'
df_trades.to_csv(fullPath)
print(f'printed to csv::{fullPath}')