#region: foo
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
thisSubAcct      = 'gift' #||||||||||||||1of3||||LONG|||||||||||||||||||||||
coin             = ('pippin.P.P.P').upper() #|||||2of3||||LONG|||||||||||||||||||||||
priceBuy_limTrig = '0.0.0.0.8.3.0.0.0.0.0.0.0.0.34037' #|||||||||3of3|||LONG||||||||||||||||||||||||
percentOfAccount = 0.03 # ||||||||**444444444||||||||||||||||||||||||||||||||||||||
size             = 0 # ||||||||**444444444||||||||||||||||||||||||||||||||||||||
#region: foo
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
messages = 'prefix'   

#endregion
# quick entry-------------------------------------------------------------------
#region: foo

symbol_phemex       = fn_phemexSymbolFromTVsymbol(coin)

# atr for tp/sl-----------------------------------------------------------------
# json_atrClose       = fn_atrClose(symbol_phemex)
# float_atr           = round(json_atrClose['atr'], 6)

# mark for contractQty and price entry validation-------------------------------
# def fn_contractQty(symbolPhemex, tv_close, percentOfAccount, subAcct):
# mark = mark_spacetime['markPrice']
# mark_spacetime = fn_markPrice(symbol_phemex)
# mark = fn_markPrice(symbol_phemex)['markPrice']
mark = get_price(symbol_phemex)
# int_amountContracts = fn_contractQty(symbol_phemex, mark, 0.03, thisSubAcct) # |}|}$|}|}|$}|}|$}|}|$}|}}$|}|}$|}}|$}}|$}-----
if percentOfAccount < 1:
    int_amountContracts = fn_contractQty(symbol_phemex, mark, percentOfAccount, thisSubAcct) #bestBid/either one
else:
    int_amountContracts = size
#endregion
# ********** this is LONG ********************
priceBuy_limTrig = float((m.group(1) if (m := re.match(r'^.*?\.([^\.]*\.[^\.]*)$', priceBuy_limTrig)) else priceBuy_limTrig))
priceBuy_tp       = priceBuy_limTrig * 1.0126 
# priceBuy_sl     = priceBuy_limTrig * 0.9874 
 #region: foo

# price entry validation--------------------------------------------------------
# if not (priceBuy_tp       > 
#         priceBuy_limTrig  > 
#         priceBuy_sl       
#         ) and (
#         priceBuy_limTrig  > 
#         mark 
#         ) :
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

# 3.) the long------------------------------------------------------------------
type   = "Stop"
side   =  "Buy"
amount = int_amountContracts
price  = priceBuy_limTrig
params = {
    'posSide': 'Long',
    # 'takeProfit': {'triggerPrice': priceBuy_tp},
    'stopPrice': priceBuy_limTrig,    
    # 'stopLoss': {'triggerPrice': priceBuy_sl}
}
thisBuyResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)

written = fn_jsonResultsToFile('thisBuyResponse', thisBuyResponse, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
print('success!, ctrl-click: L@@K *L*', written)

# print(f'{symbol_phemex}; float_atr::{float_atr} mark::{mark} int_amountContracts::{int_amountContracts}')
#endregion
print(f'{symbol_phemex}; mark::{mark} int_amountContracts::{int_amountContracts}')