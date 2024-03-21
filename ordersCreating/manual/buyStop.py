# works on venv_closedPNL or C:/Users/newye/AppData/Local/Programs/Python/Python39/python.exe

# was going to call this orderCreate_manual_LOCAL.py but am going to have several
# so I shortened it
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroonHTFs_v2'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc


# ********************************************************
thisSubAcct = 'sieben'
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
# ******************************************************** 
messages = 'prefix'   

# quick entry-------------------------------------------------------------------
coin        = 'btc'
price_start = 66961.3
coin_min    = 0.001

symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
price_tp      = price_start + 500        # NOW LIMIT SHOULD WORK SINCE THE TRIGGER IS LESS ####################################
price_tp_trig = price_start + 500 + 0.1
price_limit   = price_start       # priceRp
price_trigger = price_start - 0.1 # stopPxRp
price_sl      = price_start - 500 # stopLossRp
int_amountContracts = 0.001

print("price_tp     :::", price_tp     )
print("price_tp_trig:::", price_tp_trig)
print("price_limit  :::", price_limit  )
print("price_trigger:::", price_trigger)
print("price_sl     :::", price_sl     )
# quit()

# oneway/hedged-----------------------------------------------------------------
this_setPositionModeResponse = exchange.set_position_mode(hedged=True, symbol=symbol_phemex)
messages = messages + f'this_setPositionModeResponse::{this_setPositionModeResponse}<BR>\n'
# print(messages)

# leverage (cross and max leverage)---------------------------------------------
# params = {'leverageRr': 0} #, 'longLeverageRr'=4, 'shortLeverageRr'=2 # for oneway
params = {'hedged': True}
setThisLev = fn_maxLeverage(symbol_phemex) * -1 #negative makes it cross
this_setLeverageResponse = exchange.set_leverage(leverage=setThisLev, symbol=symbol_phemex, params=params)
messages = messages + f'this_setLeverageResponse::{this_setLeverageResponse}<BR>\n'
# print(messages)

type   = "StopLimit" # "Stop"
side   =  "Buy"
amount = int_amountContracts
price  = price_limit
params = {
    'posSide': 'Long',

    'takeProfit': {
        'type': 'limit',  # or 'market', this field is not necessary if limit price is specified
        'price': price_tp,  # limit price for a limit stop loss order
        'triggerPrice': price_tp_trig,
    },

    'stopPrice': price_trigger,
    # 'clOrdID': "long_ENTRY_breakout" + "__" + spacetime,
    # "triggerType": lastOrMark
    
    'stopLoss': {
        # 'type': 'market',  # or 'limit', this field is not necessary if limit price is specified
        # no limit price for a market take profit order
        # 'price': 160.33,  # this field is not necessary for a market take profit order
        'triggerPrice': price_sl,
    }
}
thisOrderResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
# print(thisOrderResponse)

# def fn_jsonResultsToFile(nameForFile, theData, inboundIsJSON=True, appendDateSuffix=True, sort_keys=True):
written = fn_jsonResultsToFile('buStopOrderResponse', thisOrderResponse, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
print('success!, ctrl-click: ', written)