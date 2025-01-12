# works on C:/Users/newye/AppData/Local/Programs/Python/Python39/python.exe
################################################  
############  market buy with TS
################################################  
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
import datetime
timeStart = datetime.datetime.utcnow()
print("time_______Start", timeStart)

thisSubAcct = 'sechs' #||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
messages = 'prefix'   

# quick entry-------------------------------------------------------------------
coin = 'ada' # |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||


this is opening the position but trailing stop is rejected
ccxt.base.errors.InvalidOrder: phemex {"code":11046,"msg":"TE_TRIGGER_PRICE_TOO_SMALL","data":null}


symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)

# atr for TS--------------------------------------------------------------------
json_atrClose = fn_atrClose(symbol_phemex, timeperiod=3)
float_atr     = round(json_atrClose['atr'], 6)
print("time____afterAtr", datetime.datetime.utcnow(), "atr waa:", float_atr)

# mark for contractQty and price entry validation-------------------------------
mark_spacetime      = fn_markPrice(symbol_phemex)
mark                = mark_spacetime['markPrice']
print("time___afterMark", datetime.datetime.utcnow(), "mark waa:", mark)
int_amountContracts = fn_contractQty(symbol_phemex, mark, 0.03, thisSubAcct) # put this back !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
print("time_afterCntrct", datetime.datetime.utcnow())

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
amount = int_amountContracts
price  = None
params = {
    'posSide': 'Long',    
    # 'stopLoss': {'triggerPrice': mark - float_atr}
    "clOrdID": "a market buy",
}
thisBuyResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
print("time_afterCreOrd", datetime.datetime.utcnow())

# 3.5) the trailing stop --------------------------------------------------------
type            = "Stop" 
side            = "Sell"
amount          = 0 # had as amountContracts which didn't anchor the ts to the open position 
price           = None # None if market, see stopPxEp below

# params (*Rp for hedge)
# activationPrice = mark - float_atr # base when no trigger, otherwise: the trigger-->'base'?, wtf is 'base'?
# activationPrice = mark + 50        # base when no trigger, otherwise: the trigger-->'base'?, wtf is 'base'?
trailValue      = -float_atr * 2 # 0.5 # offset (if position long: negative)
# trailValue      = -108      # offset (if position long: negative)
noItsTheSl = 0.011800

params = {
    'posSide': 'Long',    
    "triggerType": 'ByMarkPrice', 
    "stopPxRp": noItsTheSl,  #required even for peg only, but it was ignored and the existing sl was there
    'closeOnTrigger': True,  
    "pegPriceType": "TrailingStopPeg", #TrailingStopPeg=just a trail, or TrailingTakeProfitPeg=has activation
    "pegOffsetValueRp": trailValue,
    "clOrdID": "a trailing stop (TrailingStopPeg)",
}
thisTrailResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
print("time_____afterTS", datetime.datetime.utcnow(), 'stopPxRp was:', )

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

# print(f'activationPrice::{activationPrice} trailValue::{trailValue} int_amountContracts::{int_amountContracts}')

# written = fn_jsonResultsToFile('thisBuyResponse', thisBuyResponse, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
# print('success!, ctrl-click: ', written)
# written = fn_jsonResultsToFile('thisTrailResponse', thisTrailResponse, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
# print('success!, ctrl-click: ', written)
# written = fn_jsonResultsToFile('thisSellResponse', thisSellResponse, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
# print('success!, ctrl-click: ', written)


# print("time__End", datetime.datetime.utcnow())
