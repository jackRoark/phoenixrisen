#region: foo
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[1] / 'gcf_placeOrderLoop'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc, fn_contractQty
import re
messages = '' # 'prefix'   
#endregion
thisSubAcct   = 'five' #||||||||||||||**11111111111
coin          = ('tree').upper() # ||||**22222222222
tv_side       = 'long' # |||||||||||||**33333333333
price_limTrig = '0.0.0.0.0.0.0.0.0.0.0.4705' # |||||||||||||**3.5 3.5 3.5 
# just prefix percentOfAccount with number to force size. ex 70.06
percentOfAccount = 0.01 # ||||||||||||**44444444444
size             = 0 # ||||||||||||||**44444444444
# I'm defining the trigger first...then the limit price beyond trigger
price_limTrig  = float((m.group(1) if (m := re.match(r'^.*?\.([^\.]*\.[^\.]*)$', price_limTrig)) else price_limTrig))
# price_tp       = price_limTrig * (1.0126 if tv_side == 'long' else 0.9874)
# price_limPrice = price_limTrig * (1.00221 if tv_side == 'long' else 0.99779)
price_limPrice = price_limTrig * (0.99779 if tv_side == 'long' else 1.00221)

exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
mark = fn_markPrice(symbol_phemex)['markPrice']
# price entry validation--------------------------------------------------------
if (
    (tv_side == 'long' and not (
        mark > 
        price_limTrig > 
        price_limPrice)
        )
    or
    (tv_side == 'short' and not (
        price_limPrice > 
        price_limTrig > 
        mark))
):
    str_mark, str_price_limTrig, str_price_limPrice = str(mark), str(price_limTrig), str(price_limPrice)
    compare_str = (mark::str_mark + " > " + str_price_limTrig + " > " + str_price_limPrice
                   if tv_side == "long" else 
                   str_price_limPrice + " > " + str_price_limTrig + " > " + str_mark)
    print(f'check coin, side and trigger; is this true?::{compare_str}')
    # quit() let it go in case you want taker by putting price on other side of current for immediate fill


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
type   = 'LimitIfTouched'
side   = 'Buy' if tv_side == 'long' else 'Sell'
amount = int_amountContracts
price  = price_limPrice
print(f'''
type  ::{type  }
side  ::{side  }
amount::{amount}
price ::{price }
''')

params = {
    'posSide': 'Long' if tv_side == 'long' else 'Short',
    'clOrdID': 'LIT' + side[:1] + signalID, 
    
    'triggerType'   : 'ByLastPrice', 
    'timeInForce'   : 'GoodTillCancel',
    'closeOnTrigger': False, 
    'reduceOnly'    : False,
    
    # 'takeProfit': {'triggerPrice': price_tp},
    'stopPrice' : price_limTrig,    
    # 'stopLoss'  : {'triggerPrice': priceBuy_sl}
}
import pprint
pprint.pprint(params)
# print();quit()
try:
    # response, createOrder, LimitIfTouched
    r_cO_limitIfTouched = exchange.createOrder(symbol_phemex, type, side, amount, price, params) 
    messages = messages + f'''
symbol:::::::::{r_cO_limitIfTouched['info']['symbol']}
orderType::::::{r_cO_limitIfTouched['info']['orderType']}
side:::::::::::{r_cO_limitIfTouched['info']['side']}
orderQtyRq:::::{r_cO_limitIfTouched['info']['orderQtyRq']}
stopPxRp:::::::{r_cO_limitIfTouched['info']['stopPxRp']}
priceRp::::::::{r_cO_limitIfTouched['info']['priceRp']}
stopDirection::{r_cO_limitIfTouched['info']['stopDirection']}
'''
    written = fn_jsonResultsToFile('r_cO_limitIfTouched', r_cO_limitIfTouched, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
    print('success!, ctrl-click: L@@K *L*', written)
except Exception as e:
    thisErrorMessage = str(e)
    messages = messages + f'long_tp_ERROR::{thisErrorMessage}\n'

print(messages)
