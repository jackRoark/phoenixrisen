# insert json from: 
#   signal         : coming from tv  
#   orderResponseSL: coming from ccxt
#   orderResponseTP: coming from ccxt
#   error          : coming from ccxt (and/or phemex via ccxt)
#                       first error if any, then
#   trend:         : coming from signal (trend trend direction here? or query past few)
#   status         : coming from order status update
#                       status,  etc
#                       then status when updated

# firebase credentials when on live vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
# Initialize on Google Cloud Platform
import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore
# Use the application default credentials
cred = credentials.ApplicationDefault()
firebase_admin.initialize_app(cred, {
  'projectId': "pid--mothers-day",
})
db = firestore.client()
def fn_firestoreInsert(source, signalID, jsonContent):
    coin = signalID.split("_")[0]

    if source == "jsonFromTV":
        doc_ref = db.collection('signals').document(signalID)
        doc_ref.set(jsonContent)
    elif source == "orderResponseSL":
        orderCreateID = signalID + "_sl"
        doc_ref = db.collection('ordersCreated').document(orderCreateID)
        doc_ref.set(jsonContent)
    elif source == "orderResponseTP":
        orderCreateID = signalID + "_tp"
        doc_ref = db.collection('ordersCreated').document(orderCreateID)
        doc_ref.set(jsonContent)
    elif source == "error":
        # for this one, the coin's collection gets updated if it doesn't exist
        # then the lastest statusID becomnes the value for the id field
        doc_ref = db.collection('status').document(coin)
        doc_ref.set({'cameFrom'         : source                    }, merge=True)
        doc_ref.set({'originalSignalID' : signalID                  }, merge=True)
        doc_ref.set({'errorMessage'     : jsonContent               }, merge=True)
        doc_ref.set({'errorResolved'    : 0                         }, merge=True)
        doc_ref.set({'serverTimestamp'  : firestore.SERVER_TIMESTAMP}, merge=True)
    elif source == "trend":
        doc_ref = db.collection('status').document(coin)
        doc_ref.set({'cameFrom'        : source                    }, merge=True)
        doc_ref.set({'originalSignalID': signalID                  }, merge=True)
        doc_ref.set({'trendUp'         : jsonContent               }, merge=True)
        doc_ref.set({'serverTimestamp' : firestore.SERVER_TIMESTAMP}, merge=True)
    elif source == "statusSL":
        doc_ref = db.collection('status').document(coin)
        doc_ref.set({'cameFrom'        : source                    }, merge=True)
        doc_ref.set({'originalSignalID': signalID                  }, merge=True)
        doc_ref.set({'openPosition'    : 1                         }, merge=True)
        doc_ref.set({'conditionOrder'  : 1                         }, merge=True)
        doc_ref.set({'price_e'         : jsonContent               }, merge=True)
        doc_ref.set({'serverTimestamp' : firestore.SERVER_TIMESTAMP}, merge=True)
    elif source == "statusTP":
        doc_ref = db.collection('status').document(coin)
        doc_ref.set({'cameFrom'        : source                    }, merge=True)
        doc_ref.set({'originalSignalID': signalID                  }, merge=True)
        doc_ref.set({'activeOrder'     : 1                         }, merge=True)
        doc_ref.set({'price_tp'        : jsonContent               }, merge=True)
        doc_ref.set({'serverTimestamp' : firestore.SERVER_TIMESTAMP}, merge=True)
    elif source == "endOfFn":
        doc_ref = db.collection('status').document(coin)
        doc_ref.set({'cameFrom'        : source                    }, merge=True)
        doc_ref.set({'originalSignalID': signalID                  }, merge=True)
        doc_ref.set({'errorResolved'   : jsonContent               }, merge=True)
        doc_ref.set({'serverTimestamp' : firestore.SERVER_TIMESTAMP}, merge=True)
    else:
        a = 1
