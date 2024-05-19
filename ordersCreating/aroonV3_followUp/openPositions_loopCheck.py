#region
# from
# \ta\closedPNL\getOrderHistory\openPositions.py
# and
# \ordersCreating\aroonV3_followUp\conditionalPositions_loopCheck.py
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
from scratch_fn_updateSL import * # includes fn_updateSlTp (tmep lcoation)
import pandas as pd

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
        entry_float         =       float(position['info'].get('avgEntryPrice'))
        transactTimeNs      = fn_epochIso(position['info'].get('transactTimeNs'))

        mark_spacetime      = fn_markPrice(symbol)
        mark_float          = float(mark_spacetime['markPrice'])
        mark_formatted      = f'{mark_float:.4f}'
        mark_time           = fn_epochIso(int(mark_spacetime['spacetime']))
        
        # get this open position's sub-acct, entry, mark so you can ====================================================
        # go check the its conditional SL and make sure it's above its entry
        entry      = entry_float
        mark       = mark_float
        edited_slQ = 'no'
        canceledQ  = 'no'

        result_updateSlTp = fn_updateSlTp(thisSubAcct, symbol, 'sl', entry, mark)
        if result_updateSlTp[:3] == 'gut':
            edited_slQ = 'yes'
        elif result_updateSlTp[:4] == 'nein':
            edited_slQ = 'no'
        else:
            edited_slQ = 'error'

        
        
        # display a df of what was changed/not changed==================================================================    
        list_openPositions.append(
            {
                'symbol'     :  symbol         ,
                'size'       :  size           ,
                'side'       :  side           ,
                'posSide'    :  posSide        ,
                'posMode'    :  posMode        ,
                'entry'      :  entry          ,
                'mark'       :  mark_formatted ,

                # 'timePos    :  transactTimeNs , # useless, not original time
                # 'timeMark'      :  mark_time      , # not needed
                
                'edited_slQ' : edited_slQ , 
                'canceledQ'  : canceledQ, 
                'returnMessage'  : result_updateSlTp
            }
        )
    else:
        # print('error size::', size)
        pass
#endregion

df_openPositions = pd.DataFrame(list_openPositions).sort_values(by='symbol', ascending=[True])
print(df_openPositions)
