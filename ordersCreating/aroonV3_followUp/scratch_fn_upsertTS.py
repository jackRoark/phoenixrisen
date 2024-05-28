#region
# from ordersCreating\aroonV3_followUp\scratch_editOrder.py, version:
# 3435f358032cbef0978ed009c7af1eb079a459f7
#$ git cat-file -p 3435f358032cbef0978ed009c7af1eb079a459f7:ordersCreating/aroonV3_followUp/scratch_editOrder.py 
# > ordersCreating/aroonV3_followUp/scratch_fn_updateSL.py
# and \ordersCreating\queriesOrdersPhemex\closedOrders.py
# logic: ordersCreating\aroonV3_followUp\notes_finalize3strats.py

from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
#endregion
    
def fn_upsertTS(thisSubAcct, symbol, atrMultiplier):
    # start 'get-closedOrder-info-first' ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    thisStartDate = '2024-05-21 00:00:00' # make this dynamic later

    exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
    
    params_fetchedClosedOrders = {
                              'symbol'   : symbol,  
                              'currency' : 'USDT', 
                              'ordStatus': '1', # Untriggered
                              'ordType'  : '3', # Stop(3)/MarketIfTouched(5)
                              'start'    : fn_epochIso(thisStartDate), 
                            #   'end'  : fn_epochIso('2024-03-25 12:59:59'), 
                              'offset': 0, 'limit': 200, 'withCount':'true'
                              } 
    json_orderHistory = exchange.fetchClosedOrders(symbol, params=params_fetchedClosedOrders)
    print('len of json_orderHistory response::', len(json_orderHistory))
    printed = fn_jsonResultsToFile('untriggeredStop', json_orderHistory, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
    print("open this file for json returned: ", printed)

    TSexists = False
    TS_id = 'noneYet'
    print('TSexists1::', TSexists)
    for order in json_orderHistory:
        symbol        =       order['info'].get("symbol")
        side          =       order['info'].get("side")
        posSide_num   =       order['info'].get("posSide")
        ID            =       order['info'].get('orderId')
        currentSlTp   = float(order['info'].get('stopPxRp'))
        actionBy      =       order['info'].get('actionBy')
        
        side    = 'Buy'  if side        == '1' else 'Sell'  if side        == '2' else 'error'
        posSide = 'Long' if posSide_num == '1' else 'Short' if posSide_num == '2' else 'error'

        # log-message prefix````````````````````````````````````````````````````
        now_utc_iso =  str(fn_epochIso('now_iso'))[:23]
        message = f'{now_utc_iso} side::{side} posSide::{posSide} currentSlTp::{currentSlTp}'

        if actionBy == "1":
             TSexists = True
             TS_id = ID
        print('TSexists2::', TSexists)

    # end get-closedOrder-info-first ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

    # start do-TS vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
    # if ts not found
    if not TSexists:
        # createOrder-----------------------------------------------------------
            json_atrClose = fn_atrClose(symbol, timeperiod=3)
            float_atrXm    = round(json_atrClose['atr'] * atrMultiplier, 6)
            type          = "Stop" 
            side          = side
            amount        = 0 # had as amountContracts which didn't anchor the ts to the open position 
            price         = None # None if market, see stopPxEp below
            trailValue    = -float_atrXm if posSide == 'Long' else float_atrXm if posSide == 'Short' else 'error'
            noItsTheSl    = currentSlTp

            params = {
                'posSide': posSide,    
                "triggerType": 'ByMarkPrice', 
                "stopPxRp": noItsTheSl,  #required for even for peg only, but it was ignored and the existing sl was there
                'closeOnTrigger': True,  
                "pegPriceType": "TrailingStopPeg", #TrailingStopPeg=just a trail, or TrailingTakeProfitPeg=has activation
                "pegOffsetValueRp": trailValue,
                "clOrdID": "a trailing stop (TrailingStopPeg)",
            }                
            try:
                thisTrailResponse = exchange.createOrder(symbol, type, side, amount, price, params)
                # print(thisTrailResponse)
                print(f'{symbol} TS created')
                return f'\n{message}**4_delete--too old,!!!{symbol}!!! may close with TS_4canc'
            except Exception as e:
                thisErrorMessage = str(e)
                print('thisErrorMessage_longDelete:::', thisErrorMessage)
                return f'\n{message}_{thisErrorMessage}**4'
            
    # if TS found        
    else:
        # editOrder-------------------------------------------------------------
        return f'\n{message}**4_TS already exists--doing nothing ???{symbol}??? for now: {TS_id}_4nein'

    # end do-TS ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
