# works on C:/Users/newye/AppData/Local/Programs/Python/Python39/python.exe
################################################  
############  breakouts OHNE sl
################################################  
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroonHTFs_v2'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc

thisSubAcct = 'eins'
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
messages = 'prefix'   

# quick entry-------------------------------------------------------------------
coin        = 'btc' #                 |||||||||||||||

symbol_phemex       = fn_phemexSymbolFromTVsymbol(coin)

# atr for TS--------------------------------------------------------------------
# json_atrClose       = fn_atrClose(symbol_phemex)
# float_atr           = round(json_atrClose['atr'], 6)

# mark for contractQty and price entry validation-------------------------------
mark_spacetime = fn_markPrice(symbol_phemex)
mark = mark_spacetime['markPrice']
int_amountContracts = fn_contractQty(symbol_phemex, mark, 0.03, thisSubAcct)

# in the order of tv's long/short position tools 
priceBuy_limTrig  = 63601.5 # priceRp |||||||||||||||
priceBuy_tp       = 63677.7 #         |||||||||||||||
priceBuy_sl       = 'noNoNo' #         |||||||||||||||

priceSell_limTrig = 63089.0 #         |||||||||||||||
priceSell_tp      = 63012.8 #         |||||||||||||||
priceSell_sl      = 'noNoNo' #         |||||||||||||||

# price entry validation--------------------------------------------------------
if not (priceBuy_tp       > 
        priceBuy_limTrig  
        ) and (            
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

# quit()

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

# 3.) the long------------------------------------------------------------------
type   = "Stop"
side   =  "Buy"
amount = int_amountContracts
price  = priceBuy_limTrig
params = {
    'posSide': 'Long',
    'takeProfit': {'triggerPrice': priceBuy_tp},
    'stopPrice': priceBuy_limTrig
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
    'stopPrice': priceSell_limTrig
}
thisSellResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)

# def fn_jsonResultsToFile(nameForFile, theData, inboundIsJSON=True, appendDateSuffix=True, sort_keys=True):
written = fn_jsonResultsToFile('thisBuyResponse', thisBuyResponse, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
print('success!, ctrl-click: ', written)
written = fn_jsonResultsToFile('thisSellResponse', thisSellResponse, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
print('success!, ctrl-click: ', written)