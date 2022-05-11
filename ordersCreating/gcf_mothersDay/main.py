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
exchange = ccxt.phemex({
    'apiKey': config.API_KEY__PHEMEX,
    'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap'
    }
})
#endregion

def fn_orderCreate_response(request):
    everythingCool = True
    #region: signal receive from tv ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    jsonFromTV = request.get_json()

    tv_ticker    = jsonFromTV.get("ticker")  
    coin         = tv_ticker.replace("USDPERP", "")
    tv_side      = jsonFromTV.get("side")
    tv_bandUpper = jsonFromTV.get("bandUpper")
    tv_bandLower = jsonFromTV.get("bandLower") 
    #endregion  

    #region: signal to firestore ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    coin     = jsonFromTV.get("ticker").replace("USDPERP", "")
    signalID = coin + "_" + jsonFromTV.get("thisTimeBarClose").replace(".", "").replace(" ", "-").replace(":", "")[2:-2]

    # doc_ref = db.collection(u'signals').document(signalID)
    # doc_ref.set(jsonFromTV)
    fn_firestoreInsert("jsonFromTV", signalID, jsonFromTV) 
    fn_firestoreInsert("trend", signalID, tv_side)
    #endregion

    # order create ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    #region: vars

    # ~~~~set risk
    # ~~~~set leverage
    # ~~~~create order
    symbol = coin + "/USD:USD"
    spacetime = datetime.datetime.now().strftime('%y%m%d_%H%M') # for client order id
    amountContracts = 1        # number of contracts calculated for 3% ofj account
    lastOrMark = "ByLastPrice" #  ByLastPrice/ByMarkPrice

    price_tp_L = tv_bandUpper
    price_sl_L = tv_bandLower
    lig_L      = 0.7967 #jsut for reference

    lig_S      = 1.5912 #jsut for reference
    price_sl_S = tv_bandUpper
    price_tp_S = tv_bandLower

    long_EntrySLm_TPl  = True if "passedLong"  in jsonFromTV.get("m_sr") else False
    short_EntrySLm_TPl = True if "passedShort" in jsonFromTV.get("m_sr") else False
    #endregion
 
    if long_EntrySLm_TPl:
        type   = "Market"
        side   =  "Buy"
        amount = amountContracts
        price  = None # None if market, else price_entry
        params = {
            'stopLossPrice': price_sl_L,
            'clOrdID': "long_EntrySLm" + "__" + spacetime,
            "triggerType": lastOrMark
        }
        try:
            # first insert the order response
            thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)        
            fn_firestoreInsert("orderResponseSL", signalID, thisOrderResponse)
            # then update this coin's status/entry/etc, for this one, get entry price
            thisStatus = thisOrderResponse.get("price")
            fn_firestoreInsert("statusSL", signalID, thisStatus)
        except Exception as e:
            everythingCool = False
            # print('failed with:', str(e))
            thisOrderResponse = str(e)
            fn_firestoreInsert("error", signalID, thisOrderResponse)
 
        type   = "Limit"
        side   =  "Sell"
        amount = amountContracts
        price  = price_tp_L
        params = {
            'clOrdID': "long_TPl" + "__" + spacetime,
            "triggerType": lastOrMark, 
            'closeOnTrigger': True
        }
        try:
            # first insert the order response
            thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)        
            fn_firestoreInsert("orderResponseTP", signalID, thisOrderResponse)
            # then update this coin's status/entry/etc, for this one just get status to make sure it's ok
            thisStatus = thisOrderResponse.get("price")
            fn_firestoreInsert("statusTP", signalID, thisStatus)
        except Exception as e:
            everythingCool = False
            thisOrderResponse = str(e)
            fn_firestoreInsert("error", signalID, thisOrderResponse)
    elif short_EntrySLm_TPl:
        type   = "Market"
        side   =  "Sell"
        amount = amountContracts
        price  = None # None if market, else price_entry
        params = {
            'stopLossPrice': price_sl_S,
            'clOrdID': "short_EntrySLm" + "__" + spacetime,
            "triggerType": lastOrMark
        }
        try:
            # first insert the order response
            thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)        
            fn_firestoreInsert("orderResponseSL", signalID, thisOrderResponse)
            # then update this coin's status/entry/etc, for this one, get entry price
            thisStatus = thisOrderResponse.get("price")
            fn_firestoreInsert("statusSL", signalID, thisStatus)
        except Exception as e:
            everythingCool = False
            thisOrderResponse = str(e)
            fn_firestoreInsert("error", signalID, thisOrderResponse)
        type   = "Limit"
        side   =  "Buy"
        amount = amountContracts
        price  = price_tp_S
        params = {
            'clOrdID': "short_TPl" + "__" + spacetime,
            "triggerType": lastOrMark, 
            'closeOnTrigger': True
        }
        try:
            # first insert the order response
            thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)        
            fn_firestoreInsert("orderResponseTP", signalID, thisOrderResponse)
            # then update this coin's status/entry/etc, for this one just get status to make sure it's ok
            thisStatus = thisOrderResponse.get("price")
            fn_firestoreInsert("statusTP", signalID, thisStatus)
        except Exception as e:
            everythingCool = False
            thisOrderResponse = str(e)
            fn_firestoreInsert("error", signalID, thisOrderResponse)
    else:
        thisOrderResponse = "no long nor short signal from tv"

    if everythingCool:
        thisErrorResolved = 1
        fn_firestoreInsert("endOfFn", signalID, thisErrorResolved)
        doneMessage = "all set"
    else:
        doneMessage = "you fucked up"

    return  doneMessage


# see onenote:cloud function let's go--gcloud
# see onenote:still to do 
