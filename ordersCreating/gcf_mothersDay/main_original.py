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
exchange.load_markets()
#endregion

def fn_orderCreate_response(request):
    jsonFromTV = request.get_json()
    thisMarketID_for_scnd_orderDetails_e = "7432"
    
    # first see where it's coming from 
    tv_jsonOrigin       = jsonFromTV.get("jsonOrigin")
    tv_timeBarCloseUnix = int(jsonFromTV.get("thisTimeBarCloseUnix"))
    tv_ticker           = jsonFromTV.get("ticker")  
    coin                = tv_ticker.replace("USDPERP", "")
    tv_cross21200       = True if jsonFromTV.get("thisCross21200") == 'true' else False

    if tv_jsonOrigin == 'crossOnly':
        # there was a 21-200 cross, update status on this coin to allow both up/down
        fn_updateCoinStatus(True, True, tv_timeBarCloseUnix, coin, tv_cross21200, tv_jsonOrigin)
        thisMarketID_for_scnd_orderDetails_e = "crossOnly"


    elif tv_jsonOrigin == "all4":
        # return "just doing cross21200 at the moment, while I do tb_txsClosedPNL ta"
        # quit()#just doing cross21200 at the moment, while I do tb_txsClosedPNL ta
        # NEXT quit *after* fn_firestoreInsert_tv(signalID, combinedJson) 
        if tv_cross21200:
            # there was a 21-200 cross at the same time as the signal-->NEVER GONNA
            fn_updateCoinStatus(True, True, tv_timeBarCloseUnix, coin, tv_cross21200, tv_jsonOrigin)

        # get tradingview-recomm and insert as nested into jsonFromTV
        # (insert into firestore later after leverage is calculated, so that leverage 
        # can be included)
        combinedJson = fn_insert_tvRecomm_into_jsonFromTV(jsonFromTV)
        

        # orderCreate condition``````````````````````````````````````````````````````````````````````````````````````````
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

        # orderCreate start ````````````````````````````````````````````````````````````````````````````````````````````
        # the rest of the vars
        tv_bandUpper  = jsonFromTV.get("bandUpper")
        tv_bandLower  = jsonFromTV.get("bandLower") 
        close         = jsonFromTV.get("close")      

        signalID = coin + "_" + jsonFromTV.get("thisTimeBarClose").replace(".", "").replace(" ", "-").replace(":", "")[2:-2]

        amountContracts = fn_contractQty()        
        lastOrMark = "ByLastPrice" # ByLastPrice/ByMarkPrice

        price_tp_L = tv_bandUpper
        price_sl_L = tv_bandLower
        lig_L      = 0.7967 #just for reference

        lig_S      = 1.5912 #just for reference
        price_sl_S = tv_bandUpper
        price_tp_S = tv_bandLower

        # for trailing stops:```````````````````````````````````````````````````````````````````````````````````````````
        atr_reverseEngineered = (float(price_tp_L) - float(close))/4
        atr_factorForTS       = 2 
        pegOffset_abs         = atr_reverseEngineered * atr_factorForTS

        if long_EntrySLm_TPl:
            activation            = (float(price_tp_L) - atr_reverseEngineered) # upperband-(atr*2) (push down the trigger)					
            this_stopPxEp         = exchange.to_ep(activation, market)          # activation AND stop (until it goes above the pegOffsetValueEp)
            this_pegOffsetValueEp = exchange.to_ep(-1 * pegOffset_abs, market)  # negative number 
        elif short_EntrySLm_TPl:
            activation            = (float(price_tp_S) + atr_reverseEngineered) # lowerband+(atr*2) (bring up the trigger)
            this_stopPxEp         = exchange.to_ep(activation, market)          # activation AND stop (until it goes below the pegOffsetValueEp)
            this_pegOffsetValueEp = exchange.to_ep( 1 * pegOffset_abs, market)  # positive number
        else:
            activation = 0

        # vvvvvvvvvvvvvvvvvvvvvvvvvvvvv LEVERAGE vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
#region: foo
        # this was a big deal when I was using isolated but now with margin, it's simply setting the leverage to 0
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
            dict_optimalLev = "not a 'passed'--don't need leverage"

        # set and add lev to jsonFromTV and tradingview-recomm if not a failed
        if long_EntrySLm_TPl or short_EntrySLm_TPl:
        # ---------set lev --------------------------
            # manually set if cross
            cross = True
            if cross:
                setThisLev = 100 # whatever. it will be overwritten with the next line
                params = {"leverage": 0} # 0 = cross @ max
                # for recording only I guess
                dict_optimalLev['marginUsedInstead'] = True
            else:
                setThisLev = dict_optimalLev.get("newLev")
                params = {"leverage": setThisLev}

            thisLeverageResponse = exchange.setLeverage(setThisLev, symbol, params)
            print("thisLeverageResponse: ", thisLeverageResponse)
        # ---------record lev -----------------------
            combinedJson['leverage'] = dict_optimalLev
#endregion
        # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ LEVERAGE end^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

        # now insert signal in firestore whether passed/failed; mit/ohne ta-recomm 
        # and leverage included
        fn_firestoreInsert_tv(signalID, combinedJson) 
        # stopping the madness
        # quit()

        # 1st insert (from order response)==============================================================================
        if long_EntrySLm_TPl:
            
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
#region: foo
            ###type   = "Limit"
            ###side   =  "Sell"
            ###amount = amountContracts
            ###price  = price_tp_L
            ###params = {
            ###    # 'clOrdID': "first_oc_TPl" + "_" + signalID,
            ###    "triggerType": lastOrMark, 
            ###    'closeOnTrigger': True
            ###}
            ###try:
            ###    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
            ###    fn_fi_responsePlusMerge3fields(thisOrderResponse, signalID, "first_oc_TPl_long")
            ###except Exception as e:
            ###    thisErrorMessage = str(e)
            ###    fn_firestoreInsert_error("first_oc_TPl_long_ERROR", signalID, thisErrorMessage)
#endregion
            # ``````````````````````````````````````trailing stop```````````long
            type   = "Stop" 
            side   =  "Sell"
            amount = 0 # had as amountContracts which didn't anchor the ts to 
            # the open position (see saved telegram)
            price  = None # None if market, see stopPxEp below
            params = {
                "triggerType": lastOrMark, 
                "stopPxEp": this_stopPxEp,
                'closeOnTrigger': True,  
                "pegPriceType": "TrailingTakeProfitPeg", 
                "pegOffsetValueEp": this_pegOffsetValueEp,
                "clOrdID": "a trailing stop - long",
            }
            try:
                thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
                fn_fi_responsePlusMerge3fields(thisOrderResponse, signalID, "first_oc_TSm_long")
            except Exception as e:
                thisErrorMessage = str(e)
                fn_firestoreInsert_error("first_oc_TSm_long_ERROR", signalID, thisErrorMessage)
        elif short_EntrySLm_TPl:#||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||SHORT||||
            
            # ``````````````````````````````````````````````sl`````````````short
            type   = "Market"
            side   =  "Sell"
            amount = amountContracts
            price  = None # None if market, else price_entry
            params = {
                'stopLossPrice': price_sl_S,
                'clOrdID': "an entry and an sl - short",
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
#region: foo
            ###type   = "Limit"
            ###side   =  "Buy"
            ###amount = amountContracts
            ###price  = price_tp_S
            ###params = {
            ###    # 'clOrdID': "first_oc_TPl" + "_" + signalID,
            ###    "triggerType": lastOrMark, 
            ###    'closeOnTrigger': True
            ###}
            ###try:
            ###    thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
            ###    fn_fi_responsePlusMerge3fields(thisOrderResponse, signalID, "first_oc_TPl_short")
            ###except Exception as e:
            ###    thisErrorMessage = str(e)
            ###    fn_firestoreInsert_error("first_oc_TPl_short_ERROR", signalID, thisErrorMessage) 
#endregion
            # ``````````````````````````````````````trailing stop``````````short
            type   = "Stop" 
            side   =  "Buy"
            amount = 0 # had as amountContracts which didn't anchor the ts to 
            # the open position (see saved telegram)
            price  = None # None if market, see stopPxEp below
            params = {
                "triggerType": lastOrMark, 
                "stopPxEp": this_stopPxEp,
                'closeOnTrigger': True,  
                "pegPriceType": "TrailingTakeProfitPeg", 
                "pegOffsetValueEp": this_pegOffsetValueEp,
                "clOrdID": "a trailing stop - short",
            }
            print(params)
            try:
                thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
                fn_fi_responsePlusMerge3fields(thisOrderResponse, signalID, "first_oc_TSm_short")
            except Exception as e:
                thisErrorMessage = str(e)
                fn_firestoreInsert_error("first_oc_TSm_short_ERROR", signalID, thisErrorMessage)
        else:
            # failed, fn_positionAlreadyOpen and fn_thisSideOpen=False are what 
            # end up here
            thisMarketID_for_scnd_orderDetails_e = f'this one was a failed or rather not a passed. check the following:\n' \
                                                   f'm_sr::{tv__m_sr}\n' \
                                                   f'long_EntrySLm_TPl::{long_EntrySLm_TPl}\n' \
                                                   f'short_EntrySLm_TPl::{short_EntrySLm_TPl}\n' \
                                                   f'fn_positionAlreadyOpen: {str(fn_positionAlreadyOpen(symbol))}\n' \
                                                   f"status: shortIsOpen::{fn_thisSideOpen('''shortIsOpen''', coin)}/longIsOpen::{fn_thisSideOpen('''longIsOpen''', coin)}\n"\
                                                   f"activation::{activation}\n"
        # 2nd insert (from fetch)=======================================================================================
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

        # 3rd insert (from fetch)=======================================================================================
        # antoher template, 5 min later

        # if everythingCool:
        #     doneMessage = "all set, mekrID:" + thisMarketID_for_scnd_orderDetails_e
        # else:
        #     doneMessage = "you fucked up: " + thisErrorMessage + ", mekrID:" + thisMarketID_for_scnd_orderDetails_e
            
        # orderCreate end ``````````````````````````````````````````````````````````````````````

    else:
        thisMarketID_for_scnd_orderDetails_e = "error with tv_jsonOrigin value"

    return thisMarketID_for_scnd_orderDetails_e
 

# see onenote:cloud function let's go--gcloud
# see onenote:still to do 
 