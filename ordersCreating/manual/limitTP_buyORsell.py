# MARKET entry
#region: foo
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[1] / 'gcf_placeOrderLoop'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fn_contractQty, fns_misc (fn_phemexSymbolFromTVsymbol)
messages = '' # 'prefix'   
sys.path.append(str(Path(__file__).resolve().parents[0] / 'tickshare'))
from shared_price_reader import get_price
#endregion
thisSubAcct      = 'gift' #||||||||||||**111111111|||||||||||||||||||||||||||||||||||||||||
coin             = ('portal.P.P.P.P.P.P.P.P.P.P.P.P.P.P.P.P').upper() # |||||**222222222||||||||||||||||||||||||||||||||||||
tv_side          = 'short'          # |||||**33333333333||||||||||||||||||||||||||||||||||||||||
percentOfAccount = 0.03 # |*hardcoded $100 ||**444444444||||||||||||||||||||||||||||||||||||||
size             = 0 # ||||||||**444444444||||||||||||||||||||||||||||||||||||||
useTP            = True # ||||||||**5555555555||||||||
useSL            = True # ||||||||**5555555555||||||||
deltaPNL         = 4.26 # ||||||||**666666666||||||||

#region: exchange, symbol_phemex, mark
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
# mark = fn_markPrice(symbol_phemex)['markPrice']
mark = get_price(symbol_phemex)
#endregion
#region: tp/sl based on mark--------------------------------------------
sign     = 1 if tv_side == 'long' else -1
price_tp = mark * (1 + sign * (deltaPNL / 100)) # increase if long
price_sl = mark * (1 - sign * (deltaPNL / 100))
#endregion

if percentOfAccount < 1:
    int_amountContracts = fn_contractQty(symbol_phemex, mark, percentOfAccount, thisSubAcct) #bestBid/either one
else:
    int_amountContracts = size

signalID = str(fn_epochIso('now_epoch'))

print(f'''vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
sub-acct::{thisSubAcct}
now:::::::{fn_epochIso('now_iso')}
poa/size::{str(percentOfAccount)}/{str(size)}
useTP/useSL/deltaPNL::{useTP}/{useSL}/{deltaPNL}
mark:::{mark}
stop:::na (market)
price::na (market)
tp:::::{price_tp}
sl:::::{price_sl}
''')
# not finished, but why not just do it on the adnin? for bulk reasons?
#region: hedge & lev
# 1.) oneway/hedged-------------------------------------------------------------
this_setPositionModeResponse = exchange.set_position_mode(hedged=True, symbol=symbol_phemex)
# messages = messages + f'this_setPositionModeResponse::{this_setPositionModeResponse}<BR>\n'
# print(messages)

# 2.) leverage (cross and max leverage)-----------------------------------------
params = {'hedged': True}
setThisLev = fn_maxLeverage(symbol_phemex) * -1 #negative makes it cross
this_setLeverageResponse = exchange.set_leverage(leverage=setThisLev, symbol=symbol_phemex, params=params)
# messages = messages + f'this_setLeverageResponse::{this_setLeverageResponse}<BR>\n'
# print(messages)
#endregion


# 3.) the long================================entry long==============================================long entry
if tv_side == 'long':
    type   = "Market"
    side   = "Buy"
    amount = int_amountContracts
    price  = None
    params = {
        'posSide': 'Long',
        'stopLoss': {'triggerPrice': price_sl},
        'clOrdID': 'M' + side[:1] + 'e' + signalID, # Market [e]ntry
    }
    if not useTP:
        pass # do it below in the Limit
    if not useSL:
        params.pop('stopLoss', None)   # remove 'stopLoss' if present
    b_entrySuccessful = False
    try:
        r_cO_market_long = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
        messages = messages + f'''
symbol::::::::{r_cO_market_long['info']['symbol']}
orderType:::::{r_cO_market_long['info']['orderType']}
side::::::::::{r_cO_market_long['info']['side']}
orderQtyRq::::{r_cO_market_long['info']['orderQtyRq']}
clOrdID:::::::{r_cO_market_long['info']['clOrdID']}
actionTimeNs::{fn_epochIso(r_cO_market_long['info']['actionTimeNs'])}
stopDirection::{r_cO_market_long['info']['stopDirection']}
trigger::::::::{r_cO_market_long['info']['trigger']}
timeInForce::::{r_cO_market_long['info']['timeInForce']}
stopPxRp::{r_cO_market_long['info']['stopPxRp']}
priceRp:::{r_cO_market_long['info']['priceRp']} (wrong if market order)
tpPxRp::::{r_cO_market_long['info']['tpPxRp']}:::takeProfitRp::{r_cO_market_long['info']['takeProfitRp']}
slPxRp::::{r_cO_market_long['info']['slPxRp']}:::stopLossRp::::{r_cO_market_long['info']['stopLossRp']}
            '''
        # execStatus = r_cO_market_long['info']['execStatus']
        ordStatus  = r_cO_market_long['info']['ordStatus']
        # messages = messages + f'execStatus::{execStatus}\n'
        # messages = messages + f'ordStatus:::{ordStatus}\n'
        # written = fn_jsonResultsToFile('r_cO_market_long', r_cO_market_long, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
        # print('success!, ctrl-click: L@@K *L*', written)
        if ordStatus != 'Suspended':
            b_entrySuccessful = True
    except Exception as e:
        thisErrorMessage = str(e)
        messages = messages + f'r_cO_market_long_ERROR::{thisErrorMessage}\n'
    if useTP:
        # `````````````````````````````````````````tp long`````````````````````````````````````````````long tp limit
        type   = "Limit"
        side   = "Sell"
        amount = int_amountContracts
        price  = price_tp
        params = {
            'posSide': 'Long',
            'clOrdID': 'L' + side[:1] + 'tp' + signalID, 
            "triggerType": "ByLastPrice", 
            'closeOnTrigger': True
        }
        if b_entrySuccessful == True:
            try:
                r_cO_limitTP_long = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
                messages = messages + f'''
orderType:::::{r_cO_limitTP_long['info']['orderType']}
side::::::::::{r_cO_limitTP_long['info']['side']}
orderQtyRq::::{r_cO_limitTP_long['info']['orderQtyRq']}
clOrdID:::::::{r_cO_limitTP_long['info']['clOrdID']}
actionTimeNs::{fn_epochIso(r_cO_limitTP_long['info']['actionTimeNs'])}
stopDirection::{r_cO_limitTP_long['info']['stopDirection']}
trigger::::::::{r_cO_limitTP_long['info']['trigger']}
timeInForce::::{r_cO_limitTP_long['info']['timeInForce']}
stopPxRp::{r_cO_limitTP_long['info']['stopPxRp']}
priceRp:::{r_cO_limitTP_long['info']['priceRp']}
tpPxRp::::{r_cO_limitTP_long['info']['tpPxRp']}:::takeProfitRp::{r_cO_limitTP_long['info']['takeProfitRp']}
slPxRp::::{r_cO_limitTP_long['info']['slPxRp']}:::stopLossRp::::{r_cO_limitTP_long['info']['stopLossRp']}
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^'''
                # written = fn_jsonResultsToFile('r_cO_limitTP_long', r_cO_limitTP_long, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
                # print('success!, ctrl-click: L@@K *L*', written)
            except Exception as e:
                thisErrorMessage = str(e)
                messages = messages + f'r_cO_limitTP_long_ERROR::{thisErrorMessage}\n'
# 4.) the short==========================entry short===================================================short entry
elif tv_side == 'short':
    type   = "Market"
    side   =  "Sell"
    amount = int_amountContracts
    price  = None
    params = {
        'posSide': 'Short',
        'stopLoss': {'triggerPrice': price_sl},
        'clOrdID': 'M' + side[:1] + 'e' + signalID, # Market [e]ntry
    }
    if not useTP:
        pass # do it below in the Limit
    if not useSL:
        params.pop('stopLoss', None)   # remove 'stopLoss' if present
    b_entrySuccessful = False
    try:
        r_cO_market_short = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
        messages = messages + f'''
symbol::::::::{r_cO_market_short['info']['symbol']}
orderType:::::{r_cO_market_short['info']['orderType']}
side::::::::::{r_cO_market_short['info']['side']}
orderQtyRq::{r_cO_market_short['info']['orderQtyRq']}
clOrdID:::::::{r_cO_market_short['info']['clOrdID']}
actionTimeNs::{fn_epochIso(r_cO_market_short['info']['actionTimeNs'])}
stopDirection::{r_cO_market_short['info']['stopDirection']}
trigger::::::::{r_cO_market_short['info']['trigger']}
timeInForce::::{r_cO_market_short['info']['timeInForce']}
stopPxRp::{r_cO_market_short['info']['stopPxRp']}
priceRp:::{r_cO_market_short['info']['priceRp']} (wrong if market order)
tpPxRp::::{r_cO_market_short['info']['tpPxRp']}
slPxRp::::{r_cO_market_short['info']['slPxRp']}
tpPxRp::::{r_cO_market_short['info']['tpPxRp']}:::takeProfitRp::{r_cO_market_short['info']['takeProfitRp']}
slPxRp::::{r_cO_market_short['info']['slPxRp']}:::stopLossRp::::{r_cO_market_short['info']['stopLossRp']}
            '''
        # execStatus = r_cO_market_short['info']['execStatus']
        ordStatus  = r_cO_market_short['info']['ordStatus']
        # messages = messages + f'execStatus::{execStatus}\n'
        # messages = messages + f'ordStatus:::{ordStatus}\n'
        written = fn_jsonResultsToFile('r_cO_market_short', r_cO_market_short, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
        print('success!, ctrl-click: L@@K *L*', written)
        if ordStatus != 'Suspended':
            b_entrySuccessful = True
    except Exception as e:
        thisErrorMessage = str(e)
        messages = messages + f'r_cO_market_short_ERROR::{thisErrorMessage}\n'
    if useTP:
        # ```````````````````````````````````````tp short`````````````````````````````````````````````short tp limit
        type   = "Limit"
        side   =  "Buy"
        amount = int_amountContracts
        price  = price_tp
        params = {
            'posSide': 'Short',
            'clOrdID': 'L' + side[:1] + 'tp' + signalID, 
            "triggerType": "ByLastPrice", 
            'closeOnTrigger': True,
            'reduceOnly': True,
        }
        if b_entrySuccessful == True:
            try:
                r_cO_limitTP_short = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
                messages = messages + f'''
orderType:::::{r_cO_limitTP_short['info']['orderType']}
side::::::::::{r_cO_limitTP_short['info']['side']}
orderQtyRq::::{r_cO_limitTP_short['info']['orderQtyRq']}
clOrdID:::::::{r_cO_limitTP_short['info']['clOrdID']}
actionTimeNs::{fn_epochIso(r_cO_limitTP_short['info']['actionTimeNs'])}
stopDirection::{r_cO_limitTP_short['info']['stopDirection']}
trigger::::::::{r_cO_limitTP_short['info']['trigger']}
timeInForce::::{r_cO_limitTP_short['info']['timeInForce']}
stopPxRp::{r_cO_limitTP_short['info']['stopPxRp']}
priceRp:::{r_cO_limitTP_short['info']['priceRp']}
tpPxRp::::{r_cO_limitTP_short['info']['tpPxRp']}:::takeProfitRp::{r_cO_limitTP_short['info']['takeProfitRp']}
slPxRp::::{r_cO_limitTP_short['info']['slPxRp']}:::stopLossRp::::{r_cO_limitTP_short['info']['stopLossRp']}
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^'''
                written = fn_jsonResultsToFile('r_cO_limitTP_short', r_cO_limitTP_short, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
                print('success!, ctrl-click: L@@K *L*', written)
            except Exception as e:
                thisErrorMessage = str(e)
                messages = messages + f'r_cO_limitTP_short_ERROR::{thisErrorMessage}\n'
# no order creation-------------------------------------------------------------
else:
    messages = messages + f'::no order creation::\n'
    
print(messages)