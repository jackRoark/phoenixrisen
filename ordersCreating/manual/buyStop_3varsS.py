#region: foo
# SELL STOP


# why do you need the mark price for his if it's a buyStop?
#     use the stopPrice to get the contractQty, no?


# works on venv_closedPNL or C:/Users/newye/AppData/Local/Programs/Python/Python39/python.exe

from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_placeOrderLoop'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
import re
sys.path.append(str(Path(__file__).resolve().parents[0] / 'tickshare'))
from shared_price_reader import get_price

#endregion
thisSubAcct       = 'gift' #|||||||||||1of3||||SHORT|||||||||||||||||||||||||||
coin              = ('luna2.P.P.P.P.P.P.P.P.P.P').upper() #||2of3||||SHORT|||||||||||||||||||||||||||
priceSell_limTrig = '0.0.0.1.0.0.0.0.0.0.0.0.0.0.0.0.1249' #||||||3of3|SHORT|||||||||||||||||||||||||||
percentOfAccount  = 0.03 # ||||||||**444444444|||||||c|||||||||||||||||||||||||||||||
size              = 0 # ||||||||**444444444||||||||||||||||||||||||||||||||||||||
#region: fn, message
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
messages = 'prefix'   

# quick entry-------------------------------------------------------------------
#endregion
#region: foo

symbol_phemex       = fn_phemexSymbolFromTVsymbol(coin)

# atr for tp/sl-----------------------------------------------------------------
# json_atrClose       = fn_atrClose(symbol_phemex)
# float_atr           = round(json_atrClose['atr'], 6)

# mark for contractQty and price entry validation-------------------------------
# def fn_contractQty(symbolPhemex, tv_close, percentOfAccount, subAcct):
# mark_spacetime = fn_markPrice(symbol_phemex)
# mark = mark_spacetime['markPrice']
mark = get_price(symbol_phemex)
# int_amountContracts = fn_contractQty(symbol_phemex, mark, 0.03, thisSubAcct) # |}|}$|}|}|$}|}|$}|}|$}|}}$|}|}$|}}|$}}|$}-----
if percentOfAccount < 1:
    int_amountContracts = fn_contractQty(symbol_phemex, mark, percentOfAccount, thisSubAcct) #bestBid/either one
else:
    int_amountContracts = size

# priceBuy_tp       = 44444
# priceSell_limTrig  = 44444 # priceRp
# priceBuy_sl       = 44444

# priceSell_sl      = 44444
# priceSell_limTrig = 44444
# priceSell_tp      = 44444

# in the order of tv's long/short position tools 
#endregion
# ********* this is SHORT ********************
priceSell_limTrig = float((m.group(1) if (m := re.match(r'^.*?\.([^\.]*\.[^\.]*)$', priceSell_limTrig)) else priceSell_limTrig))
priceSell_tp      = priceSell_limTrig * 0.9874 
# priceSell_sl    = priceSell_limTrig * 1.0126 
#region: foo

# price entry validation--------------------------------------------------------
# if not (            
#         priceSell_sl      >          
#         priceSell_limTrig >              
#         priceSell_tp                     
#         ) and (
#         mark >    
#         priceSell_limTrig
#         ):
#     print('check prices')
#     quit()

#region: hedge & lev
# 1.) oneway/hedged-------------------------------------------------------------
this_setPositionModeResponse = exchange.set_position_mode(hedged=True, symbol=symbol_phemex)
messages = messages + f'this_setPositionModeResponse::{this_setPositionModeResponse}<BR>\n'
# print(messages)

# 2.) leverage (cross and max leverage)-----------------------------------------
# params = {'leverageRr': 0} #, 'longLeverageRr'=4, 'shortLeverageRr'=2 # for oneway
params = {'hedged': True}
setThisLev = fn_maxLeverage(symbol_phemex) * -1 #negative makes it cross
this_setLeverageResponse = exchange.set_leverage(leverage=setThisLev, symbol=symbol_phemex, params=params)
messages = messages + f'this_setLeverageResponse::{this_setLeverageResponse}<BR>\n'
# print(messages)
#endregion

# 4.) the short-----------------------------------------------------------------
type   = "Stop"
side   =  "Sell"
amount = int_amountContracts
price  = priceSell_limTrig
params = {
    'posSide': 'Short',
    # 'takeProfit': {'triggerPrice': priceSell_tp},
    'stopPrice': priceSell_limTrig,    
    # 'stopLoss': {'triggerPrice': priceSell_sl}
}
thisSellResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)

written = fn_jsonResultsToFile('thisSellResponse', thisSellResponse, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
print('success!, ctrl-click: L@@K *L*', written)

# print(f'{symbol_phemex}; float_atr::{float_atr} mark::{mark} int_amountContracts::{int_amountContracts}')
print(f'{symbol_phemex}; mark::{mark} int_amountContracts::{int_amountContracts}')
#endregion