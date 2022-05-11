



# ~~~~~~~~
# https://firebase.google.com/docs/firestore/quickstart?authuser=3#python_3
# ~~~~~~~~
# # Initialize on Google Cloud Platform
import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore
# Use the application default credentials
cred = credentials.ApplicationDefault()
firebase_admin.initialize_app(cred, {
  'projectId': "pid--mothers-day",
})
db = firestore.client()
# ~~~~~~~~
# # Initialize on your own server
# import firebase_admin
# from firebase_admin import credentials
# from firebase_admin import firestore
# # Use a service account
# cred = credentials.Certificate('D:\_\gitRepos\phoenixRisen\ordersCreating\pn--log-tv-alerts-firebase-adminsdk-snapm-152f6b0c3b.json')
# firebase_admin.initialize_app(cred)
# db = firestore.client()
# ~~~~~~~~
