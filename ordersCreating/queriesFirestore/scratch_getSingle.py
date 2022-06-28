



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
# import firebase_admin
# from firebase_admin import credentials
# from firebase_admin import firestore
# # Use a service account
# cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
# firebase_admin.initialize_app(cred)
# db = firestore.client()

import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
from fn_firestoreInsert import *
# ~~~~~~~~

docReference = db.collection("status").document('KNC')
print('docReference type: ', type(docReference))

docSnapshot = docReference.get()
print('docSnapshot type: ', type(docSnapshot))

dict_of_snapshot = docSnapshot.to_dict()
print('dict_of_snapshot type: ', type(dict_of_snapshot))
print("dict_of_snapshot: ", dict_of_snapshot)

print("longIsOpen: ", dict_of_snapshot.get('longIsOpen'))

print('--------------------------------------')
coin = 'ZIL' #all caps
print('all together now: ', db.collection("status").document(coin).get().to_dict().get('longIsOpen'))

print(f'long::: {fn_thisSideOpen("""longIsOpen""", coin)}\n'
      f'short::: {fn_thisSideOpen("""shortIsOpen""", coin)}')
print(fn_thisSideOpen('''longIsOpen''', coin))