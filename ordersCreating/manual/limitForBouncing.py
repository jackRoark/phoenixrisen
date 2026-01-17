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
messages = '' # 'prefix'   
#endregion 
thisSubAcct   = 'gift' #||||||||||||||**11111111111
coin          = ('brev.P.P.P.P.P.P').upper() # ||||**22222222222
tv_side       = 'short' # |||||||||||||**33333333333
price_limTrig = '0.5.0.0.0.0.0.0.0.5071' # |||||||||||||**3.5 3.5 3.5 
percentOfAccount = 0.03 # |||*30*||||**44444444444 just prefix percentOfAccount with
size             = 0 # ||||||||||||**44444444444 number to force size. ex 70.06
useTP            = True # ||||||||**5555555555||||||||
useSL            = True # ||||||||**5555555555||||||||
deltaPNL         = 2.26 # ||||||||**6666666666||||||||

exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
# mark = fn_markPrice(symbol_phemex)['markPrice']
mark = get_price(symbol_phemex)

# vvv prices start vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
# trigger is either slightly away from mark or trigger defined... 
if price_limTrig == 'auto':
    # if long reg Limit long, gotta be below to be maker
    price_limTrig = mark * (0.99779 if tv_side == 'long' else 1.00221 if tv_side == 'short' else 'ERROR__tv_side')
else:
    try:
        float(float((m.group(1) if (m := re.match(r'^.*?\.([^\.]*\.[^\.]*)$', price_limTrig)) else price_limTrig)))
        price_limTrig  = float((m.group(1) if (m := re.match(r'^.*?\.([^\.]*\.[^\.]*)$', price_limTrig)) else price_limTrig))
    except (ValueError, TypeError):
        price_limTrig = 'ERROR__price_limTrig'

# finally tp/sl based on limit price--------------------------------------------
sign     = 1 if tv_side == 'long' else -1
price_tp = price_limTrig * (1 + sign * (deltaPNL / 100))
price_sl = price_limTrig * (1 - sign * (deltaPNL / 100))
# ^^^ prices end ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#region: price entry validation--------------------------------------------------------
if (
    (tv_side == 'long' and not (
        mark > 
        price_limTrig #> 
        #price_limPrice
        )
        )
    or
    (tv_side == 'short' and not (
        #price_limPrice > 
        price_limTrig > 
        mark
        )
        )
):
    str_mark, str_price_limTrig= str(mark), str(price_limTrig)#, str(price_limPrice)
    compare_str = (str_mark + " > " + str_price_limTrig#  + " > "+ str_price_limPrice
                   if tv_side == "long" else 
                   str_price_limTrig + " > " + str_mark)
    print(f'ERROR: check coin, side and trigger; is this true?::{compare_str}')
    # quit() let it go in case you want taker by putting price on other side of current for immediate fill
#endregion
if percentOfAccount < 1:
    print(f'{symbol_phemex}, {mark}, {percentOfAccount}')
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
type   = 'Limit'
side   = 'Buy' if tv_side == 'long' else 'Sell'
amount = int_amountContracts
price  = price_limTrig

params = {
    'posSide': 'Long' if tv_side == 'long' else 'Short',
    'clOrdID': 'L' + side[:1] + signalID, 
    
    'triggerType'   : 'ByLastPrice', 
    'timeInForce'   : 'GoodTillCancel',
    'closeOnTrigger': False, 
    'reduceOnly'    : False,
    
    # can only set up market tp/sl because order hasn't been placed yet
    'takeProfit': {'triggerPrice': price_tp},
    'stopPrice' : price_limTrig,    
    'stopLoss'  : {'triggerPrice': price_sl}
}
if not useTP:
    params.pop('takeProfit', None) # remove 'takeProfit' if present
if not useSL:
    params.pop('stopLoss', None)   # remove 'stopLoss' if present

try:
    r_cO_limit = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
    messages = messages + f'''vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
sub-acct::{thisSubAcct}
now:::::::{fn_epochIso('now_iso')}
poa/size::{str(percentOfAccount)}/{str(size)}
useTP/useSL/deltaPNL::{useTP}/{useSL}/{deltaPNL}
mark:::{mark}
stop:::{price_limTrig}
price::na (regular limit, same as stop)
tp:::::{price_tp}
sl:::::{price_sl}

symbol::::::::{r_cO_limit['info']['symbol']}
orderType:::::{r_cO_limit['info']['orderType']}
side::::::::::{r_cO_limit['info']['side']}
clOrdID:::::::{r_cO_limit['info']['clOrdID']}
orderQtyRq::::{r_cO_limit['info']['orderQtyRq']}
actionTimeNs::{fn_epochIso(r_cO_limit['info']['actionTimeNs'])}
stopDirection::{r_cO_limit['info']['stopDirection']}
trigger::::::::{r_cO_limit['info']['trigger']}
timeInForce::::{r_cO_limit['info']['timeInForce']}
stopPxRp::{r_cO_limit['info']['stopPxRp']}
priceRp:::{r_cO_limit['info']['priceRp']} 
tpPxRp::::{r_cO_limit['info']['tpPxRp']}:::takeProfitRp::{r_cO_limit['info']['takeProfitRp']}
slPxRp::::{r_cO_limit['info']['slPxRp']}:::stopLossRp::::{r_cO_limit['info']['stopLossRp']}
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^'''
except Exception as e:
    thisErrorMessage = str(e)
    messages = messages + f'r_cO_limit_ERROR::{thisErrorMessage}\n'

print(messages)
