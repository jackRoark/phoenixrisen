#region: foo
# works on venv_closedPNL or C:/Users/newye/AppData/Local/Programs/Python/Python39/python.exe

# was going to call this orderCreate_manual_LOCAL.py but am going to have several
# so I shortened it
################################################  
############  breakouts mit tp/sl
################################################  
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroonHTFs_v2'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc

thisSubAcct = 'sieben' #|}|}|}}|}|}|}}|}|}|}|}|}|}|}|}|}|}|}|}|}|}||}|}|}}|}|}|}}|}$|}|}|$}|}|$}|}|$}|}}$|}|}$|}}$}|}|$}-----
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
messages = 'prefix'   

#endregion
# quick entry-------------------------------------------------------------------
coin        = 'etc' #||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
#region: foo

symbol_phemex       = fn_phemexSymbolFromTVsymbol(coin)

# atr for tp/sl-----------------------------------------------------------------
json_atrClose       = fn_atrClose(symbol_phemex)
float_atr           = round(json_atrClose['atr'], 6)

# mark for contractQty and price entry validation-------------------------------
# def fn_contractQty(symbolPhemex, tv_close, percentOfAccount, subAcct):
mark_spacetime = fn_markPrice(symbol_phemex)
mark = mark_spacetime['markPrice']
int_amountContracts = fn_contractQty(symbol_phemex, mark, 0.03, thisSubAcct) # |}|}$|}|}|$}|}|$}|}|$}|}}$|}|}$|}}|$}}|$}-----

# priceBuy_tp       = 44444
# priceBuy_limTrig  = 44444 # priceRp
# priceBuy_sl       = 44444

# priceSell_sl      = 44444
# priceSell_limTrig = 44444
# priceSell_tp      = 44444

# in the order of tv's long/short position tools 
#endregion
priceBuy_limTrig  = 27.042 #||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
priceBuy_tp       = 27.781 #||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
priceBuy_sl       = 26.507 #||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
 
priceSell_limTrig = 24.426 #||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
priceSell_tp      = 23.687 #||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
priceSell_sl      = 24.990 #||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
#region: foo

# price entry validation--------------------------------------------------------
if not (priceBuy_tp       > 
        priceBuy_limTrig  > 
        priceBuy_sl       
        ) and (            
        priceSell_sl      >          
        priceSell_limTrig >              
        priceSell_tp                     
        ) and (
        priceBuy_limTrig  > 
        mark 
        ) and (
        mark >    
        priceSell_limTrig
        ):
    print('check prices')
    quit()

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
    'takeProfit': {'triggerPrice': priceBuy_tp},
    'stopPrice': priceBuy_limTrig,    
    'stopLoss': {'triggerPrice': priceBuy_sl}
}
thisBuyResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)

# 4.) the short-----------------------------------------------------------------
type   = "Stop"
side   =  "Sell"
amount = int_amountContracts
price  = priceSell_limTrig
params = {
    'posSide': 'Short',
    'takeProfit': {'triggerPrice': priceSell_tp},
    'stopPrice': priceSell_limTrig,    
    'stopLoss': {'triggerPrice': priceSell_sl}
}
thisSellResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)

written = fn_jsonResultsToFile('thisBuyResponse', thisBuyResponse, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
print('success!, ctrl-click: ', written)
written = fn_jsonResultsToFile('thisSellResponse', thisSellResponse, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
print('success!, ctrl-click: ', written)

print(f'{symbol_phemex}; float_atr::{float_atr} mark::{mark} int_amountContracts::{int_amountContracts}')
#endregion