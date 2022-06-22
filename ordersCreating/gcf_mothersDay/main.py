#region
#  this is it. this the one that's a google cloud funtion that
#  1-receives tv signal json 
#  2-extracts: coin, side, bandUpper, bandLower
#  3-inserts signal json in firestore (from firestoreStart.py)
#  4-creates order (from ordersTest_trimmed.py)
#  5-inserts order response, orderID, side, trend direction in firestore
# see onenote:still to do 
#endregion
#region imports, Initialize
from fn_firestoreInsert import *
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# # firebase credentials when on local vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
# # Initialize on your own server
# import firebase_admin
# from firebase_admin import credentials
# from firebase_admin import firestore
# # Use a service account (either via key or environmetals)
# cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/pn--log-tv-alerts-firebase-adminsdk-snapm-152f6b0c3b.json')
# firebase_admin.initialize_app(cred)
# db = firestore.client()
# # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# ~~~~ccxt~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
import ccxt
import config
import datetime
from time import sleep
from fns_ccxt import *
from fns_tradingview import *
from fns_misc import *
exchange = ccxt.phemex({
    'apiKey': config.API_KEY__PHEMEX,
    'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap'
    }
})
#endregion

def fn_orderCreate_response(request):
    jsonFromTV = request.get_json()

    tv_ticker    = jsonFromTV.get("ticker")  
    coin         = tv_ticker.replace("USDPERP", "")
    tv_bandUpper = jsonFromTV.get("bandUpper")
    tv_bandLower = jsonFromTV.get("bandLower") 
    close        = jsonFromTV.get("close")

    coin     = jsonFromTV.get("ticker").replace("USDPERP", "")
    signalID = coin + "_" + jsonFromTV.get("thisTimeBarClose").replace(".", "").replace(" ", "-").replace(":", "")[2:-2]

    # get tradingview-recomm and insert as nested into jsonFromTV
    # (insert into firestore later after leverage is calculated, so that leverage 
    # can be included)
    combinedJson = fn_insert_tvRecomm_into_jsonFromTV(jsonFromTV)

    symbol = fn_phemexSymbolFromTVsymbol(tv_ticker)
    amountContracts = fn_contractQty()        
    lastOrMark = "ByLastPrice" # ByLastPrice/ByMarkPrice

    price_tp_L = tv_bandUpper
    price_sl_L = tv_bandLower
    lig_L      = 0.7967 #just for reference

    lig_S      = 1.5912 #just for reference
    price_sl_S = tv_bandUpper
    price_tp_S = tv_bandLower
        
    thisMarketID_for_scnd_orderDetails_e = "7432"

    long_EntrySLm_TPl  = True if "passedLong"  in jsonFromTV.get("m_sr") and not fn_positionAlreadyOpen(symbol) else False
    short_EntrySLm_TPl = True if "passedShort" in jsonFromTV.get("m_sr") and not fn_positionAlreadyOpen(symbol) else False

    # vvvvvvvvvvvvvvvvvvvvvvvvvvvvv LEVERAGE vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
    # ~~~~set risk
    # ---------can't with ccxt? no need?
    # ~~~~set leverage
    # ---------get lev --------------------------
    if long_EntrySLm_TPl:
        # def fn_optimalLeverage(symbolPhemex, entry, sl):    
        dict_optimalLev = fn_optimalLeverage(symbol, close, price_sl_L)
    elif short_EntrySLm_TPl:
        dict_optimalLev = fn_optimalLeverage(symbol, close, price_sl_S)
    else:
        dict_optimalLev = "not a passed--don't need leverage"
        
    # set and add lev to jsonFromTV and tradingview-recomm if not a failed
    if long_EntrySLm_TPl or short_EntrySLm_TPl:
    # ---------set lev --------------------------
        setThisLev = dict_optimalLev.get("newLev")
        thisLeverageResponse = exchange.setLeverage(setThisLev, symbol)
        print("thisLeverageResponse: ", thisLeverageResponse)
    # ---------record lev -----------------------
        combinedJson['leverage'] = dict_optimalLev
    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ LEVERAGE end^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

    # now insert signal in firestore whether passed/failed; mit/ohne ta-recomm 
    # and leverage included
    fn_firestoreInsert_tv(signalID, combinedJson) 
    
    if not long_EntrySLm_TPl and not short_EntrySLm_TPl:
        thisMarketID_for_scnd_orderDetails_e = "this one was a failed or at least not a passed AND/OR fn_positionAlreadyOpen: " + str(fn_positionAlreadyOpen(symbol))

    # 1st insert (from order response)==========================================
    if long_EntrySLm_TPl:
        type   = "Market"
        side   =  "Buy"
        amount = amountContracts
        price  = None # None if market, else price_entry
        params = {
            'stopLossPrice': price_sl_L,
            # DEP comingFrom + signalID
            # 'clOrdID': "first_oc_EntrySLm" + "_" + signalID,
            "triggerType": lastOrMark
        }
        try:
            thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
            thisMarketID_for_scnd_orderDetails_e = thisOrderResponse.get("id")
            print("thisMarketID_for_scnd_orderDetails_e: ", thisMarketID_for_scnd_orderDetails_e)
            fn_fi_responsePlusMerge3fields(thisOrderResponse, signalID, "first_oc_EntrySLm_long")
        except Exception as e:
            thisErrorMessage = str(e)
            fn_firestoreInsert_error("first_oc_EntrySLm_long_ERROR", signalID, thisErrorMessage)
 
        type   = "Limit"
        side   =  "Sell"
        amount = amountContracts
        price  = price_tp_L
        params = {
            # 'clOrdID': "first_oc_TPl" + "_" + signalID,
            "triggerType": lastOrMark, 
            'closeOnTrigger': True
        }
        try:
            thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
            fn_fi_responsePlusMerge3fields(thisOrderResponse, signalID, "first_oc_TPl_long")
        except Exception as e:
            thisErrorMessage = str(e)
            fn_firestoreInsert_error("first_oc_TPl_long_ERROR", signalID, thisErrorMessage)
    elif short_EntrySLm_TPl:#||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||
        type   = "Market"
        side   =  "Sell"
        amount = amountContracts
        price  = None # None if market, else price_entry
        params = {
            'stopLossPrice': price_sl_S,
            # 'clOrdID': "first_oc_EntrySLm" + "_" + signalID,
            "triggerType": lastOrMark
        }
        try:
            thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
            thisMarketID_for_scnd_orderDetails_e = thisOrderResponse.get("id")
            fn_fi_responsePlusMerge3fields(thisOrderResponse, signalID, "first_oc_EntrySLm_short")
        except Exception as e:
            thisErrorMessage = str(e)
            fn_firestoreInsert_error("first_oc_EntrySLm_short_ERROR", signalID, thisErrorMessage)
 
        type   = "Limit"
        side   =  "Buy"
        amount = amountContracts
        price  = price_tp_S
        params = {
            # 'clOrdID': "first_oc_TPl" + "_" + signalID,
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
        thisOrderResponse = "no long nor short signal from tv"

    # 2nd insert (from fetch)===================================================
    # scnd_actveCond_sl & scnd_actveCond_tp~~~~~~~~~~~~~~
    # returns BOTH the stop and the limit
    if long_EntrySLm_TPl or short_EntrySLm_TPl:
        openOrders_list = exchange.fetchOpenOrders(symbol)
        for openOrder in openOrders_list:
            if "stop" in openOrder.get("type").casefold():
                fn_fi_responsePlusMerge3fields(openOrder, signalID, "scnd_actveCond_sl")
                doneMessage = "stop set"
                print(doneMessage)
            elif "limit" in openOrder.get("type").casefold():
                fn_fi_responsePlusMerge3fields(openOrder, signalID, "scnd_actveCond_tp")
                doneMessage = "2nd limit set"
                print(doneMessage) 
            else:
                print("neither stop nor limit\n")
        
        # scnd_orderDetails_e~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
        # let's wait and see
        spacetime = datetime.datetime.utcnow().strftime('%y%m%d_%H%M_%S_%f_utc')
        print("waiting 5 sec......it's now: ", spacetime)
        sleep(5)
        spacetime = datetime.datetime.utcnow().strftime('%y%m%d_%H%M_%S_%f_utc')
        print("finished sleeping. it's now: ", spacetime)

        market_dict = "dunnoYet"
        try:
            market_dict = exchange.fetchOrder(thisMarketID_for_scnd_orderDetails_e, symbol)
            fn_fi_responsePlusMerge3fields(market_dict, signalID, "scnd_orderDetails_e")
            market_dict = "markDic_passed"
        except Exception as e:
            thisErrorMessage = str(e)
            fn_firestoreInsert_error("scnd_orderDetails_e_ERROR", signalID, thisErrorMessage) 
            market_dict = "markDic_failed"
        print("market_dict:", market_dict)

        # 3rd insert (from fetch)===================================================
        # antoher template, 5 min later

        # if everythingCool:
        #     doneMessage = "all set, mekrID:" + thisMarketID_for_scnd_orderDetails_e
        # else:
        #     doneMessage = "you fucked up: " + thisErrorMessage + ", mekrID:" + thisMarketID_for_scnd_orderDetails_e
        
    return  thisMarketID_for_scnd_orderDetails_e
 

# see onenote:cloud function let's go--gcloud
# see onenote:still to do 
 