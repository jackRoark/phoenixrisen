# from main_original.py formerly main.py
from fn_firestoreInsert import *
    # firebase_admin
    # fns_misc
import ccxt
import config
import datetime
from time import sleep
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
from fns_ccxt import *

def fn_orderCreate_response(request):
    debug_thisMarketID_for_scnd_orderDetails_e = "7432"

    # tradingview vars `````````````````````````````````````````````````````````````````````````````````````````````````````
    jsonFromTV = request.get_json()   
    tv_ticker           =       jsonFromTV.get("ticker")  
    tv_side             =       jsonFromTV.get("side")  
    tv_timeBarClose     =       jsonFromTV.get("thisTimeBarClose")

    tv_bandUpper        =       jsonFromTV.get("bandUpper")
    tv_buyStop          = float(jsonFromTV.get("buyStop"))      
    tv_close            = float(jsonFromTV.get("close"))      
    tv_bandLower        =       jsonFromTV.get("bandLower") 

    coin = tv_ticker.replace("USDPERP", "")
    symbol = fn_phemexSymbolFromTVsymbol(tv_ticker)
    amountContracts = fn_contractQty(symbol, tv_close)
    
    subAcctName = 'test' #config.SUB_ACCOUNT 
    signalID = coin + "_" + tv_timeBarClose.replace(".", "").replace(" ", "-").replace(":", "")[2:-2] + "_" + subAcctName

    # firestore insert signal ``````````````````````````````````````````````````````````````````````````````````````````````
    # now insert signal in firestore whether passed/failed; mit/ohne ta-recomm 
    fn_firestoreInsert_tv(signalID, jsonFromTV) 

    # vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
    # start "if not fn_positionAlreadyOpen(symbol):" vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
    if not fn_positionAlreadyOpen(symbol):
        # print("fn_positionAlreadyOpen::", fn_positionAlreadyOpen)
        # quit() 


        # orderCreate *condition*```````````````````````````````````````````````````````````````````````````````````````````
        long_EntrySLm_TPl  = (True if tv_side == 'long'
                                    and not fn_positionAlreadyOpen(symbol) 
                                    and amountContracts > 0
                                    else False)
        short_EntrySLm_TPl = (True if tv_side == 'short'
                                    and not fn_positionAlreadyOpen(symbol)
                                    and amountContracts > 0
                                    else False)
        lastOrMark    = "ByLastPrice"
        price_tp_L    = tv_bandUpper
        price_sl_L    = tv_bandLower
        price_sl_S    = tv_bandUpper
        price_tp_S    = tv_bandLower 

        price_limit   = tv_buyStop + 0.111
        price_trigger = tv_buyStop

        # leverage, always set to cross max first```````````````````````````````````````````````````````````````````````````
        setThisLev = 100 # whatever. it will be overwritten with the next line
        params = {"leverage": 0} # 0 = cross @ max\=
        thisLeverageResponse = exchange.setLeverage(setThisLev, symbol, params)
        print("thisLeverageResponse: ", thisLeverageResponse)

        # 1st insert (from order response)==================================================================================
        if long_EntrySLm_TPl:#||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG||||LONG|||
            
            # 'stopLossPrice': 
            # price_sl_L 
            # 'stopPrice': 
            # price_trigger, 
            # price_tp_L    (bandUpper)
            # "": "6.444",
            # "buyStop"  : "6.222",
            # "close"    : "6.115",
            # "bandLower": "6.000"

            # ```````````````````````````````````````````e/sl```````````````long
            type   = "Stop" # "Stop"
            side   =  "Buy"
            amount = amountContracts
            price  = None # None if market, else price_entry
            params = {
                # take profit:
                # buy at market:

                PUT /orders/create?
                clOrdID=<clOrdID>&
                symbol=<symbol>&
                reduceOnly=<reduceOnly>

                closeOnTrigger=<closeOnTrigger>
orderQty=<orderQty>
displayQty=<displayQty>
ordType=<ordType>
priceEp=<priceEp>
side=<side>
text=<text>
timeInForce=<timeInForce>
stopPxEp=<stopPxEp>
takeProfitEp=<takeProfitEp>
stopLossEp=<stopLossEp>
pegOffsetValueEp=<pegOffsetValueEp>
pegPriceType=<pegPriceType>
trailingStopEp=<trailingStopEp>
triggerType=<triggerType>
tpTrigger=<tpTrigger>
tpSlTs=<tpSlTs>
slTrigger=<slTrigger>


                'stopPrice'    : price_trigger,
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
            # type   = "Limit"
            # side   =  "Sell"
            # amount = amountContracts
            # price  = price_tp_L
            # params = {
            #     'clOrdID': "a tp long",
            #     "triggerType": lastOrMark, 
            #     'closeOnTrigger': True
            # }
            # try:
            #     thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
            #     fn_fi_responsePlusMerge3fields(thisOrderResponse, signalID, "first_oc_TPl_long")
            # except Exception as e:
            #     thisErrorMessage = str(e)
            #     fn_firestoreInsert_error("first_oc_TPl_long_ERROR", signalID, thisErrorMessage)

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

        else:#|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR|||ERROR
            # neither short nor long. wtf? record error
            debug_thisMarketID_for_scnd_orderDetails_e = f'this one was a failed or rather not a passed. check the following:\n' \
                                                    f'long_EntrySLm_TPl     ::{long_EntrySLm_TPl}\n' \
                                                    f'short_EntrySLm_TPl    ::{short_EntrySLm_TPl}\n' \
                                                    f'tv_side               ::{tv_side}\n' \
                                                    f'fn_positionAlreadyOpen::{str(fn_positionAlreadyOpen(symbol))}\n' \
                                                    f'amountContracts       ::{amountContracts}\n' 
            thisErrorMessage = (f'tv_side::{tv_side} \n'
                                f'fn_positionAlreadyOpen::{str(fn_positionAlreadyOpen(symbol))} \n'
                                f'amountContracts::{amountContracts} \n'
                                )
            fn_firestoreInsert_error("neitherShortNorLong", signalID, thisErrorMessage) 
    # end "if not fn_positionAlreadyOpen(symbol):" ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

    return debug_thisMarketID_for_scnd_orderDetails_e
 