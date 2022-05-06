#  this is it. this the one that's a google cloud funtion that
#  1-receives tv signal json 
#  2-inserts signal json in firestore (from firestoreStart.py)
#  3-extracts: coin, side, bandUpper, bandLower
#  4-creates order (from ordersTest_trimmed.py)
#  5-inserts order response, orderID, side, trend direction in firestore

# Initialize on Google Cloud Platform
import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore

# Use the application default credentials
cred = credentials.ApplicationDefault()
firebase_admin.initialize_app(cred, {
  'projectId': "pn--log-tv-alerts",
})

db = firestore.client()

def displayTVvars(request):
    jsonFromTV = request.get_json()

    tv_ticker    = jsonFromTV.get("ticker")  
    coin         = jsonFromTV.get("ticker").replace("USDPERP", "")
    tv_side      = jsonFromTV.get("side")
    tv_bandUpper = jsonFromTV.get("bandUpper")
    tv_bandLower = jsonFromTV.get("bandLower")

    list_4items = (
              f'tv_ticker:    {tv_ticker}            '
              f'coin:  {coin}                        '
              f'tv_side:  {tv_side}                  '
              f'tv_bandLower:  {tv_bandLower}        '
              f'tv_bandUpper:  {tv_bandUpper}        '
              f'NOW GO CHECK DB!'
              )
              

    coin = jsonFromTV.get("ticker").replace("USDPERP", "")
    signalID = coin + "_" + jsonFromTV.get("thisTimeBarClose").replace(".", "").replace(" ", "-").replace(":", "")[2:-2]
    # print(signalID)

    doc_ref = db.collection(u'signals').document(signalID)
    doc_ref.set(jsonFromTV)

    return  list_4items

# see onenote:cloud function let's go--gcloud
