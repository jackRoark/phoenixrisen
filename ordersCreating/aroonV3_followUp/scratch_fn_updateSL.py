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

def fn_updateSlTp(thisSubAcct, symbol, tpOrSl, stopPxRp_new_slTp):
    
    exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

    # get id of this conditional sl/tp order ---------------------------------------------------------------------------
    dateStart = '2024-05-02 00:40:00' # make this dynamic later
    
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
                              'start'    : fn_epochIso(dateStart), 
                            #   'end'  : fn_epochIso('2024-03-25 12:59:59'), 
                              'offset': 0, 'limit': 200, 'withCount':'true'
                              } 

    json_orderHistory = exchange.fetchClosedOrders(symbol, params=params_fetchedClosedOrders)
    for order in json_orderHistory:
        symbol        = order['info'].get("symbol")
        Size          = order['info'].get("orderQtyRq")
        posSide_num   = order['info'].get("posSide")
        ID            = order['info'].get('orderId')

        posSide = 'Long' if posSide_num == '1' else 'Short' if posSide_num == '2' else 'error'

        print(f'symbol::{symbol}, Size::{Size}, posSide::{posSide}, ID::{ID}')


    # now you can update this conditional sl/tp order ------------------------------------------------------------------
    # if Size == '0': # means it's 'PositionSize' (the sl and tp)):

    id	   = ID
    symbol = symbol
    params_editOrder  =  {
        'symbol'          : symbol ,            # *    
        'orderID'         : id,                 # *
        'stopPxRp'        : stopPxRp_new_slTp,  # *
        'posSide'         : posSide             # * "Long" / "Short" for hedge mode
    } 
    
    try:
        list_editOrder = exchange.editOrder(id, symbol, params=params_editOrder)
        return list_editOrder
    except Exception as e:
        thisErrorMessage = str(e)
        return thisErrorMessage


print(fn_updateSlTp('eins', 'CTSIUSDT', 'tp', 0.3600))
print(fn_updateSlTp('eins', 'CTSIUSDT', 'sl', 0.1500))
# print(fn_updateSlTp('eins', 'KAVAUSDT', 'sl', 0.7650))        
# print(fn_updateSlTp('eins', 'KAVAUSDT', 'tp', 0.5900))















