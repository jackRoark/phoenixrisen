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
# # GCF(-->WTF? call it credentials for somethng) for live vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
# # Initialize on Google Cloud Platform
# import firebase_admin
# from firebase_admin import credentials
# from firebase_admin import firestore
# # Use the application default credentials
# cred = credentials.ApplicationDefault()
# firebase_admin.initialize_app(cred, {
#   'projectId': "pn-asdfasdfasdfcfasdfa",
# })
# db = firestore.client()
# # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# # GCF(-->WTF? call it credentials for somethng) for local vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
# # Initialize on your own server
# import firebase_admin
# from firebase_admin import credentials
# from firebase_admin import firestore
# # Use a service account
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

    # signal receive from tv~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    jsonFromTV = request.get_json()

    tv_ticker    = jsonFromTV.get("ticker")  
    coin         = jsonFromTV.get("ticker").replace("USDPERP", "")
    tv_side      = jsonFromTV.get("side")
    tv_bandUpper = jsonFromTV.get("bandUpper")
    tv_bandLower = jsonFromTV.get("bandLower")   

    # signal to firestore~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    #region: insert firestore
    coin = jsonFromTV.get("ticker").replace("USDPERP", "")
    signalID = coin + "_" + jsonFromTV.get("thisTimeBarClose").replace(".", "").replace(" ", "-").replace(":", "")[2:-2]

    # doc_ref = db.collection(u'signals').document(signalID)
    # doc_ref.set(jsonFromTV)
    #endregion

    # order create~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    #region: vars

    # ~~~~set risk
    # ~~~~set leverage
    # ~~~~create order
    symbol = coin + "/USD:USD"
    spacetime = datetime.datetime.now().strftime('%y%m%d_%H%M') # for client order id
    amountContracts = 1        # number of contracts calculated for 3% of account
    lastOrMark = "ByLastPrice" #  ByLastPrice/ByMarkPrice

    price_tp_L = tv_bandUpper
    price_sl_L = tv_bandLower
    lig_L      = 0.7967 #jsut for reference

    lig_S      = 1.5912 #jsut for reference
    price_sl_S = tv_bandLower
    price_tp_S = tv_bandUpper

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
        thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
        type   = "Limit"
        side   =  "Sell"
        amount = amountContracts
        price  = price_tp_L
        params = {
            'clOrdID': "long_TPl" + "__" + spacetime,
            "triggerType": lastOrMark, 
            'closeOnTrigger': True
        }
        thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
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
        thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
        type   = "Limit"
        side   =  "Buy"
        amount = amountContracts
        price  = price_tp_S
        params = {
            'clOrdID': "short_TPl" + "__" + spacetime,
            "triggerType": lastOrMark, 
            'closeOnTrigger': True
        }
        thisOrderResponse = exchange.createOrder(symbol, type, side, amount, price, params)
    else:
        thisOrderResponse = "nothing happened"

    

    # orderResponse to firestore~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    if thisOrderResponse == "nothing happened":
        thisOrderResponse = "nothing wwwwwwwwwwwwwwwwwwwhappened"
    else:
        signalID      = coin + "_" + jsonFromTV.get("thisTimeBarClose").replace(".", "").replace(" ", "-").replace(":", "")[2:-2]
        orderCreateID = signalID + "oc"
        print(signalID)


        # doc_ref = db.collection(u'signals').document(signalID)
        # doc_ref.set(jsonFromTV)
        # doc_refoc = db.collection('ordersCreated').document(orderCreateID)
        # doc_refoc.set(thisOrderResponse)




    # third firestore~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    # ~~~~set status in 
    # ~~~~~~~~coin = ENU
    # ~~~~~~~~status = open


    return  thisOrderResponse

# see onenote:cloud function let's go--gcloud
# see onenote:still to do 
