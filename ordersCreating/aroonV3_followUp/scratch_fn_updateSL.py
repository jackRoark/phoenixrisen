#region
# from ordersCreating\aroonV3_followUp\scratch_editOrder.py, version:
# 3435f358032cbef0978ed009c7af1eb079a459f7
#$ git cat-file -p 3435f358032cbef0978ed009c7af1eb079a459f7:ordersCreating/aroonV3_followUp/scratch_editOrder.py 
# > ordersCreating/aroonV3_followUp/scratch_fn_updateSL.py
# and \ordersCreating\queriesOrdersPhemex\closedOrders.py

from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
#endregion

def fn_updateSlTp(thisSubAcct, symbol, tpOrSl, entry, mark):

    # get id, current sl/tp, of this conditional sl/tp order ---------------------------------------------------------------------------
    thisStartDate = '2024-05-16 00:00:00' # make this dynamic later
    ageMin_max    = 11


    exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

    
    thisOrderType = 'nuthinYet'
    if tpOrSl == 'tp':
        thisOrderType = '5' # 'MarketIfTouched'
    elif tpOrSl == 'sl':
        thisOrderType = '3' # 'Stop'
    else:
        thisOrderType = 'error_type'

    params_fetchedClosedOrders = {
                              'symbol'   : symbol,  
                              'currency' : 'USDT', 
                              'ordStatus': '1', # Untriggered
                              'ordType'  : thisOrderType, # Stop(3)/MarketIfTouched(5)
                              'start'    : fn_epochIso(thisStartDate), 
                            #   'end'  : fn_epochIso('2024-03-25 12:59:59'), 
                              'offset': 0, 'limit': 200, 'withCount':'true'
                              } 
    json_orderHistory = exchange.fetchClosedOrders(symbol, params=params_fetchedClosedOrders)
    print('len of json_orderHistory response::', len(json_orderHistory))

    for order in json_orderHistory:
        symbol        = order['info'].get("symbol")
        Size          = order['info'].get("orderQtyRq")
        posSide_num   = order['info'].get("posSide")
        ID            = order['info'].get('orderId')
        currentSlTp   = float(order['info'].get('stopPxRp'))

        posSide = 'Long' if posSide_num == '1' else 'Short' if posSide_num == '2' else 'error'

        # get age```````````````````````````````````````````````````````````````
        createdAt_milli = float(order['info'].get('createdAt'))
        createdAt_sec   = int(createdAt_milli / 1e3)
        nowEpoch_sec    = fn_epochIso('now_epoch')
        ageMin_now = int((nowEpoch_sec - createdAt_sec) / 60)

        # log message prefix (suffix, actually)`````````````````````````````````
        now_utc_iso =  str(fn_epochIso('now_iso'))[:23]
        message = (f'{now_utc_iso} {thisSubAcct} {symbol} {tpOrSl} {posSide} '
                   f'entry::{entry} mark::{mark} currentSlTp::{currentSlTp}'
                   f'ageMin_now::{ageMin_now} ageMin_max::{ageMin_max}'
                  )

        if posSide == 'Long':
            # 1::set sl=0 asap, if not already ----------------------------------------------------------------------------
            if (mark > entry 
                and 
                currentSlTp < entry
                and 
                ageMin_now > 11):

                id	   = ID
                symbol = symbol
                # stopPxRp_new_slTp = entry * 1.002 nevermind for now
                params_editOrder  =  {
                    'symbol'          : symbol ,  # *    
                    'orderID'         : id,       # *
                    'stopPxRp'        : entry,    # *
                    'posSide'         : posSide   # * "Long" / "Short" for hedge mode
                } 
#region: print out vars

                # (replace this with log entry)
                # print(
                #         f'THIS IS A LONG $$$$$$$\n'
                #         f'symbol::{symbol}\n'
                #         f'Size::{Size}\n'
                #         f'posSide::{posSide}\n'
                #         f'ID::{ID},\n'
                #         f'mark::{mark}\n'
                #         f'entry::{entry}\n'
                #         f'currentSlTp::{currentSlTp}\n'
                #         f'params::{params_editOrder}\n'
                #       )
#endregion
                try:
                    list_editOrder = exchange.editOrder(id, symbol, params=params_editOrder)
                    print(list_editOrder)
                    return f'\n{message}_gut'
                except Exception as e:
                    thisErrorMessage = str(e)
                    print('thisErrorMessage_long:::', thisErrorMessage)
                    return f'\n{message}_{thisErrorMessage}'
            
            # 2::had already been set--------------------------------------------------------------------------------------
            elif currentSlTp >= entry:
                return f'\n{message} already set(currentSlTp>=entry)_2nein'
            
            # 3::keep wait if still young----------------------------------------------------------------------------------
            elif ageMin_now < ageMin_max:
                return f'\n{message} keep waiting if young(ageMin_now>ageMin_max)_3nein'
            
            # 4::delete--too old----------------------------------------------------------------------------------------
            else:
                # for close/delete filled order (instead of cancel conditional order), get id of FILLED order
                # ---------->no, set a TS with just 1 atr

                # 3.5) the trailing stop --------------------------------------------------------
                # atr for TS--------------------------------------------------------------------
                json_atrClose = fn_atrClose(symbol, timeperiod=3)
                float_atr     = round(json_atrClose['atr'], 6)
                type            = "Stop" 
                side            = "Sell"
                amount          = 0 # had as amountContracts which didn't anchor the ts to the open position 
                price           = None # None if market, see stopPxEp below
                trailValue      = -float_atr       # offset (if position long: negative)
                noItsTheSl      = currentSlTp

                params = {
                    'posSide': 'Long',    
                    "triggerType": 'ByMarkPrice', 
                    "stopPxRp": noItsTheSl,  #required for even for peg only, but it was ignored and the existing sl was there
                    'closeOnTrigger': True,  
                    "pegPriceType": "TrailingStopPeg", #TrailingStopPeg=just a trail, or TrailingTakeProfitPeg=has activation
                    "pegOffsetValueRp": trailValue,
                    "clOrdID": "a trailing stop (TrailingStopPeg)",
                }                
                try:
                    thisTrailResponse = exchange.createOrder(symbol, type, side, amount, price, params)
                    print(thisTrailResponse)
                    return f'\n{message}_delete--too old, close with TS_4canc'
                except Exception as e:
                    thisErrorMessage = str(e)
                    print('thisErrorMessage_longDelete:::', thisErrorMessage)
                    return f'\n{message}_{thisErrorMessage}'
                           
        elif posSide == 'Short':
            if (mark < entry 
                and 
                currentSlTp > entry):

                # now you can update this conditional sl/tp order ------------------------------------------------------------------
                # if Size == '0': # means it's 'PositionSize' (the sl and tp)):
                id	   = ID
                symbol = symbol
                # stopPxRp_new_slTp = entry * 0.998 nevermind for now
                params_editOrder  =  {
                    'symbol'          : symbol ,            # *    
                    'orderID'         : id,                 # *
                    'stopPxRp'        : entry,  # *
                    'posSide'         : posSide             # * "Long" / "Short" for hedge mode
                } 
                print(
                        f'THIS IS A SHORT $$$$$$$\n'
                        f'symbol::{symbol}\n'
                        f'Size::{Size}\n'
                        f'posSide::{posSide}\n'
                        f'ID::{ID},\n'
                        f'mark::{mark}\n'
                        f'entry::{entry}\n'
                        f'currentSlTp::{currentSlTp}\n'
                        f'params::{params_editOrder}\n'
                      )
                try:
                    list_editOrder = exchange.editOrder(id, symbol, params=params_editOrder)
                    print(list_editOrder)
                    return f'gut_{posSide}_mark::{mark}>entry::{entry}_currentSlTp::{currentSlTp}<entry::{entry}_stopPxRp_new_slTp::{stopPxRp_new_slTp}'
                except Exception as e:
                    thisErrorMessage = str(e)
                    print('thisErrorMessage_short:::', thisErrorMessage)
                    return thisErrorMessage
            else:
                return 'nein_short'
        else:
            return 'nein2'
                

#                 thisSubAcct, symbol, tpOrSl, entry, mark
# print(fn_updateSlTp('eins', 'CTSIUSDT', 'sl', 0.2427, 0.1923))
# print(fn_updateSlTp('eins', 'KAVAUSDT', 'sl', 0.6696, 0.6623))
















