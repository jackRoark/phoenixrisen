# works on venv_closedPNL or C:/Users/newye/AppData/Local/Programs/Python/Python39/python.exe

# was going to call this orderCreate_manual_LOCAL.py but am going to have several
# so I shortened it
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
# from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroonHTFs_v2'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc


# ********************************************************
thisSubAcct = 'sieben'
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
# ******************************************************** 
messages = 'prefix'   

symbol        = 'BTCUSDT'
price_tp      = 66563.9
price_tp_trig = 66563.8
price_limit   = 66463.8
price_trigger = 66463.7
price_sl      = 66363.7

int_amountContracts = 0.001

# oneway/hedged-----------------------------------------------------------------
this_setPositionModeResponse = exchange.set_position_mode(hedged=True, symbol=symbol)
messages = messages + f'this_setPositionModeResponse::{this_setPositionModeResponse}<BR>\n'
print(messages)

# leverage (cross and max leverage)---------------------------------------------
# "The result of setting leverageEr to 0 is leverage to maximum leverage 
# supported by user selected risklimit, and margin-mode is cross-margin-mode."
params = {'leverageRr': 0} #, 'longLeverageRr'=4, 'shortLeverageRr'=2
# params = {'hedged': 'true'} #, 'longLeverageRr'=4, 'shortLeverageRr'=2
params = {'leverageRr': 0, 'hedged': 'true'} #, 'longLeverageRr'=4, 'shortLeverageRr'=2

setThisLev = 74 # whatever--it isn't needed but required in set_leverage()--see 'set_leverage(...)' in:
this_setLeverageResponse = exchange.set_leverage(leverage=setThisLev, symbol=symbol, params=params)
# this_setLeverageResponse = exchange.set_leverage(leverage=100, symbol=symbol, params=params)
# this_setLeverageResponse = exchange.set_leverage(6, symbol, {"hedged":False}) 
messages = messages + f'this_setLeverageResponse::{this_setLeverageResponse}<BR>\n'
print(messages)

quit()
type   = "StopLimit" # "Stop"
side   =  "Buy"
amount = int_amountContracts
price  = price_limit
params = {
    'takeProfit': {
        'type': 'limit',  # or 'market', this field is not necessary if limit price is specified
        'price': price_tp,  # limit price for a limit stop loss order
        'triggerPrice': price_tp_trig,
    },

    'stopPrice': price_trigger,
    # 'clOrdID': "long_ENTRY_breakout" + "__" + spacetime,
    # "triggerType": lastOrMark
    
    'stopLoss': {
        'type': 'market',  # or 'limit', this field is not necessary if limit price is specified
        # no limit price for a market take profit order
        # 'price': 160.33,  # this field is not necessary for a market take profit order
        'triggerPrice': price_sl,
    }
}
thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
print(thisOrderResponse)