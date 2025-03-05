#region: imports, api
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import *
import pandas as pd
from tabulate import tabulate

thisSubAcct = 'five'
coin        = 'op' 
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
exchange      = fn_getExchangeForThisSubAcct(thisSubAcct)

params_fetchMyTrades = {
                              'symbol': symbol_phemex, # comment out for all (1of2) #||||||||||||||||||||||||||||||||
                              'currency': 'USDT', 
                              'ordType'  : '', # see below for number
                              'start': fn_epochIso('2024-03-25 12:59:59'), 
                            #   'end'  : fn_epochIso('2024-03-25 12:59:59'), 
                              'offset': 0, 'limit': 200, 'withCount':''
                              } # currency*, start*, end*, offset*, limit*
json_fetchMyTrades = exchange.fetch_my_trades(params=params_fetchMyTrades)

# params_fetchedClosedOrders = {'currency': 'USDT',
#                               'ordStatus': '7',
#                               'ordType': '',
#                               'start': start_timestamp,
#                               'offset': 0,
#                               'limit': 200}
# all_orders = exchange.fetchClosedOrders(
#                             # symbol_phemex,  # comment out for all 2of2 #||||||||||||||||||||||||||||||||
#                             params=params_fetchedClosedOrders)
#endregion
print(f'len(json_fetchMyTrades):: {len(json_fetchMyTrades)}')
#region: just info key, which is phemex's--don't need/want ccxt's
list_justInfo = []
for infoKey in json_fetchMyTrades:
    list_justInfo.append(
        infoKey['info']
    )
#endregion
#region: df stuff
# df_trades = pd.DataFrame(list_justInfo)
# df_trades['createdAt']  = df_trades['createdAt'].apply(lambda x: str(fn_epochIso(x))[:-9])
# df_trades['side']       = df_trades['side'].apply(lambda x: 'Buy the'  if x == '1' else
#                                                             'Sell the' if x == '2' else 'error_side')
# df_trades['posSide']    = df_trades['posSide'].apply(lambda posSide: 'Long'   if posSide == '1' else                   # 'Long (merged)'   
#                                                                      'Short'  if posSide == '2' else                   # 'Short (merged)'  
#                                                                      'Merged' if posSide == '3' else 'error_posSide')  # 'Merged (onewway)'
# df_trades['execStatus'] = df_trades['execStatus'].apply(lambda execStatus: 'Maker' if execStatus == '6' else    
#                                                                            'Taker' if execStatus == '7' else  'execStatus is other, see https://phemex-docs.github.io/#overview')  
# df_trades['ordType']    = df_trades['ordType'].apply(lambda ordType: 'Market'          if ordType == '1' else                   
#                                                                      'Limit'           if ordType == '2' else                   
#                                                                      'Stop'            if ordType == '3' else                    
#                                                                      'StopLimit'       if ordType == '4' else                    
#                                                                      'MarketIfTouched' if ordType == '5' else                    
#                                                                      'LimitIfTouched'  if ordType == '6' else 'error_ordType')
# # df_trades = df_trades.sort_values(by=['symbol', 'createdAt'], ascending=[True, True])
# df_trades = df_trades[['createdAt', 'symbol', 'orderQtyRq', 'execQtyRq', 'side', 'posSide', 'priceRp', 'execPriceRp', 'execFeeRv', 'feeRateRr', 'execStatus', 'ordType']]
# print(df_trades)
#endregion
# for trade in list_justInfo:
#     print(trade['symbol'])
coins_unique = list(set(trade['symbol'] for trade in list_justInfo))

for symbol in coins_unique:    
    # this coin's trades
    trades_thiscoin = [trade for trade in list_justInfo if trade['symbol'] == symbol]
#region: ok
    ## counter = 1
    ## for trade in trades_thiscoin:
    ##     print(trade['createdAt'],trade['symbol'])
    ##     counter += 1
    ## print('---------------------------------------------')
#endregion
    
    # # begin building position
    for trade in trades_thiscoin:
        symbol       = trade['symbol']
        size_ordered = trade['orderQtyRq']
        size_filled  = trade['execQtyRq']
        buySell      = trade['side']
        shortLong    = trade['posSide']
        createdAt    = trade['createdAt']
    
    print(tabulate(([
        t['symbol'], 
        {'1': 'Buy the', '2': 'Sell the'}.get(t['side'], 'error_side'), 
        {'1': 'Long', '2': 'Short', '3': 'Merged'}.get(t['posSide'], 'error_posSide'),
        t['orderQtyRq'], 
        t['execQtyRq'], 
        ] for t in trades_thiscoin), headers=[
            "coin", 
            "buySell", 
            "posSide",
            "size_ordered", 
            "size_filled", 
            ], tablefmt="pipe"))