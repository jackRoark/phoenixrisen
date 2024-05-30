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
thisSubAcct = 'five' # fier/five/sechs
thisStartDate = '2024-05-28 00:00:00'
atrMultiplier = 0.5

thisFileName = 'log_strat2_trailingStop_' + thisSubAcct + '_' + thisStartDate[:10] + '.txt'
thisFilePath = thisFolderPath + '\\' + thisFileName
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

params_fetchedPositions = {'settle': 'USDT' # per docs, only param accepted (and 
                                            # note it's 'settle', not 'currency')
                          }
while 1 == 1:
    list_positions = exchange.fetchPositions(params=params_fetchedPositions)
    # these are positions and then there are the OPEN positions in filter loop below
    print('len all from server before loop filter::', len(list_positions))
    # if len(list_positions) == 0:print('empty');quit()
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
            # entry_float         =       float(position['info'].get('avgEntryPrice'))
            # transactTimeNs      = fn_epochIso(position['info'].get('transactTimeNs'))

            # mark_spacetime      = fn_markPrice(symbol)
            # mark_float          = float(mark_spacetime['markPrice'])
            # mark_formatted      = f'{mark_float:.4f}'
            # mark_time           = fn_epochIso(int(mark_spacetime['spacetime']))
            
            # ==============================================================================================================
            # here is an open position. send it over to get its TS inserted
            TSaction = 'nothinYet'

            # come back with outcome message for log========================================================================
            # result_updateSlTp = fn_updateSlTp(thisSubAcct, symbol, 'sl', entry, mark)
            result_upsertTS = fn_upsertTS(thisSubAcct, symbol, atrMultiplier)
            if result_upsertTS[-3:] == 'gut':
                TSaction = 'asfd'
            elif result_upsertTS[-4:] == 'nein':
                TSaction = 'upserted'
            elif result_upsertTS[-5:] == '4canc':
                TSaction = 'inserted'
            else:
                print('result_upsertTS_error::', result_upsertTS)
                TSaction = 'error'

            # log ``````````````````````````````````
            with open(thisFilePath, 'a') as f_ts:
                f_ts.write(result_upsertTS)        
            
            
            # display a df of what was changed/not changed==================================================================    
            list_openPositions.append(
                {
                    'symbol'     :  symbol         ,
                    'size'       :  size           ,
                    'side'       :  side           ,
                    'posSide'    :  posSide        ,
                    'posMode'    :  posMode        ,
                
                    'TSaction'  : TSaction
                }
            )
        else:
            # print('error size::', size)
            pass

    if len(list_openPositions) != 0:
        df_openPositions = pd.DataFrame(list_openPositions).sort_values(by='symbol', ascending=[True])
        print(df_openPositions)
    else:
        # import datetime
        # print(str(datetime.datetime.now())[:23], 'empty')#;quit()
        print(str(fn_epochIso('now_iso'))[:23], 'empty')#;quit()

    time.sleep(5.5*60)