#region
# from ordersCreating\aroonV3_followUp\scratch_editOrder.py, version:
# 3435f358032cbef0978ed009c7af1eb079a459f7
#$ git cat-file -p 3435f358032cbef0978ed009c7af1eb079a459f7:ordersCreating/aroonV3_followUp/scratch_editOrder.py > ordersCreating/aroonV3_followUp/scratch_fn_updateSL.py
# (it's the one with commit message "I can now change SL and TP on an existing position")
# and \ordersCreating\queriesOrdersPhemex\closedOrders.py
# logic: ordersCreating\aroonV3_followUp\notes_finalize3strats.py

from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
sys.path.append(str(Path(__file__).resolve().parents[2] / 'aroonV3_followUp/'))
from scratch_fn_upsertTS import * 
#endregion

def fn_updateSlTp(thisSubAcct, symbol, tpOrSl, entry, mark):

    # get id, current sl/tp, of this conditional sl/tp order -----------------------------------------------------------
    thisStartDate = '2024-05-16 00:00:00' # make this dynamic later
    ageMin_max    = 11
    atrMultiplier = 0.25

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

        # log-message prefix````````````````````````````````````````````````````
        now_utc_iso =  str(fn_epochIso('now_iso'))[:23]
        message = (f'{now_utc_iso} {thisSubAcct} {symbol} {tpOrSl} {posSide} '
                   f'entry::{entry} mark::{mark} currentSlTp::{currentSlTp} '
                   f'ageMin_now::{ageMin_now} ageMin_max::{ageMin_max}'
                  )

        if posSide == 'Long': # ========================================================================================
            # 1::set sl=0 asap*, if not already -------------------------------------------------------------------------
            if (mark > entry 
                and 
                currentSlTp < entry
                # and 
                # ageMin_now > 11 # *well, we're waiting for the bar to close, allowing for pullbacks
                ):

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
                    # print(list_editOrder)
                    print(f'**1 {symbol} long sl udpated')
                    return f'\n{message}**1 sl updated (long)_gut'
                except Exception as e:
                    thisErrorMessage = str(e)
                    print('thisErrorMessage_long:::', thisErrorMessage)
                    return f'\n{message}_{thisErrorMessage}_1long'
            
            # 2::had already been set-----------------------------------------------------------------------------------
            elif currentSlTp >= entry:
                return f'\n{message}**2 already set(currentSlTp>=entry)_2nein'
            
            # 3::keep waiting if still young----------------------------------------------------------------------------
            elif ageMin_now < ageMin_max:
                return f'\n{message}**3 keep waiting if young(ageMin_now<ageMin_max)_allow for pullbacks_3nein'
            
            # 4::delete--too old----------------------------------------------------------------------------------------
            else:
                # close via small TS, to give chance to recover (from buyTS_market.py, etc, see onenote)
                return_upsertTS = fn_upsertTS(thisSubAcct, symbol, atrMultiplier)
                return f'\n###4###long{message}-4l-{return_upsertTS}' # closed via small TS

                           
        elif posSide == 'Short': # =====================================================================================
            # 1::set sl=0 asap*, if not already ------------------------------------------------------------------------
            if (mark < entry 
                and 
                currentSlTp > entry
                and 
                ageMin_now > 11 # *well, we're waiting for the bar to close, allowing for pullbacks
                ):

                id	   = ID
                symbol = symbol
                # stopPxRp_new_slTp = entry * 1.002 nevermind for now
                params_editOrder  =  {
                    'symbol'          : symbol ,  # *    
                    'orderID'         : id,       # *
                    'stopPxRp'        : entry,    # *
                    'posSide'         : posSide   # * "Long" / "Short" for hedge mode
                } 

                try:
                    list_editOrder = exchange.editOrder(id, symbol, params=params_editOrder)
                    # print(list_editOrder)
                    print(f'**1 {symbol} short sl udpated')
                    return f'\n{message}**1 sl updated (short)_gut'
                except Exception as e:
                    thisErrorMessage = str(e)
                    print('thisErrorMessage_long:::', thisErrorMessage)
                    return f'\n{message}_{thisErrorMessage}_1short'
            
            # 2::had already been set-----------------------------------------------------------------------------------
            elif currentSlTp <= entry:
                return f'\n{message}**2 already set(currentSlTp>=entry)_2nein'
            
            # 3::keep waiting if still young----------------------------------------------------------------------------
            elif ageMin_now < ageMin_max:
                return f'\n{message}**3 keep waiting if young(ageMin_now<ageMin_max)_allow for pullbacks_3nein'
            
            # 4::delete--too old----------------------------------------------------------------------------------------
            else:
                # close via small TS, to give chance to recover (from buyTS_market.py, etc, see onenote)
                return_upsertTS = fn_upsertTS(thisSubAcct, symbol, atrMultiplier)
                return f'\n###4###short{message}-4s-{return_upsertTS}' # closed via small TS
                
        else:
            return 'nein2'
                

#                 thisSubAcct, symbol, tpOrSl, entry, mark
# print(fn_updateSlTp('eins', 'CTSIUSDT', 'sl', 0.2427, 0.1923))
# print(fn_updateSlTp('eins', 'KAVAUSDT', 'sl', 0.6696, 0.6623))
#     fn_updateSlTp(thisSubAcct, symbol, trailValue_abs)
# print(fn_upsertTS('sieben', 'OCEANUSDT', 2))
# print(fn_upsertTS('sieben', 'PIXELUSDT', 0.25))
# print(fn_upsertTS('sieben', 'TRXUSDT', 0.25))
print(fn_updateSlTp('sechs', 'QTUMUSDT', 'sl', 2.341, 2.367))














