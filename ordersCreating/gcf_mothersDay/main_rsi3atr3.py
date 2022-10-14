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

    # tradingview vars 1/2``````````````````````````````````````````````````````````````````````````````````````````````
    jsonFromTV = request.get_json()
    thisMarketID_for_scnd_orderDetails_e = "7432"
    
    tv_timeBarCloseUnix = int(jsonFromTV.get("thisTimeBarCloseUnix"))
    tv_ticker           = jsonFromTV.get("ticker")  
    coin                = tv_ticker.replace("USDPERP", "")


    # orderCreate *condition*``````````````````````````````````````````````````````````````````````````````````````````
    symbol   = fn_phemexSymbolFromTVsymbol(tv_ticker)
    market = exchange.market(symbol)
    tv__m_sr = jsonFromTV.get("m_sr") 

    long_EntrySLm_TPl  = (True if "passedLong" in  tv__m_sr 
                                and not fn_positionAlreadyOpen(symbol) 
                                and fn_thisSideOpen('''longIsOpen''', coin)
                                else False)
    short_EntrySLm_TPl = (True if "passedShort" in tv__m_sr 
                                and not fn_positionAlreadyOpen(symbol)
                                and fn_thisSideOpen('''shortIsOpen''', coin)
                                else False)

    # tradingview vars 2/2`````````````````````````````````````````````````````````````````````````````````````````````
    tv_bandUpper  = jsonFromTV.get("bandUpper")
    tv_bandLower  = jsonFromTV.get("bandLower") 
    tv_close         = jsonFromTV.get("close")      

    signalID = coin + "_" + jsonFromTV.get("thisTimeBarClose").replace(".", "").replace(" ", "-").replace(":", "")[2:-2]

    amountContracts = fn_contractQty(symbol, tv_close)        
    lastOrMark = "ByLastPrice"

    price_tp_L = tv_bandUpper
    price_sl_L = tv_bandLower
    lig_L      = 0.7967 #just for reference

    lig_S      = 1.5912 #just for reference
    price_sl_S = tv_bandUpper
    price_tp_S = tv_bandLower

    # vvvvvvvvvvvvvvvvvvvvvvvvvvvvv LEVERAGE vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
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
            # DEP comingFrom + signalID
            'clOrdID': "an entry and an sl - long", 
            "triggerType": lastOrMark
        }
        try:
            thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
            thisMarketID_for_scnd_orderDetails_e = thisOrderResponse.get("id")
            print("thisMarketID_for_scnd_orderDetails_e: ", thisMarketID_for_scnd_orderDetails_e)
            fn_fi_responsePlusMerge3fields(thisOrderResponse, signalID, "first_oc_EntrySLm_long")
            fn_updateCoinStatus(False, True, tv_timeBarCloseUnix, coin, tv_cross21200, tv_jsonOrigin)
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
            thisMarketID_for_scnd_orderDetails_e = thisOrderResponse.get("id")
            fn_fi_responsePlusMerge3fields(thisOrderResponse, signalID, "first_oc_EntrySLm_short")
            fn_updateCoinStatus(True, False, tv_timeBarCloseUnix, coin, tv_cross21200, tv_jsonOrigin)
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
        thisMarketID_for_scnd_orderDetails_e = f'this one was a failed or rather not a passed. check the following:\n' \
                                                f'tv__side::{tv__side}\n' \
                                                f'long_EntrySLm_TPl::{long_EntrySLm_TPl}\n' \
                                                f'short_EntrySLm_TPl::{short_EntrySLm_TPl}\n' \
                                                f'fn_positionAlreadyOpen: {str(fn_positionAlreadyOpen(symbol))}\n' \
                                                f"status: shortIsOpen::{fn_thisSideOpen('''shortIsOpen''', coin)}/longIsOpen::{fn_thisSideOpen('''longIsOpen''', coin)}\n"\
   
    # orderCreate end ``````````````````````````````````````````````````````````````````````
    return thisMarketID_for_scnd_orderDetails_e
 