#region
# from
# \ta\closedPNL\getOrderHistory\openPositions.py
# and
# \ordersCreating\aroonV3_followUp\conditionalPositions_loopCheck.py
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroonHTFs_v2'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
import pandas as pd
pd.set_option('display.max_rows', 1001)
pd.set_option('display.max_columns', 1002)
pd.set_option('display.width', 1003)
pd.set_option('display.max_colwidth', 150)

#endregion
thisSubAcct = 'eins'
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

params_fetchedPositions = {
                            #   'symbol': symbol_phemex, # comment out for all 1of2 #||||||||||||||||||||||||||||||||
                              'settle': 'USDT' # per docs, only param accepted (and note it's 'settle', not 'currency')
                            #   , 
                            #   'ordStatus': '', # see below for number  
                            #   'ordType'  : '', # see below for number
                            #   'start': fn_epochIso('2024-05-16 00:00:00'), 
                            # #   'end'  : fn_epochIso('2024-03-25 12:59:59'), 
                            #   'offset': 0, 'limit': 200, 'withCount':'true'
                              } # currency*, start*, end*, offset*, limit*
list_positions = exchange.fetchPositions(
                                                # symbol_phemex,  # comment out for all 2of2 #||||||||||||||||||||||||||||||||
                                                params=params_fetchedPositions)
if len(list_positions) == 0:print('empty');quit()
printed = fn_jsonResultsToFile('fetchPositions', list_positions, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
print("open this file for json returned: ", printed)

list_openPositions = []
#region: all, for debug
## for infoKey in list_positions:
##     list_openPositions.append(
##         infoKey['info']
##     )
## df_conditionalOrders = pd.DataFrame(list_openPositions)
## print(df_conditionalOrders)
## quit()
#endregion
for position in list_positions:
    if position['info'].get('size') != '0':
        symbol              =             position['info'].get('symbol')
        size                =       float(position['info'].get('size'))
        side                =             position['info'].get('side')
        posSide             =             position['info'].get('posSide')
        posMode             =             position['info'].get('posMode')
        entry               =       float(position['info'].get('avgEntryPrice'))
        transactTimeNs      = fn_epochIso(position['info'].get('transactTimeNs'))

        mark_spacetime      = fn_markPrice(symbol)
        mark_float          = float(mark_spacetime['markPrice'])
        mark_formatted      = f'{mark_float:.4f}'
        mark_time           = fn_epochIso(int(mark_spacetime['spacetime']))
#endregion
        
        # if mark > entry-----------------------------------------------------
        # createdAt_milli = float(order['info'].get('createdAt'))
        # createdAt_sec   = int(createdAt_milli / 1e3)
        # nowEpoch_sec    = fn_epochIso('now_epoch')
        # age_min = int((nowEpoch_sec - createdAt_sec) / 60)

        # canceledQ = 'no'
        # if mark > entry:
            # # Deactivate/Cancel
            # params = {'posSide': posSide_cancel}
            # response_cancelOrder = exchange.cancelOrder(ID, symbol, params)
            # # print('response_cancelOrder::', response_cancelOrder)
            # canceledQ = 'yes'
        
        list_openPositions.append(
            {
                'symbol'         :  symbol         ,
                'size'           :  size           ,
                'side'           :  side           ,
                'posSide'        :  posSide        ,
                'posMode'        :  posMode        ,
                'entry'          :  entry          ,

                'mark_float'     :  mark_float     ,
                'mark_formatted' :  mark_formatted ,

                'timePosition'  :  transactTimeNs ,
                'timeMark'      :  mark_time      
            }
        )
    else:
        pass
#endregion

if len(list_openPositions) == 0:print('empty');quit()

df_openPositions = pd.DataFrame(list_openPositions).sort_values(by='symbol', ascending=[True])
print(df_openPositions)
