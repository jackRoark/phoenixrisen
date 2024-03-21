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
coin_min    = 0.001


symbol_phemex       = fn_phemexSymbolFromTVsymbol(coin)
int_amountContracts = coin_min

priceBuy_tp       = 66508.4
priceBuy_limTrig  = 66383.3 # priceRp
priceBuy_sl       = 66222.8

priceSell_sl      = 66217.6
priceSell_limTrig = 66103.3
priceSell_tp      = 65993.9

if not (priceBuy_tp       >       
        priceBuy_limTrig  >             
        priceBuy_sl) and (            
        priceSell_sl      >              
        priceSell_limTrig >              
        priceSell_tp                     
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
# params = {'leverageRr': 0} #, 'longLeverageRr'=4, 'shortLeverageRr'=2 # for oneway
params = {'hedged': True}
setThisLev = fn_maxLeverage(symbol_phemex) * -1 #negative makes it cross
this_setLeverageResponse = exchange.set_leverage(leverage=setThisLev, symbol=symbol_phemex, params=params)
messages = messages + f'this_setLeverageResponse::{this_setLeverageResponse}<BR>\n'
# print(messages)
#endregion

# 3.) the long------------------------------------------------------------------
type   = "StopLimit"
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
type   = "StopLimit"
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

# def fn_jsonResultsToFile(nameForFile, theData, inboundIsJSON=True, appendDateSuffix=True, sort_keys=True):
written = fn_jsonResultsToFile('thisBuyResponse', thisBuyResponse, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
print('success!, ctrl-click: ', written)
written = fn_jsonResultsToFile('thisSellResponse', thisSellResponse, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
print('success!, ctrl-click: ', written)