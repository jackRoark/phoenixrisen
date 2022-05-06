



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
cred = credentials.Certificate('D:\_\gitRepos\phoenixRisen\ordersCreating\pn--log-tv-alerts-firebase-adminsdk-snapm-152f6b0c3b.json')
firebase_admin.initialize_app(cred)
db = firestore.client()
# ~~~~~~~~
def coinFromTicker(ticker):
    coin = ticker.replace("USDPERP", "")
    return coin


insert = False # you don't need to use this from here anymore. it's already inserting live
select = True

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

    signalID = coinFromTicker(jsonFromTV.get("ticker")) + "_" + jsonFromTV.get("thisTimeBarClose ").replace(".", "").replace(" ", "-").replace(":", "")[2:-2]
    # print(signalID)


    doc_ref = db.collection(u'signals').document(signalID)
    # doc_ref.set({
    #     u'first': u'Ada',
    #     u'last': u'Lovelace',
    #     u'born': 1815
    # })
    doc_ref.set(jsonFromTV)
elif select:
    # users_ref = db.collection(u'signals')
    # docs = users_ref.stream()
    # wrap in backticks when space present
    # for result in db.collection("signals").where('`thisTimeBarClose `', '<=', '2022.05.05 00:45:00').limit(4).stream():
    # for result in db.collection("signals").where('thisTimeBarClose', '<=', '2022.05.06 13:53:00').limit(4).stream():
    #     # print(f'{doc.id} => {doc.to_dict()}')

    #     # result = db.collection("signals").order_by("thisTimeBarClose").limit(4).stream()
    #     print(result.id)
    results = db.collection("signals").order_by("thisTimeBarClose", direction=firestore.Query.DESCENDING).limit(4).stream()
    for result in results:
        price_tp_L = result.get("bandUpper")
        price_sl_L = result.get("bandLower")
        direction = "long" if "long" in result.get("m_sr").casefold() else "short"
        coin = coinFromTicker(result.get("ticker"))
        trendSignal = result.get("m_sr")
        spacetime = result.get("thisTimeBarClose")
        
        print(f'{spacetime} TP:{price_tp_L}/SL:{price_sl_L}/coin:{coin}/side:{direction}({trendSignal})')

else:
    print("nothing happened")
