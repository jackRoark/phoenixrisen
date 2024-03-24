# works on C:/Users/newye/AppData/Local/Programs/Python/Python39/python.exe
################################################  
############  market buy with TS
################################################  
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroonHTFs_v2'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
import datetime
timeStart = datetime.datetime.utcnow()
print("time_______Start", timeStart)

thisSubAcct = 'eins' #||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
messages = 'prefix'   

# quick entry-------------------------------------------------------------------
coin = 'btc' # |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||

symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)

# atr for TS--------------------------------------------------------------------
json_atrClose = fn_atrClose(symbol_phemex)
float_atr     = round(json_atrClose['atr'], 6)
print("time____afterAtr", datetime.datetime.utcnow())

# mark for contractQty and price entry validation-------------------------------
mark_spacetime      = fn_markPrice(symbol_phemex)
mark                = mark_spacetime['markPrice']
int_amountContracts = fn_contractQty(symbol_phemex, mark, 0.03, thisSubAcct)
print(int_amountContracts)
print("time_aftercreOrd", datetime.datetime.utcnow())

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
type   = "Market"
side   =  "Buy"
amount = int_amountContracts #!!!!!!!!!!!!!!! put this back
amount = 0.001 #!!!!!!!!!!!!!!! put this back
price  = None
params = {
    'posSide': 'Long',    
    # 'stopLoss': {'triggerPrice': mark - float_atr}
}
thisBuyResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
print("time_createOrder", datetime.datetime.utcnow())

# 3.5) the trailing stop --------------------------------------------------------
type            = "Stop" 
side            = "Sell"
amount          = 0 # had as amountContracts which didn't anchor the ts to the open position 
price           = None # None if market, see stopPxEp below

# params
activationPrice = mark - float_atr # base when no trigger, otherwise: the trigger (can be anything? as long as it's less than last price?)
# activationPrice = mark - 1 
# activationPrice = 1 
trailValue      = -float_atr # offset (if position long: negative)
print(f'activationPrice::{activationPrice} trailValue::{trailValue}')

params = {
    'posSide': 'Long',    
    "triggerType": 'ByMarkPrice', 
    "stopPxRp": activationPrice,
    'closeOnTrigger': True,  
    "pegPriceType": "TrailingStopPeg", #TrailingStopPeg or TrailingTakeProfitPeg
    "pegOffsetValueRp": trailValue,
    "clOrdID": "a trailing stop (TrailingStopPeg)",
}
thisTrailResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
print("time_createOrder", datetime.datetime.utcnow())

# # 4.) the short-----------------------------------------------------------------
# type   = "Stop"
# side   =  "Sell"
# amount = int_amountContracts
# price  = priceSell_limTrig
# params = {
#     'posSide': 'Short',
#     'takeProfit': {'triggerPrice': priceSell_tp},
#     'stopPrice': priceSell_limTrig
# }
# thisSellResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)

# def fn_jsonResultsToFile(nameForFile, theData, inboundIsJSON=True, appendDateSuffix=True, sort_keys=True):
# written = fn_jsonResultsToFile('thisBuyResponse', thisBuyResponse, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
# print('success!, ctrl-click: ', written)
written = fn_jsonResultsToFile('thisTrailResponse', thisTrailResponse, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
print('success!, ctrl-click: ', written)
# written = fn_jsonResultsToFile('thisSellResponse', thisSellResponse, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
# print('success!, ctrl-click: ', written)


print("time__End", datetime.datetime.utcnow())
