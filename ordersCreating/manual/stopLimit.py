#region: foo
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[1] / 'gcf_placeOrderLoop'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc, fn_contractQty
import re
sys.path.append(str(Path(__file__).resolve().parents[0] / 'tickshare'))
from shared_price_reader import get_price
# for path in sys.path:
#     print(path)
    

messages = '' # 'prefix'   
#endregion
thisSubAcct   = 'gift' #||||||||||||||**11111111111
coin          = ('portal.P.P.P.P.P.P.P.P.P.P.P.P.P.P.P.P.P.P.P').upper() # ||||**22222222222
tv_side       = 'long' # |||||||||||||**33333333333
price_limTrig = '0.0226' # **** 'auto' or '0.0.0.00.0.0.0718'
price_limPrice= 0.0227 # **** exact price ohne quotes, or 'auto' ****
percentOfAccount = 0.03 # ||||||||||||**44444444444 just prefix percentOfAccount with
size             = 0 # ||||||||||||**44444444444 number to force size. ex 70.06
useTP            = True # ||||||||**5555555555||||||||
useSL            = True # ||||||||**5555555555||||||||
deltaPNL         = 5.7 # ||||||||**6666666666||||||||
makerTaker       = 'taker' # 'taker' or ''

exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
# mark = fn_markPrice(symbol_phemex)['markPrice']
mark = get_price(symbol_phemex)

# vvv prices start vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
# trigger is either slightly away from mark or trigger defined... 
if price_limTrig == 'auto':
    # if long StopLimit long, gotta be above to be maker
    price_limTrig = mark * (1.00221 if tv_side == 'long' else 0.997 if tv_side == 'short' else 'ERROR__tv_side')
else:
    try:
        float(float((m.group(1) if (m := re.match(r'^.*?\.([^\.]*\.[^\.]*)$', price_limTrig)) else price_limTrig)))
        price_limTrig  = float((m.group(1) if (m := re.match(r'^.*?\.([^\.]*\.[^\.]*)$', price_limTrig)) else price_limTrig))
    except (ValueError, TypeError):
        price_limTrig = 'ERROR__price_limTrig'

# ...then limit price is slightly away from trigger (or override)
if makerTaker == 'taker' and price_limPrice == 'auto': # new
    price_limPrice = price_limTrig * (1.00221 if tv_side == 'long' else 0.99779)
elif price_limPrice == 'auto':
    price_limPrice = price_limTrig * (0.99779 if tv_side == 'long' else 1.00221) # if long, gotta be under to be maker

# finally tp/sl based on limit price--------------------------------------------
sign     = 1 if tv_side == 'long' else -1
print('price_limPrice::', price_limPrice)
print('mark::', mark)
price_tp = price_limPrice * (1 + sign * (deltaPNL / 100))
price_sl = price_limPrice * (1 - sign * (deltaPNL / 100))
# ^^^ prices end ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#region: price entry validation--------------------------------------------------------
if (
    (tv_side == 'long' and not (
        (price_limTrig > 
        mark) 
        and
        (price_limTrig > 
        price_limPrice)
        )
    )
    or
    (tv_side == 'short' and not (
        (mark > 
        price_limTrig)
        and
        (price_limPrice >
        price_limTrig)
        )
    )
):
    str_mark, str_price_limTrig, str_price_limPrice = str(mark), str(price_limTrig), str(price_limPrice)
    compare_str = ('(price_limTrig > mark) and (price_limTrig > price_limPrice) )\n' + 
                   str_price_limTrig + " > " + str_mark + " and " + 
                   str_price_limPrice + " > " + str_price_limPrice
                   if tv_side == "long" else 
                   '(mark > price_limTrig) and (price_limPrice > price_limTrig)\n' + 
                   str_price_limPrice + " > " + str_price_limTrig + " > " + str_mark)
    print(f'ERROR: check coin, side and trigger; is this true?::{compare_str}')
    # quit() let it go in case you want taker by putting price on other side of current for immediate fill
#endregion
if percentOfAccount < 1:
    int_amountContracts = fn_contractQty(symbol_phemex, mark, percentOfAccount, thisSubAcct) #bestBid/either one
else:
    int_amountContracts = size

signalID = str(fn_epochIso('now_epoch'))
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
# `````````````````````````````````````````-- ----`````````````````````````````````````````````---- -- -----
type   = 'StopLimit'
side   = 'Buy' if tv_side == 'long' else 'Sell'
amount = int_amountContracts
price  = price_limPrice

params = {
    'posSide': 'Long' if tv_side == 'long' else 'Short',
    'clOrdID': 'SL' + side[:1] + signalID, # [S]top [L]imit
    
    'triggerType'   : 'ByLastPrice', 
    'timeInForce'   : 'GoodTillCancel',
    'closeOnTrigger': False, 
    'reduceOnly'    : False,
    
    'takeProfit': {'triggerPrice': price_tp},
    'stopPrice' : price_limTrig,    
    'stopLoss'  : {'triggerPrice': price_sl}
}
if not useTP:
    params.pop('takeProfit', None) # remove 'takeProfit' if present
if not useSL:
    params.pop('stopLoss', None)   # remove 'stopLoss' if present
    
try:
    r_cO_stopLimit = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
    messages = messages + f'''vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
sub-acct::{thisSubAcct}
now:::::::{fn_epochIso('now_iso')}
poa/size::{str(percentOfAccount)}/{str(size)}
useTP/useSL/deltaPNL::{useTP}/{useSL}/{deltaPNL}
mark:::{mark}
stop:::{price_limTrig}
price::{price_limPrice}
tp:::::{price_tp}
sl:::::{price_sl}

symbol::::::::{r_cO_stopLimit['info']['symbol']}
orderType:::::{r_cO_stopLimit['info']['orderType']}
side::::::::::{r_cO_stopLimit['info']['side']}
clOrdID:::::::{r_cO_stopLimit['info']['clOrdID']}
orderQtyRq::::{r_cO_stopLimit['info']['orderQtyRq']}
actionTimeNs::{fn_epochIso(r_cO_stopLimit['info']['actionTimeNs'])}
stopDirection::{r_cO_stopLimit['info']['stopDirection']}
trigger::::::::{r_cO_stopLimit['info']['trigger']}
timeInForce::::{r_cO_stopLimit['info']['timeInForce']}
stopPxRp::{r_cO_stopLimit['info']['stopPxRp']}
priceRp:::{r_cO_stopLimit['info']['priceRp']} 
tpPxRp::::{r_cO_stopLimit['info']['tpPxRp']}:::takeProfitRp::{r_cO_stopLimit['info']['takeProfitRp']}
slPxRp::::{r_cO_stopLimit['info']['slPxRp']}:::stopLossRp::::{r_cO_stopLimit['info']['stopLossRp']}
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^'''
    # written = fn_jsonResultsToFile('r_cO_stopLimit', r_cO_stopLimit, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
    # print('success!, ctrl-click: L@@K *L*', written)
except Exception as e:
    thisErrorMessage = str(e)
    messages = messages + f'r_cO_stopLimit_ERROR::{thisErrorMessage}\n'
    messages = messages + f'''vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
sub-acct::{thisSubAcct}
now:::::::{fn_epochIso('now_iso')}
poa/size::{str(percentOfAccount)}/{str(size)}
useTP/useSL/deltaPNL::{useTP}/{useSL}/{deltaPNL}
mark:::{mark}
stop:::{price_limTrig}
price::{price_limPrice}
tp:::::{price_tp}
sl:::::{price_sl}

symbol::::::::{symbol_phemex}
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^'''

print(messages)
