# fetchPositions ***************************************************************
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
thisFolderPath = str(Path(__file__).resolve().parents[0]) 
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
from scratch_fn_updateSL import * # includes fn_updateSlTp (tmep lcoation)
import pandas as pd
import time

#endregion
thisSubAcct = 'sieben'
thisStartDate = '2024-05-16 00:00:00' # ||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||

thisFileName = 'sl_' + thisSubAcct + '_' + thisStartDate[:10] + '.txt'
thisFilePath = thisFolderPath + '\\' + thisFileName
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

params_fetchedPositions = {'settle': 'USDT' # per docs, only param accepted (and 
                                            # note it's 'settle', not 'currency')
                          }
while 1 == 1:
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

            nowUTC              = str(fn_epochIso('now_iso'))[:23]
            
            # ==============================================================================================================
            # here is an open position, get its sub-acct, entry and  mark and send it over to conditionalOrders
            # (fn_updateSlTp), saying you want to update its 'sl' if it needs it (we're making sure it's above its entry)
            entry      = entry_float
            mark       = mark_float
            edited_slQ = 'no'
            closedQ    = 'no'
            
            # come back with outcome message for log========================================================================
            result_updateSlTp = fn_updateSlTp(thisSubAcct, symbol, 'sl', entry, mark)
            if result_updateSlTp[-3:] == 'gut':
                edited_slQ = 'yes'
            elif result_updateSlTp[-4:] == 'nein':
                edited_slQ = 'no'
            elif result_updateSlTp[-5:] == '4canc':
                edited_slQ = 'no'
                closedQ  = 'yes'
            else:
                print('result_updateSlTp_error::',result_updateSlTp)
                edited_slQ = 'error'

            # log ``````````````````````````````````
            with open(thisFilePath, 'a') as f_sl:
                f_sl.write(result_updateSlTp)        
            
            
            # display a df of what was changed/not changed==================================================================    
            list_openPositions.append(
                {
                    'nowUTC'     :  nowUTC         ,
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
                    'closedQ'  : closedQ
                }
            )
        else:
            # print('error size::', size)
            pass

    if len(list_openPositions) != 0:
        df_openPositions = pd.DataFrame(list_openPositions).sort_values(by='symbol', ascending=[True])
        print(df_openPositions)
    else:
        import datetime
        print(str(datetime.datetime.now())[:23], 'empty')#;quit()

    time.sleep(11*60)