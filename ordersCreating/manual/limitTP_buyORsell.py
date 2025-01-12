#region: foo
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
import datetime
timeStart = datetime.datetime.utcnow()
print("time_______Start", timeStart)

#endregion
thisSubAcct = 'gift' #||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
#region: foo
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
messages = 'prefix'   

#endregion
# -------------------------------------------------------------------
coin = 'sxp' # |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
#region: foo
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)

#endregion

int_amountContracts = 293.4  # get using a fn of openPositions.py
priceSell_tp        = 0.2515
not finished, but why not just do it on the adnin? for bulk reasons?
#region: hedge & lev
# 1.) oneway/hedged-------------------------------------------------------------
this_setPositionModeResponse = exchange.set_position_mode(hedged=True, symbol=symbol_phemex)
messages = messages + f'this_setPositionModeResponse::{this_setPositionModeResponse}<BR>\n'
# print(messages)

# 2.) leverage (cross and max leverage)-----------------------------------------
params = {'hedged': True}
setThisLev = fn_maxLeverage(symbol_phemex) * -1 #negative makes it cross
this_setLeverageResponse = exchange.set_leverage(leverage=setThisLev, symbol=symbol_phemex, params=params)
messages = messages + f'this_setLeverageResponse::{this_setLeverageResponse}<BR>\n'
# print(messages)
#endregion

# # `````````````````````````````````````````tp long`````````````````````````````````````````````long tp limit
# type   = "Limit"
# side   =  "Sell"
# amount = int_amountContracts
# price  = priceBuy_tp
# params = {
#     'posSide': 'Long',
#     'clOrdID': "Lt " + coin, # long tp
#     "triggerType": "ByLastPrice", 
#     'closeOnTrigger': True
# }            
# ```````````````````````````````````````tp short`````````````````````````````````````````````short tp limit
type   = "Limit"
side   =  "Buy"
amount = int_amountContracts
price  = priceSell_tp
params = {
    'posSide': 'Short',
    # 'clOrdID': "St " + coin, # short tp
    "triggerType": "ByLastPrice", 
    'closeOnTrigger': True
}
try:
    thisOrderResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
    messages = messages + f'short_tp_response::{thisOrderResponse}<BR><BR>\n'
except Exception as e:
    thisErrorMessage = str(e)
    messages = messages + f'short_tp_ERROR::{thisErrorMessage}<BR><BR>\n'

print(messages)