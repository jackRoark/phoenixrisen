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
thisSubAcct   = 'gift' #|||||||||||||||||||||||||||||||||||||||||||||||**111111111
coin          = ('ena').upper() # ||||||||||||||||||||||||||||||||||||||||||**222222222
tv_side       = 'short' # ||||||||||||||**333333333
price_limTrig = '0.0.6712' # ||||||||||||||||||
# price_limTrig = float(re.sub(r'^(0\.)+', '0.', price_limTrig))
# price_limTrig = float(re.sub(r'^((.)\2*\.)+', r'\2.', price_limTrig))
price_limTrig = float((m.group(1) if (m := re.match(r'^.*?\.([^\.]*\.[^\.]*)$', price_limTrig)) else price_limTrig))
price_tp      = price_limTrig * (1.0126 if tv_side == 'long' else 0.9874)
# just prefix percentOfAccount with number to force size. ex 70.06
percentOfAccount = 0.03 # |||||||||||||||||||||||||||||||||||||||||||**444444444
size             = 00 # |||||||||||||||||||||||||||||||||||||||||||**444444444

exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
mark = fn_markPrice(symbol_phemex)['markPrice']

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
    
    'takeProfit': {'triggerPrice': price_tp},
    'stopPrice' : price_limTrig,    
    # 'stopLoss'  : {'triggerPrice': priceBuy_sl}
}
# import pprint
# pprint.pprint(params)
try:
    thisOrderResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
    messages = messages + f'''
orderType::::{thisOrderResponse['info']['orderType']}
orderQtyRq:::{thisOrderResponse['info']['orderQtyRq']}
price_tp:::::{thisOrderResponse['info']['orderQtyRq']}
priceRp::::::{thisOrderResponse['info']['priceRp']}
side:::::::::{thisOrderResponse['info']['side']}
symbol:::::::{thisOrderResponse['info']['symbol']}
stopPx:::::::{thisOrderResponse['info']['stopPx']}
trigger::::::{thisOrderResponse['info']['trigger']}
reduceOnly:::{thisOrderResponse['info']['reduceOnly']}
timeInForce::{thisOrderResponse['info']['timeInForce']}
  '''
except Exception as e:
    thisErrorMessage = str(e)
    messages = messages + f'long_tp_ERROR::{thisErrorMessage}\n'

print(messages)
