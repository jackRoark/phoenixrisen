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

params_fetchedPositions = {'settle': 'USDT' # per docs, only param accepted (and 
                                            # note it's 'settle', not 'currency')
                          }
list_positions = exchange.fetchPositions(params=params_fetchedPositions)
# these are positions and then there are the OPEN positions in filter loop below
print('len all from server before loop filter::', len(list_positions))
if len(list_positions) == 0:print('empty');quit()
# printed = fn_jsonResultsToFile('fetchPositions', list_positions, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
# print("open this file for json returned: ", printed)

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
# these are the OPEN positions by filtering; then there are ALL the positions above
for position in list_positions:
    size = position['info'].get('size')
    if size != '0': # '0' means it's closed
        symbol              =             position['info'].get('symbol')
        size                =             size
        side                =             position['info'].get('side')
        posSide             =             position['info'].get('posSide')
        posMode             =             position['info'].get('posMode')
        entry               =       float(position['info'].get('avgEntryPrice'))
        transactTimeNs      = fn_epochIso(position['info'].get('transactTimeNs'))

        mark_spacetime      = fn_markPrice(symbol)
        mark_float          = float(mark_spacetime['markPrice'])
        mark_formatted      = f'{mark_float:.4f}'
        mark_time           = fn_epochIso(int(mark_spacetime['spacetime']))
        
        # set SL=0, close at market, etc---------------------------------------
        edited_slQ = 'no'
        canceledQ = 'no'

        # if
        # if mark_float > entry AND this is a LONG:
        #     exchange.editOrder()
        #     edited_slQ = 'yes'
        #     print(fn_updateSlTp('eins', 'CTSIUSDT', 'tp', 0.3600))
        # if mark_float < entry:
        #     # here you gotta find the closed order with 
        #     # status=filled but also date and triggerPrice to be unique
        #     canceledQ = 'no'

        # display a df of what was changed/not changed--------------------------    
        list_openPositions.append(
            {
                'symbol'         :  symbol         ,
                'size'           :  size           ,
                'side'           :  side           ,
                'posSide'        :  posSide        ,
                'posMode'        :  posMode        ,
                'entry'          :  entry          ,

                # 'mark_float'     :  mark_float     ,
                'mark_formatted' :  mark_formatted ,

                # 'timePosition'  :  transactTimeNs , # useless, not original time
                # 'timeMark'      :  mark_time      , # not needed
                
                'edited_slQ' : edited_slQ , 
                'canceledQ'  : canceledQ
            }
        )
    else:
        # print('error size::', size)
        pass
#endregion

if len(list_openPositions) == 0:print('empty');quit()

df_openPositions = pd.DataFrame(list_openPositions).sort_values(by='symbol', ascending=[True])
print(df_openPositions)
