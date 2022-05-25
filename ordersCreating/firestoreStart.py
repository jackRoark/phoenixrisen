



# ~~~~~~~~
# https://firebase.google.com/docs/firestore/quickstart?authuser=3#python_3
# ~~~~~~~~
# # Initialize on Google Cloud Platform
# import firebase_admin
# from firebase_admin import credentials
# from firebase_admin import firestore
# ~~~~~~~~
# # Use the application default credentials
# cred = credentials.ApplicationDefault()
# firebase_admin.initialize_app(cred, {
#   'projectId': project_id,
# })
# db = firestore.client()
# ~~~~~~~~
# Initialize on your own server
import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore
# Use a service account
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()
# ~~~~~~~~
def coinFromTicker(ticker):
    coin = ticker.replace("USDPERP", "")
    return coin


insert = False # you don't need to use this from here anymore. it's already inserting live
select = False
test   = True
# incoming json doesn't have these wrapped in quotes
false = "false"
true = "true"
null = "null"

if insert:
    jsonFromTV = {
        "bandLower": "15.641984136",
        "bandUpper": "16.486015864",
        "close": "16.064",
        "m_sr": "passedLong-sr",
        "origin": "tradingview",
        "tf1": "14.513",
        "tf1[5]": "14.513",
        "tf2": "16.038",
        "tf2[5]": "16.038",
        "thisTimeBarClose ": "2022.05.04 19:45:00",
        "ticker": "DOTUSDPERP"
    }
    orderResponse = {
    "info": {
        "bizError": "0",
        "orderID": "5da692e1-f437-49f3-ad9e-e1560810f082",
        "clOrdID": "short_TPl__220504_1303",
        "symbol": "MANAUSD",
        "side": "Buy",
        "actionTimeNs": "1651683814250006672",
        "transactTimeNs": "1651683814250006672",
        "orderType": "Limit",
        "priceEp": "15000",
        "price": "1.50000000",
        "orderQty": "1",
        "displayQty": "0",
        "timeInForce": "GoodTillCancel",
        "reduceOnly": false,
        "closedPnlEv": "0",
        "closedPnl": "0E-8",
        "closedSize": "0",
        "cumQty": "0",
        "cumValueEv": "0",
        "cumValue": "0E-8",
        "leavesQty": "1",
        "leavesValueEv": "150000",
        "leavesValue": "15.00000000",
        "stopDirection": "UNSPECIFIED",
        "stopPxEp": "0",
        "stopPx": "0E-8",
        "trigger": "ByLastPrice",
        "pegOffsetValueEp": "0",
        "execStatus": "PendingNew",
        "pegPriceType": "UNSPECIFIED",
        "ordStatus": "Created",
        "execInst": "CloseOnTrigger"
    },
    #region: id, etc
    "id": "5da692e1-f437-49f3-ad9e-e1560810f082",
    "clientOrderId": "short_TPl__220504_1303",
    "datetime": "2022-05-04T17:03:34.250Z",
    "timestamp": 1651683814250,
    "lastTradeTimestamp": 1651683814250,
    "symbol": "MANA/USD:USD",
    "type": "limit",
    "timeInForce": "GTC",
    "postOnly": false,
    "side": "buy",
    "price": 1.5,
    "stopPrice": 0.0,
    "amount": 1.0,
    "filled": 0.0,
    "remaining": 1.0,
    "cost": 0.0,
    "average": null,
    "status": "open",
    "fee": null,
    "trades": null
    #endregion
}
    errorMixed1 = "phemex does not have market symbol WAV3ES/USD:USD"
    errorMixed2 = "invalid literal for int() with base 10: '1wwwwwwww20'"
    errorMixed2 = 'phemex {"code":39999,"msg":"Error in place order","data":null}'

    signalID      = coinFromTicker(jsonFromTV.get("ticker")) + "_" + jsonFromTV.get("thisTimeBarClose ").replace(".", "").replace(" ", "-").replace(":", "")[2:-2]
    orderCreateID = signalID + "oc"
    print(signalID)


    # doc_ref = db.collection(u'signals').document(signalID)
    # doc_ref.set(jsonFromTV)
    doc_refoc = db.collection('ordersCreated').document(orderCreateID)
    doc_refoc.set(orderResponse)
elif select:
    results = db.collection("signals").order_by("thisTimeBarClose", direction=firestore.Query.DESCENDING).limit(5).stream()
    for result in results:
        price_tp_L = result.get("bandUpper")
        price_sl_L = result.get("bandLower")

        trendSignal = result.get("m_sr")
        direction = "long" if "long" in trendSignal.casefold() else "short"

        coin = coinFromTicker(result.get("ticker"))
        spacetime = result.get("thisTimeBarClose")
        
        passed = True if "passed" in trendSignal else False
        if passed:
            print(f'{spacetime} TP:{price_tp_L}/SL:{price_sl_L}/coin:{coin}/side:{direction}({trendSignal})')
        # the whole thing:
        print(result.to_dict())
        # print("<BR>")
elif test:
    doc_ref = db.collection('errors').add(
                {
                    'signalID'       : "signalID2", 
                    'comingFrom'     : "comingFrom2",
                    'errorMessage'   : "errorMessage2",
                    'serverTimestamp': firestore.SERVER_TIMESTAMP
                }
                )
else:
    print("nothing happened")


in asdf_dict