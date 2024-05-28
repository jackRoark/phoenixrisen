from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
import datetime
timeStart = datetime.datetime.utcnow()
print("time_______Start", timeStart)

thisSubAcct = 'sieben' #||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
messages = 'prefix'   

# quick SHORT-------------------------------------------------------------------
coin = 'perp' # |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||

symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)

# atr for TS--------------------------------------------------------------------
json_atrClose = fn_atrClose(symbol_phemex, timeperiod=3)
float_atr     = round(json_atrClose['atr'], 6)
print("time____afterAtr", datetime.datetime.utcnow(), "atr waa:", float_atr)
# high/low for tp/sl------abort-------------------------------------------------
# high = float(json_atrClose['high'])
# low  = float(json_atrClose['low'])
# priceSell_sl = high + float_atr * 1
# priceSell_tp = low - float_atr * 3

# mark for contractQty and price entry validation-------------------------------
mark_spacetime      = fn_markPrice(symbol_phemex)
mark                = mark_spacetime['markPrice']
print("time___afterMark", datetime.datetime.utcnow(), "mark waa:", mark)
int_amountContracts = fn_contractQty(symbol_phemex, mark, 0.03, thisSubAcct) # put this back !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
print("time_afterCntrct", datetime.datetime.utcnow())

priceSell_sl   = mark + float_atr * 1
priceSell_trig = 'market' #not used
priceSell_tp   = mark - float_atr * 3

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

# 3.) the short-----------------------------------------------------------------
type   = "Market"
side   =  "Sell"
amount = int_amountContracts
price  = None
params = {
    'posSide': 'Short',    
    'takeProfit': {'triggerPrice': priceSell_tp},
    'stopLoss': {'triggerPrice': priceSell_sl},
    "clOrdID": "a market sell mit 3:1, TS",
}
thisBuyResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
print("time_afterCreOrd", datetime.datetime.utcnow())

# 3.5) the trailing stop -------------------------------------------------------
type            = "Stop" 
side            = "Buy"
amount          = 0 # had as amountContracts which didn't anchor the ts to the open position 
price           = None # None if market, see stopPxEp below

trailValue = float_atr * 2 # 0.5 # offset (if position short: positive)
noItsTheSl = priceSell_sl # mark + float_atr * 2 # sell should be greater than base (mark)

params = {
    'posSide': 'Short',    
    "triggerType": 'ByMarkPrice', 
    "stopPxRp": noItsTheSl,  #required even for peg only, but it was ignored and the existing sl was there
                             #does it need to be higher or lower exsiting sl? or just lower than mark?--the latter
    'closeOnTrigger': True,  
    "pegPriceType": "TrailingStopPeg", #TrailingStopPeg=just a trail, or TrailingTakeProfitPeg=has activation
    "pegOffsetValueRp": trailValue, # offset (if position short: positive)
    "clOrdID": "a trailing stop (TrailingStopPeg) on a SHORT",
}
thisTrailResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
print("time_____afterTS", datetime.datetime.utcnow(), 'stopPxRp was:', noItsTheSl)
