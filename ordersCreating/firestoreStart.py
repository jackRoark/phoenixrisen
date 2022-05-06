# https://firebase.google.com/docs/firestore/quickstart?authuser=3#python_3

# # Initialize on Google Cloud Platform

# import firebase_admin
# from firebase_admin import credentials
# from firebase_admin import firestore

# # Use the application default credentials
# cred = credentials.ApplicationDefault()
# firebase_admin.initialize_app(cred, {
#   'projectId': project_id,
# })

# db = firestore.client()


# Initialize on your own server
import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore

# Use a service account
cred = credentials.Certificate('ordersCreating\pn--log-tv-alerts-firebase-adminsdk-snapm-152f6b0c3b.json')
firebase_admin.initialize_app(cred)

db = firestore.client()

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

coin = jsonFromTV.get("ticker").replace("USDPERP", "")
signalID = coin + "_" + jsonFromTV.get("thisTimeBarClose ").replace(".", "").replace(" ", "-").replace(":", "")[2:-2]
# print(signalID)

doc_ref = db.collection(u'signals').document(signalID)
# doc_ref.set({
#     u'first': u'Ada',
#     u'last': u'Lovelace',
#     u'born': 1815
# })
doc_ref.set(jsonFromTV)