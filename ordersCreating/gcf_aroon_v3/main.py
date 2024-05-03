# now this is main.py from ordersCreating\manual\buyStop_6vars.py
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc

thisSubAcct = 'zwei'
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
messages = 'prefix'   

def fn_orderCreate_response(request):
    # tradingview vars `````````````````````````````````````````````````````````````````````````````````````````````````
    jsonFromTV = request.get_json()   
    tv_ticker        =       jsonFromTV.get("ticker")  
    tv_side          =       jsonFromTV.get("side")  
    tv_timeBarClose  =       jsonFromTV.get("thisTimeBarClose")
    tv_close         = float(jsonFromTV.get("close"))      
    tv_atr14         = float(jsonFromTV.get("atr")) 
     
    coin = tv_ticker.replace("USDT.P", "")
    symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)

    thisTP = 3 if tv_side == 'long' else 2
    thisSL = 2 if tv_side == 'long' else 3
    bandUpper = fn_bandUpperLower('upper', tv_side, tv_close, tv_atr14, thisTP, thisSL)
    bandLower = fn_bandUpperLower('lower', tv_side, tv_close, tv_atr14, thisTP, thisSL)

    int_amountContracts = fn_contractQty(symbol_phemex, tv_close, 0.03, thisSubAcct)
    if int_amountContracts <= 0:
        messages = messages + f'int_amountContracts::{int_amountContracts}<BR>\n'
        return messages

    priceBuy_limTrig  = tv_close * 1.0026 # add 0.26%
    priceBuy_tp       = bandUpper 
    priceBuy_sl       = bandLower 
    
    priceSell_limTrig = tv_close * 0.9974 # add 0.26%
    priceSell_tp      = bandLower 
    priceSell_sl      = bandUpper 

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
    try:
        thisBuyResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
        messages = messages + f'long_response::{thisBuyResponse}<BR><BR>\n'
    except Exception as e:
        thisErrorMessage = str(e)
        messages = messages + f'long_ERROR::{thisErrorMessage}<BR><BR>\n'
        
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
    try:
        thisSellResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
        messages = messages + f'short_response::{thisSellResponse}<BR><BR>\n'
    except Exception as e:
        thisErrorMessage = str(e)
        messages = messages + f'short_ERROR::{thisErrorMessage}<BR><BR>\n'
    return messages