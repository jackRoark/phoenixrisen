# from main_original.py formerly main.py
from fn_firestoreInsert import *
    # firebase_admin
    # fns_misc
import config
import datetime
from fns_ccxt import *
    # ccxt_kit
        # sys 
        # ccxt
    # fns_misc
from fns_tradingview import *
    # sys
    # tradingview_ta
from time import sleep

def fn_orderCreate_response(request):
    debug_thisMarketID_for_scnd_orderDetails_e = "7432"

    # tradingview vars 1/2``````````````````````````````````````````````````````````````````````````````````````````````
    # jsonFromTV = request.get_json()
    # debug:
    jsonFromTV = {
    "ticker": "DOTUSDPERP",
    "side": "short",
    "thisTimeBarClose": "2022.10.15 18:25:00",
    "thisTimeBarCloseUnix": "1665858300000",
    "bandUpper": "6.0776126284",
    "close": "6.044",
    "bandLower": "6.0103873716"
}
    
    tv_ticker           =       jsonFromTV.get("ticker")  
    tv_side             =       jsonFromTV.get("side")  
    tv_timeBarClose     =       jsonFromTV.get("thisTimeBarClose")
    tv_timeBarCloseUnix =   int(jsonFromTV.get("thisTimeBarCloseUnix"))
    tv_bandUpper        =       jsonFromTV.get("bandUpper")
    tv_bandLower        =       jsonFromTV.get("bandLower") 
    tv_close            = float(jsonFromTV.get("close"))      

    coin = tv_ticker.replace("USDPERP", "")
    symbol = fn_phemexSymbolFromTVsymbol(tv_ticker)
    amountContracts = fn_contractQty(symbol, tv_close)

    # orderCreate *condition*``````````````````````````````````````````````````````````````````````````````````````````
    long_EntrySLm_TPl  = (True if tv_side == 'long'
                                and not fn_positionAlreadyOpen(symbol) 
                                and amountContracts > 0
                                else False)
    short_EntrySLm_TPl = (True if tv_side == 'short'
                                and not fn_positionAlreadyOpen(symbol)
                                and amountContracts > 0
                                else False)

    # tradingview vars 2/2`````````````````````````````````````````````````````````````````````````````````````````````

    signalID   = coin + "_" + tv_timeBarClose.replace(".", "").replace(" ", "-").replace(":", "")[2:-2]

    lastOrMark = "ByLastPrice"

    price_tp_L = tv_bandUpper
    price_sl_L = tv_bandLower
    
    price_sl_S = tv_bandUpper
    price_tp_S = tv_bandLower
        
    # vvvvvvvvvvvvvvvvvvvvvvvvvvvvv LEVERAGE vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
    setThisLev = 100 # whatever. it will be overwritten with the next line
    params = {"leverage": 0} # 0 = cross @ max\=
    thisLeverageResponse = exchange.setLeverage(setThisLev, symbol, params)
    print("thisLeverageResponse: ", thisLeverageResponse)
    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ LEVERAGE end^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

    # 1st insert (from order response)==============================================================================
    if long_EntrySLm_TPl:#||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG|||
        
        # ``````````````````````````````````````````````sl``````````````long
        type   = "Market"
        side   =  "Buy"
        amount = amountContracts
        price  = None # None if market, else price_entry
        params = {
            'stopLossPrice': price_sl_L,
            'clOrdID': "an entry and an sl - long", 
            "triggerType": lastOrMark
        }
        try:
            thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
            debug_thisMarketID_for_scnd_orderDetails_e = thisOrderResponse.get("id")
            print("debug_thisMarketID_for_scnd_orderDetails_e: ", debug_thisMarketID_for_scnd_orderDetails_e)
            fn_fi_responsePlusMerge3fields(thisOrderResponse, signalID, "first_oc_EntrySLm_long")
        except Exception as e:
            thisErrorMessage = str(e)
            fn_firestoreInsert_error("first_oc_EntrySLm_long_ERROR", signalID, thisErrorMessage)
    
        # ``````````````````````````````````````````````tp``````````````long
        type   = "Limit"
        side   =  "Sell"
        amount = amountContracts
        price  = price_tp_L
        params = {
            'clOrdID': "a tp long",
            "triggerType": lastOrMark, 
            'closeOnTrigger': True
        }
        try:
            thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
            fn_fi_responsePlusMerge3fields(thisOrderResponse, signalID, "first_oc_TPl_long")
        except Exception as e:
            thisErrorMessage = str(e)
            fn_firestoreInsert_error("first_oc_TPl_long_ERROR", signalID, thisErrorMessage)

    elif short_EntrySLm_TPl:#||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||
        
        # ``````````````````````````````````````````````sl`````````````short
        type   = "Market"
        side   =  "Sell"
        amount = amountContracts
        price  = None # None if market, else price_entry
        params = {
            'stopLossPrice': price_sl_S,
            'clOrdID': "an entry and a sl - short",
            "triggerType": lastOrMark
        }
        try:
            thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
            debug_thisMarketID_for_scnd_orderDetails_e = thisOrderResponse.get("id")
            fn_fi_responsePlusMerge3fields(thisOrderResponse, signalID, "first_oc_EntrySLm_short")
        except Exception as e:
            thisErrorMessage = str(e)
            fn_firestoreInsert_error("first_oc_EntrySLm_short_ERROR", signalID, thisErrorMessage)
    
        # ``````````````````````````````````````````````tp`````````````short
        type   = "Limit"
        side   =  "Buy"
        amount = amountContracts
        price  = price_tp_S
        params = {
            'clOrdID': "a tp short",
            "triggerType": lastOrMark, 
            'closeOnTrigger': True
        }
        try:
            thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
            fn_fi_responsePlusMerge3fields(thisOrderResponse, signalID, "first_oc_TPl_short")
        except Exception as e:
            thisErrorMessage = str(e)
            fn_firestoreInsert_error("first_oc_TPl_short_ERROR", signalID, thisErrorMessage) 

    else:
        # failed, fn_positionAlreadyOpen and fn_thisSideOpen=False are what 
        # end up here
        debug_thisMarketID_for_scnd_orderDetails_e = f'this one was a failed or rather not a passed. check the following:\n' \
                                                f'tv__side::{tv_side}\n' \
                                                f'long_EntrySLm_TPl::{long_EntrySLm_TPl}\n' \
                                                f'short_EntrySLm_TPl::{short_EntrySLm_TPl}\n' \
                                                f'fn_positionAlreadyOpen: {str(fn_positionAlreadyOpen(symbol))}\n' \
                                                f'amountContracts: {amountContracts}\n' \
                                                f'"tv_side" == "long: {tv_side}\n' \
   
    # orderCreate end ``````````````````````````````````````````````````````````````````````
    return debug_thisMarketID_for_scnd_orderDetails_e
 